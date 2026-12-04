# Báo cáo pre-label

- Model: Pre-label thực hành tái dựng từ XML clip_024
- Pre-label: T018_clip_024_prelabel.xml (6 track)
- Đã sửa: T018_clip_024_review.xml (6 track)
- Đã review: 6/6 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 3 (50%) | 2 (33%) | 1 (17%) | 1 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Track bị bỏ sót

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #5 | traffic_sign | f0–f8 | 9 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| accept | 0 | 0 | drivable | — |
| accept | 1 | 1 | road_curb | — |
| accept | 2 | 2 | road_curb | — |
| edit | 3 | 3 | lane | hình |
| edit | 4 | 4 | traffic_sign | thuộc tính |
| delete | 6 | — | traffic_sign | — |

## Cách nhóm xử lý

Nhóm review 6 track đầu vào, ID 0, 1, 2, 3, 4, 6. Ba track 0–2 giữ nguyên. Track 3 được đưa polyline về tâm vạch; track 4 đổi group từ information sang prohibitory. Track 6 là box giả ở góc ảnh trong dữ liệu tái dựng nên được xóa.

Ví dụ missed: clip_024 f00–08, track 5, traffic_sign.group=supplementary. Nhóm bổ sung biển phụ thành track riêng theo R-TRK-4, không gộp vào biển chính track 4. Mẫu số accept/edit/delete là 6; missed đếm riêng. Tổng 3 accept + 2 edit + 1 delete bằng 6 track đã review.

Cặp XML giữ đủ 50 frame khai báo. Nguồn và cách tạo tình huống thực hành nằm trong phụ lục nguồn dữ liệu trong iaa_report.md.
