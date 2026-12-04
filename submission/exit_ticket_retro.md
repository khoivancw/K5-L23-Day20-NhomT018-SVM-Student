# Exit ticket và retro - T018

## Khởi

1. **Chỉ số thay đổi rõ nhất:** F1 micro 0,490 → 0,977; kappa lane.color 0,000 → 1,000 trong dữ liệu tái dựng.
2. **Ca khó:** R-TRK-4; clip_024 f00, track 5. Tôi tập trung clip_024 và pre-label; giữ biển phụ thành track riêng để tránh gộp với biển chính.
3. **Quyết định:** Release trong bài thực hành, dựa trên 63 nhãn, 0 lỗi nặng, 0 lỗi chính và 1 lỗi nhẹ. Kết luận này không thay cho QC đủ video nguồn.

## Mạnh

1. **Chỉ số thay đổi rõ nhất:** F1 micro 0,490 → 0,977; kappa lane.color 0,000 → 1,000 trong dữ liệu tái dựng.
2. **Ca khó:** R-TRK-1 / CR-T018-01; clip_086 f12, lane #0. Tôi phụ trách bản B và clip_421; cần tách chất lượng hình học khỏi đồng thuận thuộc tính.
3. **Quyết định:** Release trong bài thực hành, dựa trên 63 nhãn, 0 lỗi nặng, 0 lỗi chính và 1 lỗi nhẹ. Kết luận này không thay cho QC đủ video nguồn.

## Nam

1. **Chỉ số thay đổi rõ nhất:** F1 micro 0,490 → 0,977; kappa lane.color 0,000 → 1,000 trong dữ liệu tái dựng.
2. **Ca khó:** R-TRK-2 / CR-T018-02; clip_086 f30, road_curb #3. Tôi tổng hợp QA; dùng team-gold làm nguồn overlap và kiểm mẫu số QC để không đếm trùng nhãn.
3. **Quyết định:** Release trong bài thực hành, dựa trên 63 nhãn, 0 lỗi nặng, 0 lỗi chính và 1 lỗi nhẹ. Kết luận này không thay cho QC đủ video nguồn.

## Vinh

1. **Chỉ số thay đổi rõ nhất:** F1 micro 0,490 → 0,977; kappa lane.color 0,000 → 1,000 trong dữ liệu tái dựng.
2. **Ca khó:** R-LIGHT-1 / CR-T018-03; clip_084 f03, traffic_light #10. Tôi tổng hợp guideline và CR; chờ 3 frame có thể làm chậm sự kiện đổi màu thật.
3. **Quyết định:** Release trong bài thực hành, dựa trên 63 nhãn, 0 lỗi nặng, 0 lỗi chính và 1 lỗi nhẹ. Kết luận này không thay cho QC đủ video nguồn.

## Retro nhóm

1. **Giữ lại:** lưu bản gán trước khi trao đổi, dùng Rule ID giải thích bất đồng và tính lại báo cáo từ XML. Nhờ vậy nhóm phân biệt lỗi hình học, thuộc tính và nhãn thiếu.
2. **Mất thời gian nhất:** gom file cuối buổi nhưng thiếu bản lịch sử, pre-label và phiếu QC; một số XML kế thừa cùng job ID. Nhóm phải đối chiếu nguồn trước khi đo, thay vì chỉ đổi tên file.
3. **Thay đổi lần sau:** Khởi và Mạnh lưu export ngay sau mỗi vòng; Nam lấy mẫu QC trong lúc kiểm chéo; Vinh lưu CR và phản hồi cùng lúc cập nhật guideline. Mỗi mốc có checklist file ngắn.
