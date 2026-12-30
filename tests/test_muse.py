import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import muse


class TestMuse(unittest.TestCase):
    def setUp(self):
        self.tasks = muse.queue()
        self.data = muse.read(muse.ROOT / "templates/report.json")
        self.run_id = self.data["run"]
        self.row = self.data["observations"][0]
        for row in self.data["observations"]:
            row["path"] = "Nhẫn Đội → Trợ giúp"
        self.row["quote"] = "Mô tả kiểm thử"
        self.review = muse.read(muse.ROOT / "templates/review.json")
        self.review["note"] = "Cần kiểm lại tab B."

    def test_sample_not_evidence(self):
        sample = muse.read(muse.ROOT / "templates/report.json")
        with self.assertRaises(ValueError):
            muse.validate(sample, self.run_id, self.tasks)

    def test_scope_time_privacy(self):
        for key, value in [("feature", "F001"), ("at", "2026-12-30T15:46:00+07:00"),
                           ("at", "2026-12-30T15:02:00Z"), ("quote", "x/9999"),
                           ("quote", ""), ("finding", "test@example.invalid"),
                           ("finding", "số dư: 123"), ("path", "a\u202eb"), ("unknown", "x")]:
            with self.subTest(key=key, value=value), patch.dict(self.row, {key: value}):
                with self.assertRaises(ValueError):
                    muse.validate(self.data, self.run_id, self.tasks)

    def test_boundary(self):
        for key, value in [("remaining", []), ("read_only", False), ("privacy_checked", 1),
                           ("observations", []), ("observations", [self.row] * 41)]:
            with patch.dict(self.data, {key: value}), self.assertRaises(ValueError):
                muse.validate(self.data, self.run_id, self.tasks)
        with self.assertRaises(ValueError):
            muse.parse(b'{"run":1,"run":2}')

    def test_no_blocked_approval(self):
        for value in ([2], [1, 1], [0], [True]):
            with patch.dict(self.review, {"accepted_rows": value}), self.assertRaises(ValueError):
                muse.validate_review(self.review, self.run_id, self.data)

    def test_progress(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for folder, obj, expected in [("reports", self.data, "NEXT M02"), ("reviews", self.review, "NEXT M01")]:
                (root / folder).mkdir()
                (root / folder / (self.run_id + ".json")).write_text(json.dumps(obj), encoding="utf8")
                with contextlib.redirect_stdout(io.StringIO()) as buf:
                    muse.status(self.tasks, root)
                self.assertIn(expected, buf.getvalue())

    def test_pr(self):
        with tempfile.TemporaryDirectory() as d, patch.object(muse, "ROOT", Path(d)):
            def git(*args):
                return subprocess.check_output(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                                                "-c", "commit.gpgsign=false", *args], cwd=d).decode().strip()
            git("init", "-q", "-b", "main")
            git("commit", "-qm", "init", "--allow-empty")
            base = git("rev-parse", "HEAD")
            path = Path(d) / "reports" / (self.run_id + ".json")
            path.parent.mkdir()
            path.write_text(json.dumps(self.data), encoding="utf8")
            git("add", "reports")
            git("commit", "-qm", "report")
            head = git("rev-parse", "HEAD")
            self.assertEqual(len(muse.inspect_pr(base, head, self.tasks)), 2)
            (Path(d) / "extra").write_text("x")
            git("add", "extra")
            git("commit", "-qm", "extra")
            with self.assertRaises(ValueError):
                muse.inspect_pr(base, git("rev-parse", "HEAD"), self.tasks)
