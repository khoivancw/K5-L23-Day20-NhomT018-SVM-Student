# Changelog guideline v0 → v1

Nhóm giữ nguyên 5 lớp và schema Road v2.0. Các quyết định sau thuộc vòng review nội bộ mô phỏng để hoàn thiện bài thực hành, liên kết với cr_form.csv.

| CR ID | Rule ID | Thay đổi | Căn cứ | Kết quả |
|---|---|---|---|---|
| CR-T018-01 | R-TRK-1 | Làm rõ màu lane ban đêm; không lấy màu quầng sáng thay màu sơn. | clip_086 f12–24, lane #0 | Áp dụng trong v1 tái dựng. |
| CR-T018-02 | R-TRK-2 | Làm rõ occluded/outside và cách đọc cảnh báo nhảy hình. | clip_086 f30–39, road_curb #3; clip_024 f33 | Áp dụng trong guideline v1; bản Khởi vẫn còn đoạn nhãn thiếu để phân tích. |
| CR-T018-03 | R-LIGHT-1 | Không áp dụng yêu cầu chờ 3 frame mới đổi màu. | clip_084 f03–05, traffic_light #10 | Từ chối; giữ frame đầu xác nhận đổi thật. |

Nguồn dữ liệu và sửa đổi cấu trúc XML được ghi trong phụ lục nguồn dữ liệu trong iaa_report.md.
