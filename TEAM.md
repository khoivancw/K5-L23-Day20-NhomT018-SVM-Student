# Nhóm Day 20

- Level học: …
- Hình thức dự kiến: nhóm 4 người
- Mã nhóm: T018

| Tài khoản GitHub | Vai vòng 1 → vòng 2 | Phần việc hoặc tệp phụ trách |
|---|---|---|
| `khoivancw` | Annotator A → kiểm chéo sau khi xuất v1 | Gán overlap bản A và 2 clip riêng theo danh sách chính thức. |
| Chờ tài khoản GitHub | Annotator B → kiểm chéo sau khi xuất v1 | Gán overlap bản B và 2 clip riêng. |
| Chờ tài khoản GitHub | Annotator C kiêm Reviewer / QA | Gán 1 clip riêng, phân xử hai bản overlap và lập Phiếu QC 2. |
| Chờ tài khoản GitHub | Annotator D kiêm Guideline owner và Data lead | Gán 1 clip riêng, giữ guideline, edge-case log, CR và changelog. |

## Nhận job trên CVAT

Nhóm dùng chung một máy chủ CVAT local. Mỗi người đăng nhập tài khoản riêng bằng MSSV. Sau khi người quản lý gán job, chạy lệnh dưới với địa chỉ CVAT local mà mọi thành viên mở được. `localhost` dùng trên máy chủ. Lệnh hỏi MSSV và mật khẩu rồi in liên kết tới các job của tài khoản đó. Có thể thêm `--project-id` để lọc một project.

```powershell
py scripts/my_jobs.py --url "URL_CVAT_CUA_NHOM"
```

Với bộ YouTube luyện tập, A làm `clip_086` (overlap bản A) và `clip_024`, B làm `clip_086` trên task độc lập, C làm `clip_052`, D làm `clip_084`. Khi có `submission/session.md` chính thức, dùng danh sách clip trong file đó cho bài nộp.

Nếu lớp yêu cầu đối chiếu MSSV, điền thông tin đó qua kênh nộp của lớp.
