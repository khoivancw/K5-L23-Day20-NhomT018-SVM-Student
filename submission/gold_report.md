# So với team-gold và quyết định

Team-gold: `T018_clip_086_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| T018_clip_086_khoi | 0,98 | 15,0 | 0 | 0,00 |
| T018_clip_086_manh | 1,00 | 15,0 | 0 | 0,00 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| T018_clip_086_khoi | drivable | 84 | 0 | 7 | 0,96 |
| T018_clip_086_khoi | lane | 100 | 0 | 0 | 1,00 |
| T018_clip_086_khoi | road_curb | 44 | 0 | 6 | 0,94 |
| T018_clip_086_khoi | traffic_sign | 50 | 0 | 0 | 1,00 |
| T018_clip_086_manh | drivable | 91 | 0 | 0 | 1,00 |
| T018_clip_086_manh | lane | 100 | 0 | 0 | 1,00 |
| T018_clip_086_manh | road_curb | 50 | 0 | 0 | 1,00 |
| T018_clip_086_manh | traffic_sign | 50 | 0 | 0 | 1,00 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| T018_clip_086_khoi | lane.style | 100 | 0,92 |
| T018_clip_086_khoi | lane.color | 100 | 1,00 |
| T018_clip_086_khoi | traffic_sign.group | 50 | — |
| T018_clip_086_manh | lane.style | 100 | 1,00 |
| T018_clip_086_manh | lane.color | 100 | 1,00 |
| T018_clip_086_manh | traffic_sign.group | 50 | — |

## Phiếu QC 2

Mẫu kiểm: 63 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 0 (0,0%) · lỗi nhẹ: 1 · ca mơ hồ chờ duyệt: 0

**Quyết định: ✓ Release** — lý do: 0 lỗi nặng, lỗi chính 0,0% ≤ 5%, không còn ca mơ hồ chờ.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_086 | 9 | 291 | Đã lấy mẫu |
| clip_024 | 9 | 208 | Đã lấy mẫu |
| clip_052 | 9 | 150 | Đã lấy mẫu |
| clip_084 | 9 | 593 | Đã lấy mẫu |
| clip_174 | 9 | 160 | Đã lấy mẫu |
| clip_354 | 9 | 300 | Đã lấy mẫu |
| clip_421 | 9 | 580 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Tệp đầu vào (SHA-256)

- `T018_clip_024_khoi.xml` · `b71c0a239c416be842c501c5dc3c260f5f530cd1714f67f1d6b2f50672b6a8b7`
- `T018_clip_052_nam.xml` · `3d2ace347c47772995199d1c80176c96fd7f204237b779bd785c60f3b07d09cc`
- `T018_clip_084_vinh.xml` · `c9dc0ba740cee96b5d3319d8821152706f271ea6446a8a64e807058516c123eb`
- `T018_clip_086_khoi.xml` · `2cbc42c0f007fea931931ca2ef26108b670777d184810d095ff6f446997957a1`
- `T018_clip_086_manh.xml` · `90d08950d64242d84a0224aad0136742771bd0ad11c39da3860f9332838420fb`
- `T018_clip_086_team-gold.xml` · `e64ca044895b6273bea10276153b79ad55e96c7af7f60d8306ae6d884e3e4cac`
- `T018_clip_174_vinh.xml` · `078230f3da3d00faf194568d5cd33ac768f05be1315bfd03fc50e8e06dc9569c`
- `T018_clip_354_nam.xml` · `4e620cacab8ca41f7094394ce35e5bc6e835813d8e0e941448190687303ebd1c`
- `T018_clip_421_manh.xml` · `020afe395a05f6edfaf31675a19142d4aa9df94d6b493ec5a367b31f10c130f4`
- `qc2_sheet.csv` · `12967473b413ff3b0abd34711177bdecb7e35f78d66171cd93edfe1211a960c9`
