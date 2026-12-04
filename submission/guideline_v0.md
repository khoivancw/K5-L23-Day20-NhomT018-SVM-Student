# Guideline v0 · T018 · Road v2.0

Nhóm dùng cùng 5 lớp ở cả 2 vòng. Trên CVAT, chọn **Track** và rà từ `f00` đến `f49`. Phạm vi chỉ gồm phần tử đường. Với 2 clip của annotator B, metadata ghi `lane` cho `clip_086` (ban đêm) và `traffic_sign` cho `clip_421` (ban ngày, trên cầu). Xác định từng đối tượng và thuộc tính từ hình ảnh thực tế.

## 1. Năm lớp ưu tiên

| Lớp | Kiểu | Thuộc tính | Lý do chọn |
| --- | --- | --- | --- |
| `lane` | Polyline dọc tâm vạch | `position` L1/R1/L2/R2/other, `style` solid/dashed, `color` white/yellow/other, `kind` single/double | `clip_024` có vạch đứt giữa đường. |
| `road_curb` | Polyline theo mép đường | — | `clip_052` có mép đường sát dải cây. |
| `drivable` | Polygon vùng xe đi được | `area_type` direct/alternative | `clip_052` có đường hẹp giữa dải cây và dãy xe đỗ. |
| `traffic_light` | Hộp sát vỏ đầu đèn | `color` red/yellow/green/off/unknown, `type` vehicle/pedestrian/beacon | `clip_084` có cụm đèn nhìn được qua nhiều frame. |
| `traffic_sign` | Hộp sát từng tấm biển | `group` prohibitory/mandatory/warning/information/supplementary/other | `clip_084` có biển tròn viền đỏ cạnh biển xanh. |

## 2. Năm quy tắc video

| Rule ID | Quy tắc và cách kiểm | Ví dụ đúng và lỗi cần tránh |
| --- | --- | --- |
| `R-TRK-1` | Cùng một vật giữ một ID khi còn nhận ra qua các frame. Một vạch đứt dùng một track. | `clip_024 f16` có các đoạn sơn đứt của cùng vạch giữa đường. Nối theo tâm vạch. Lỗi là tách mỗi đoạn sơn thành một ID. |
| `R-TRK-2` | Bật `Occluded` tại frame phần tử bị che một phần. Chỉ nối vạch hoặc mép qua chỗ che ngắn khi nhìn ra hướng ở hai đầu. | `clip_052 f16` có đoạn mép sát dải cây bị xe che. Lỗi là kéo mép xuyên qua đoạn che dài khi chưa thấy hướng. |
| `R-TRK-3` | Đặt `Outside` ở frame đầu vật ra khỏi hình. Nếu vật còn thấy ở cuối clip, giữ nhãn đến frame cuối. | `clip_084 f49` vẫn thấy đèn xanh. Lỗi là kết thúc track sớm một frame. |
| `R-TRK-4` | Mỗi vật mới có track riêng. Khi vật xuất hiện lại sau che khuất, chỉ nối ID cũ nếu nhận ra cùng vật. | `clip_084 f33` có hai tấm biển cạnh nhau. Vẽ hai hộp, hai ID. Lỗi là gộp chúng thành một track. |
| `R-LIGHT-1` | Đổi `color` tại frame đầu xác nhận đèn thực sự đổi. Dùng `unknown` khi lóa khiến không đọc được màu, dùng `off` khi thấy đèn tắt. | `clip_084 f42–f49` lấy hai mốc đều thấy đèn xanh. Lỗi là đổi màu chỉ vì quầng sáng thay đổi. |

## 3. Ba frame để gán thử và ghi ca khó

- `clip_024 f16` · Vạch giữa mờ đến đâu thì dừng polyline? `R-TRK-1`.
- `clip_052 f16` · Xe che mép đường. Phần nhìn thấy đã đủ để nối track chưa? `R-TRK-2`.
- `clip_084 f33` · Đèn xanh lóa. Cần xác định phần vỏ và màu ở frame liền kề. `R-LIGHT-1`.

Khi gặp ca tương tự ở 2 clip của B, ghi clip, frame và Rule ID vào `edge_cases.csv`. Ví dụ, ở `clip_086`, dùng `R-TRK-1` khi phân vân hai đoạn sơn có thuộc cùng một vạch. Ở `clip_421`, dùng `R-TRK-4` khi cần phân biệt hai tấm biển gần nhau.

**Đối chiếu** · [Mẫu Task 1](../templates/guideline_v0.md) · [Schema Road v2.0](../svmlab/taxonomy.py) · [Quy trình lab](../lab/AGENTS.md)
