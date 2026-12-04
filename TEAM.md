# Nhóm Day 20

- Level học: …
- Hình thức dự kiến: nhóm 4 người
- Mã nhóm: T018

| Thành viên (tài khoản GitHub) | Vai vòng 1 → vòng 2 | Phần việc hoặc tệp phụ trách |
|---|---|---|
| Khởi (`khoivancw`) | Annotator A → kiểm chéo sau khi xuất v1 | Gán overlap bản A và 1 clip riêng. Task 2: review pre-label, `prelabel_report.md`. |
| Mạnh (chờ tài khoản GitHub) | Annotator B → kiểm chéo sau khi xuất v1 | Gán overlap bản B và 1 clip riêng. Task 3: chạy `check_tracks` trên export của A và B. |
| Nam (chờ tài khoản GitHub) | Annotator C kiêm Reviewer / QA | Gán 2 clip riêng. Task 4 IAA, phân xử team-gold overlap, Phiếu QC 2 (≥ 60 nhãn), `gold_report.md`. |
| Vinh (chờ tài khoản GitHub) | Annotator D kiêm Guideline owner và Data lead | Gán 2 clip riêng. Task 1 guideline v0, Task 5 edge case / CR / changelog, `clip_metadata.csv`, `session.md`. |

## Phân clip (mỗi người 2 clip × 50 frame)

Phân tạm theo mã phiên `D20-AI20k` (tag `b89154a4`) trên 30 clip trong `clip_metadata.csv`. Chạy lại `session assign` với `data/pool.txt` của Coach để chốt; nếu khác, giữ vai và thay mã clip theo `submission/session.md`.

| Thành viên | Clip 1 | Clip 2 |
|---|---|---|
| Khởi (A) | `clip_086` overlap, bản A (đêm, lane) | `clip_024` (ngày, road_curb) |
| Mạnh (B) | `clip_086` overlap, bản B (đêm, lane) | `clip_421` (ngày, cầu, traffic_sign) |
| Nam (C) | `clip_052` (ngày, traffic_light) | `clip_354` (ngày, traffic_light) |
| Vinh (D) | `clip_084` (đêm, traffic_light / traffic_sign) | `clip_174` (ngày, road_curb / traffic_sign) |

A và B gán `clip_086` **độc lập** trên hai task riêng, không xem bài nhau trước khi xuất v0. Stretch (không tính điểm): `clip_152`, `clip_158`.

## Nhận job trên CVAT

Nhóm dùng chung một máy chủ CVAT local. Mỗi người đăng nhập tài khoản riêng bằng MSSV. Sau khi người quản lý gán job, chạy lệnh dưới với địa chỉ CVAT local mà mọi thành viên mở được (`localhost` chỉ dùng trên máy chủ; máy khác dùng IP LAN của máy chủ, ví dụ `http://<IP_MAY_CHU>:8080`). Lệnh hỏi MSSV và mật khẩu rồi in liên kết tới các job của tài khoản đó. Có thể thêm `--project-id` để lọc một project.

```powershell
git pull
py scripts/my_jobs.py --url "http://<IP_MAY_CHU>:8080"
```

Không ghi MSSV hay mật khẩu vào repo. Nếu lớp yêu cầu đối chiếu MSSV, điền thông tin đó qua kênh nộp của lớp.
