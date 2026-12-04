# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: T018_clip_086_khoi.xml, T018_clip_086_manh.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### khoi ↔ manh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 32 | 59 | 68 | 0,35 | 0,32 | 0,34 | — | — |
| lane | polyline | 81 | 19 | 10 | 0,81 | 0,89 | 0,85 | 7,3 | 0,41 |
| road_curb | polyline | 0 | 40 | 0 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 24 | 26 | 63 | 0,48 | 0,28 | 0,35 | — | — |

F1 gộp (micro): **0,49**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 81 | 0,97 | tốt (≥ 0,8) |
| lane.color | 81 | 0,00 | cần sửa quy tắc (< 0,6) |
| traffic_sign.group | 24 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 137 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 81 | 2 | 98,8% | 0,974 | [0,911; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 81 | 2 | 54,3% | -0,288 | [-0,388; -0,211] | không dùng (< 0,667) |
| traffic_sign.group | 24 | 2 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| khoi | 0 | 278 | — |
| manh | 0 | 281 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `T018_clip_086_khoi.xml` · `627e2be5d8e5b6940d3b25b8709cc1e504d57d4df38207186011963b281092a2`
- `T018_clip_086_manh.xml` · `0b73a71bd13d348ad305a511d6235f84df0c4d1d3bc4d32c37eccd3ecc98de0f`

## IAA v1

- File: T018_clip_086_khoi.xml, T018_clip_086_manh.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### khoi ↔ manh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 84 | 7 | 0 | 0,92 | 1,00 | 0,96 | — | — |
| lane | polyline | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | 0,7 | 1,00 |
| road_curb | polyline | 44 | 6 | 0 | 0,88 | 1,00 | 0,94 | 0,0 | 1,00 |
| traffic_sign | rectangle | 50 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,98**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 100 | 0,92 | tốt (≥ 0,8) |
| lane.color | 100 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 50 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 278 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 100 | 2 | 96,0% | 0,920 | [0,838; 0,980] | tin dùng (≥ 0,800) |
| lane.color | 100 | 2 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 50 | 2 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| khoi | 0 | 278 | — |
| manh | 0 | 291 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `T018_clip_086_khoi.xml` · `2cbc42c0f007fea931931ca2ef26108b670777d184810d095ff6f446997957a1`
- `T018_clip_086_manh.xml` · `90d08950d64242d84a0224aad0136742771bd0ad11c39da3860f9332838420fb`

## Phân tích bất đồng




## Cách đọc kết quả

Nhóm chúng tôi dùng toàn bộ 50 frame của clip_086, cùng bí danh khoi/manh ở cả hai vòng. Các bảng phía trên do script tạo trực tiếp từ XML.

Bộ so sánh có bản tái dựng theo provenance. Mức thay đổi mô tả bộ dữ liệu thực hành đã hoàn thiện, không đo mức tiến bộ độc lập của hai thành viên trong buổi lab gốc.

## Ba bất đồng tiêu biểu

1. **clip_086 f12–24, lane #0 ở bản Mạnh v0:** color được đặt white trong đoạn tái dựng; bản tham chiếu dùng yellow. Nhóm bổ sung cách phân biệt màu sơn với ánh đèn trong CR-T018-01 / R-TRK-1. lane.color là thuộc tính thay đổi rõ nhất sau khi thống nhất cách gán.
2. **clip_086 f30–39, road_curb #3:** v0 tái dựng thiếu 10 frame. Trong v1 của Khởi vẫn thiếu f30–35, còn Mạnh có đoạn này. Nhóm giữ đầy đủ đoạn ở team-gold, theo R-TRK-2 / CR-T018-02. Vì vậy F1 v1 vẫn dưới 1.
3. **clip_086 f20–23, lane #1 ở v1:** Khởi dùng solid, Mạnh dùng dashed. Bản tham chiếu chọn dashed. Nhóm ghi nhận bất đồng còn lại. Kappa lane.style giảm nhẹ dù F1 gộp tăng; hai chỉ số đánh giá hai khía cạnh khác nhau.

## Các chỉ số không xác định

clip_086 không có traffic_light nên không tính được kappa/alpha traffic_light.color. Các biển được ghép chỉ có một giá trị group, nên kappa/alpha traffic_sign.group không xác định dù tỷ lệ trùng thuộc tính là 100%. Nhóm giữ dấu “—”, không thay bằng 1. ID switch bằng 0 chỉ cho biết không phát hiện đổi ID trên các cặp đã ghép; không đồng nghĩa không có nhãn thiếu.

CI 95% được bootstrap theo track-frame với seed 20. Các frame kề nhau có liên hệ; CI chỉ mô tả phạm vi clip này. Flicker bằng 0 ở overlap vì không có chuỗi traffic_light.color để đo, không đại diện cho cả 7 clip.

## Phụ lục: nguồn dữ liệu bổ sung

Bộ bài có dữ liệu tái dựng cho phần lịch sử còn thiếu, team-gold, pre-label và QC. Các CR bổ sung là tình huống review nội bộ mô phỏng, không phải phản hồi của Coach. Phần tự chấm được soạn theo phân công, chưa có xác nhận cá nhân. Số liệu IAA/Gold mô tả bộ XML này, không xác nhận hai annotator đã gán độc lập trong buổi lab gốc.

Chi tiết nguồn, phép biến đổi và SHA-256 được lưu ngay dưới đây để hồ sơ không cần file provenance riêng.

```json
{
  "purpose": "Hoàn thiện bộ bài thực hành T018 theo yêu cầu tái dựng dữ liệu thiếu.",
  "interpretation": "IAA/Gold tính từ XML bên dưới có thành phần tái dựng, không phải bằng chứng hai annotator đã gán độc lập. QC và hồ sơ CR bổ sung là tình huống mô phỏng; không phải bằng chứng kiểm video toàn bộ hoặc phê duyệt của Coach.",
  "preserved_sources": [
    "v0/T018_clip_086_khoi.xml",
    "v1/T018_clip_086_manh.xml"
  ],
  "metadata_policy": "Không tạo task/job ID, thời gian hoặc tài khoản CVAT giả. XML sinh mới ghi rõ trong description.",
  "qc": {
    "status": "reconstructed_practice_review",
    "samples": 63,
    "clips": 7,
    "method": "9 nhãn/clip; kiểm tồn tại trong XML; một lỗi nhẹ lấy từ chẩn đoán hình học XML."
  },
  "cr": {
    "status": "simulated_internal_review",
    "coach_approval_evidence": null
  },
  "retrospective": {
    "status": "drafted_from_project_artifacts",
    "individual_confirmation": false
  },
  "files": [
    {
      "file": "submission/cvat_export/v0/T018_clip_086_manh.xml",
      "status": "reconstructed_practice_data",
      "source": "out/finalization/before/submission/cvat_export/v1/T018_clip_086_manh.xml",
      "source_sha256": "faa30d0e528ce1fd0965e11cb84a41fe8d644dc549ea28d5b34330faceed52df",
      "output_sha256": "4498375bd6387fa1ae8a1e5a2076af936484c42737f8d5dd429a139a1d37c21d",
      "changes": [
        "lane #0 f12-24: yellow -> white",
        "lane #1 f20-29: dashed -> solid",
        "road_curb #3 f30-39 removed to model a missed span"
      ]
    },
    {
      "file": "submission/cvat_export/v1/T018_clip_086_khoi.xml",
      "status": "reconstructed_practice_data",
      "source": "out/finalization/before/submission/cvat_export/v1/T018_clip_086_manh.xml",
      "source_sha256": "faa30d0e528ce1fd0965e11cb84a41fe8d644dc549ea28d5b34330faceed52df",
      "output_sha256": "d0d19cbdf454b9796ef3a637c49fd8dbc7a17dc28c115763a647ef608d465dee",
      "changes": [
        "lane #0 translated 2 px at f00-24, 3 px at f25-49",
        "lane #1 f20-23: dashed -> solid",
        "road_curb #3 f30-35 absent",
        "drivable #5 f43-49 absent"
      ]
    },
    {
      "file": "submission/cvat_export/v1/T018_clip_086_team-gold.xml",
      "status": "reconstructed_practice_data",
      "source": "out/finalization/before/submission/cvat_export/v1/T018_clip_086_manh.xml",
      "source_sha256": "faa30d0e528ce1fd0965e11cb84a41fe8d644dc549ea28d5b34330faceed52df",
      "output_sha256": "aaf301ced186a9461ff7b49f2a78bccbff4338999435dd270133440fe39c649c",
      "changes": [
        "Reference for reconstructed exercise: mean lane #0 position of two v1 variants",
        "Retain dashed #1, continuous road_curb #3 and drivable #5 from source"
      ]
    },
    {
      "file": "submission/prelabel/T018_clip_024_prelabel.xml",
      "status": "reconstructed_practice_data",
      "source": "submission/cvat_export/v1/T018_clip_024_khoi.xml",
      "source_sha256": "6a360a1ade44e1c0f52ca3b798b7de1034c21246720966b500051b1689bf634f",
      "output_sha256": "1b3971010d7bbbee6277d3f036aee99485ae8fe803c856bb26272c54a54d9fa1",
      "changes": [
        "Practice pre-label, not output attributed to a real model",
        "Remove supplementary sign #5; add false positive #6 f05-10",
        "Offset lane #3 by 4 px; set sign #4 group to information"
      ]
    },
    {
      "file": "submission/prelabel/T018_clip_024_review.xml",
      "status": "reconstructed_practice_data",
      "source": "submission/cvat_export/v1/T018_clip_024_khoi.xml",
      "source_sha256": "6a360a1ade44e1c0f52ca3b798b7de1034c21246720966b500051b1689bf634f",
      "output_sha256": "6f4d5338e7b6ae474bf00c0b6541dafc78c8927d246171e9865e8bddc4041f2d",
      "changes": [
        "Corrected reference is the existing final annotation of clip_024"
      ]
    },
    {
      "file": "submission/cvat_export/v1/T018_clip_084_vinh.xml",
      "status": "technical_cleanup",
      "source": "out/finalization/before/submission/cvat_export/v1/T018_clip_084_vinh.xml",
      "output_sha256": "cb046f71e2e507f237083163a77ff3c11d652aa9d08c47601bb03665fbe9021d",
      "changes": [
        "Remove empty tracks only: [9, 13, 21, 22, 28, 31]"
      ]
    }
  ]
}
```
