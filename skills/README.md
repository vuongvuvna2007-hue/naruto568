# Skill dùng cho Muse

| Skill | Nguồn | Cách dùng trong dự án |
|---|---|---|
| naruto-client-audit | Do Codex biên soạn, CC0-1.0 | Đọc và áp dụng trong mọi lượt khảo sát client |
| deep-research | [Google Gemini DemoLab](https://github.com/google-gemini/demolab/tree/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/deep-research), Apache-2.0 | Chia phạm vi, kiểm nguồn gốc, giữ câu hỏi chưa giải quyết |
| verification-before-completion | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion), MIT | Đối chiếu yêu cầu với bằng chứng mới trước khi nhận hoàn thành |

Hai bản gốc giữ nguyên cùng giấy phép và SOURCE.json. Cách áp dụng cho game nằm ở client-audit, không yêu cầu Muse có runtime của Codex hoặc tự gọi dịch vụ bên ngoài. Không cài gói npm, plugin hay hooks để chỉ đọc skill. Khi skill gốc hướng dẫn công cụ không có hoặc công việc ngoài phạm vi, thực hiện phần phương pháp phù hợp và báo rõ giới hạn.

Skill không bảo đảm chất lượng. Báo cáo vẫn phải qua người duyệt, đối chiếu nguồn và kiểm tra mẫu. Đọc skill không chứng minh agent đã thao tác đúng.
