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

## Làm việc trên CVAT local của từng người

Mỗi người chạy CVAT trên máy mình (`http://localhost:8080`), tự tạo task cho 2 clip của mình và gán nhãn. Không dùng chung server, không cần `scripts/my_jobs.py`. Bài nộp chỉ cần XML export đẩy lên repo.

**Chỉ tạo task sau khi buổi lab bắt đầu** (thời gian tạo task nằm trong XML và bị kiểm).

### Lấy code và tạo task trên Windows

Nếu đã clone, mở PowerShell trong thư mục repo rồi chạy:

```powershell
git pull --ff-only origin main
$env:PYTHONIOENCODING = 'utf-8'
py check_setup.py
New-Item -ItemType Directory -Force -Path data/clips | Out-Null
```

Lần đầu, chạy `git clone https://github.com/khoivancw/K5-L23-Day20-NhomT018-SVM-Student.git` và `cd K5-L23-Day20-NhomT018-SVM-Student` trước các lệnh trên.

Chép đúng hai video được giao vào `data/clips/`, giữ nguyên tên file. Nhóm gửi video qua kênh nội bộ. Khi đã xác nhận phân clip theo `submission/session.md`, chọn lệnh của mình bên dưới nếu bảng tạm khớp. Nếu mã clip thay đổi, dùng mã trong bảng đã chốt.

| Thành viên | Lệnh tạo task trên CVAT của mình |
| --- | --- |
| Khởi | `py scripts/create_tasks.py --clips clip_086 clip_024` |
| Mạnh | `py scripts/create_tasks.py --clips clip_086 clip_421` |
| Nam | `py scripts/create_tasks.py --clips clip_052 clip_354` |
| Vinh | `py scripts/create_tasks.py --clips clip_084 clip_174` |

Script hỏi username và mật khẩu CVAT local rồi in link task. Trước khi gán bằng **Track mode**, mở từng task và kiểm đủ **50 frame**.

### Xuất và nộp nhãn

1. Trong CVAT chọn **Actions → Export task dataset → CVAT for video 1.1**, tắt **Save images**. Giải nén, lấy `annotations.xml`, đổi tên theo bảng dưới.
2. Chép XML vào đúng thư mục, làm sạch metadata theo [SUBMISSION.md](SUBMISSION.md#3-kiểm-trước-khi-nộp), rồi commit và push.

| Thành viên | Bí danh | Tên file export |
|---|---|---|
| Khởi | `khoi` | `T018_clip_086_khoi.xml`, `T018_clip_024_khoi.xml` |
| Mạnh | `manh` | `T018_clip_086_manh.xml`, `T018_clip_421_manh.xml` |
| Nam | `nam` | `T018_clip_052_nam.xml`, `T018_clip_354_nam.xml` |
| Vinh | `vinh` | `T018_clip_084_vinh.xml`, `T018_clip_174_vinh.xml` |

Thư mục nộp:

- `submission/cvat_export/v0/`: Khởi và Mạnh đẩy bản độc lập của `clip_086` ngay sau Round 1, **trước** khi trao đổi ở Task 5.
- `submission/cvat_export/v1/`: mọi người đẩy bản cuối của từng clip (đủ 50 frame). Khởi và Mạnh đẩy bản v1 độc lập của `clip_086` trước khi phân xử.
- Team-gold: Nam tạo task mới `clip_086` trên CVAT của mình, **Actions → Upload annotations** (CVAT for video 1.1) với một XML v1, phân xử với bản còn lại, export thành `T018_clip_086_team-gold.xml` vào `v1/`.

Giữ cùng bí danh ở v0 và v1. Không ghi MSSV hay mật khẩu vào repo. Nếu lớp yêu cầu đối chiếu MSSV, điền thông tin đó qua kênh nộp của lớp.
