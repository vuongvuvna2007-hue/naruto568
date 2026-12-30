"""Offline checks for the public Muse queue. Does not contact the game."""
import argparse
import csv
import json
import re
import subprocess
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TZ = timezone(timedelta(hours=7))
RUN = r"M[0-9]{2}-[0-9]{8}-[0-9]{6}"
RISK = re.compile(
    r"@|https?://|www\.|github_pat_|gh[pousr]_|bearer\s|cookie|mật khẩu|password|"
    r"mã bảo vệ|mã an toàn\s*[:=]|token\s*[:=]|\b0[35789][0-9]{8}\b|"
    r"(?:nickname|tên tài khoản|tên người chơi|số dư|máy chủ|server|bang hội)\s*[:=]",
    re.I,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def queue():
    with (ROOT / "routes.tsv").open(encoding="utf-8") as f:
        ids = [r["id"] for r in csv.DictReader(f, delimiter="\t")]
    tasks = {}
    for line in (ROOT / "QUEUE.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| M") or line.startswith("| Mã "):
            continue
        _, task, features, goal, _ = (s.strip() for s in line.split("|"))
        require(re.fullmatch(r"M[0-9]{2}", task) and task not in tasks and goal, "Sai mã nhiệm vụ")
        tasks[task] = set(features.split())
        require(tasks[task], "Thiếu mã F")
    require(ids and len(ids) == len(set(ids)) and set(ids) == set().union(*tasks.values()),
            "Danh mục và nhiệm vụ không khớp")
    return tasks


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Trùng khóa JSON")
    return obj


def fields(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()), "Thiếu hoặc thừa trường")


def clean(s, limit=600):
    require(type(s) is str and 0 < len(s.strip()) <= len(s) <= limit, "Văn bản thiếu hoặc quá dài")
    s = unicodedata.normalize("NFKC", s)
    require(not RISK.search(s) and all(c.isprintable() for c in s), "Cần lọc dữ liệu riêng/ký tự ẩn")
    require("giả lập" not in s.lower(), "Không nộp dữ liệu mẫu")


def validate(obj, run, tasks):
    fields(obj, "run read_only privacy_checked observations remaining")
    require(re.fullmatch(RUN, run) and run == obj["run"] and run[:3] in tasks, "Sai run hoặc nhiệm vụ")
    start = datetime.strptime(run[4:], "%Y%m%d-%H%M%S").replace(tzinfo=TZ)
    require(obj["read_only"] is True and obj["privacy_checked"] is True, "Chưa xác nhận an toàn")
    rows, left = obj["observations"], obj["remaining"]
    require(type(rows) is list and 1 <= len(rows) <= 40, "Cần 1–40 quan sát")
    require(type(left) is list and len(left) <= 40, "Danh sách còn thiếu không hợp lệ")
    for item in left:
        clean(item)
    seen = set()
    for row in rows:
        fields(row, "feature at path kind quote finding")
        require(row["feature"] in tasks[run[:3]], "Sai phạm vi nhiệm vụ")
        clean(row["path"], 200)
        clean(row["finding"])
        require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\+07:00", row["at"]),
                "Sai định dạng giờ Việt Nam")
        require(start <= datetime.fromisoformat(row["at"]) <= start + timedelta(minutes=45),
                "Thời điểm ngoài phiên")
        if row["kind"] == "seen":
            clean(row["quote"])
            require(not re.search(r"tttt|x\s*/\s*9999", row["quote"], re.I), "Dữ liệu chưa tải")
            seen.add(row["feature"])
        else:
            require(row["kind"] == "blocked" and row["quote"] == "" and left, "Thiếu mô tả phần bị chặn")
    require(seen == tasks[run[:3]] or left, "Cần liệt kê phần chưa xem")
    return rows


def validate_review(review, run, report):
    fields(review, "run decision accepted_rows note")
    require(review["run"] == run and review["decision"] in ("accepted", "hold", "again"), "Sai quyết định")
    clean(review["note"])
    indices = review["accepted_rows"]
    rows = report["observations"]
    require(type(indices) is list and all(type(i) is int and 1 <= i <= len(rows)
            and rows[i-1]["kind"] == "seen" for i in indices) and len(indices) == len(set(indices)),
            "Chỉ duyệt dòng seen, đánh số từ 1")
    if review["decision"] == "accepted":
        require(indices, "Cần bằng chứng trước khi chấp nhận")


def parse(data):
    require(len(data) <= 65536, "Tệp vượt 64 KiB")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique)


def read(path):
    require(not path.is_symlink() and path.stat().st_size <= 65536, "Sai loại hoặc kích thước tệp")
    return parse(path.read_bytes())


def status(tasks, root=ROOT):
    latest = {}
    accepted = set()
    for path in sorted((root / "reports").glob("*.json")):
        run = path.stem
        report = read(path)
        rows = validate(report, run, tasks)
        decision = "pending"
        review = root / "reviews" / path.name
        if review.exists():
            rec = read(review)
            validate_review(rec, run, report)
            decision = rec["decision"]
            accepted.update(rows[i-1]["feature"] for i in rec["accepted_rows"])
        latest[run[:3]] = decision
    for review in (root / "reviews").glob("*.json"):
        require((root / "reports" / review.name).is_file(), "Thiếu báo cáo gốc")
    for state in ("new", "pending", "again", "hold", "accepted"):
        print(state, *[m for m in tasks if latest.get(m, "new") == state])
    print("NEXT", next((m for m in tasks if latest.get(m, "new") in ("new", "again")), "-"))
    print("Mã F có ít nhất một dòng được duyệt", len(accepted), "/", len(set().union(*tasks.values())))


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def inspect_pr(base, head, tasks):
    require(all(re.fullmatch("[a-f0-9]{40}", s) for s in (base, head)), "Yêu cầu SHA đầy đủ")
    changes = git("diff", "--no-renames", "--name-status", "-z", base + "..." + head).split(b"\0")
    require(len(changes) == 3 and changes[0] == b"A", "PR chỉ được thêm một báo cáo")
    name = changes[1].decode()
    require(re.fullmatch(r"reports/" + RUN + r"\.json", name), "Sai đường dẫn báo cáo")
    require(git("ls-tree", head, "--", name).startswith(b"100644 blob "), "Chỉ nhận tệp JSON thường")
    require(not git("ls-tree", base, "--", name), "Trùng báo cáo ở nhánh chính")
    ref = head + ":" + name
    require(int(git("cat-file", "-s", ref)) <= 65536, "Tệp vượt 64 KiB")
    return validate(parse(git("cat-file", "blob", ref)), Path(name).stem, tasks)


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("status")
    commands.add_parser("check").add_argument("report", type=Path)
    pr = commands.add_parser("pr")
    pr.add_argument("base")
    pr.add_argument("head")
    args = parser.parse_args()
    tasks = queue()
    if args.cmd == "status":
        return status(tasks)
    if args.cmd == "check":
        require(args.report.suffix == ".json", "Cần tệp .json")
        rows = validate(read(args.report), args.report.stem, tasks)
    else:
        rows = inspect_pr(args.base, args.head, tasks)
    print("OK", len(rows), "rows,", sum(r["kind"] == "blocked" for r in rows), "blocked")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, KeyError, TypeError, RecursionError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc) if type(exc) is ValueError else "Invalid input or Git operation failed")
