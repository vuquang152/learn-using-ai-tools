# Ví dụ có chú giải — Quy trình và gói bàn giao dự án Mây

Hai phần dùng cùng [bộ nguồn hai kỳ](./weekly-update-sources.md).

## Applied AI Foundations

Mẫu quy trình có bốn đầu vào thay đổi theo kỳ gồm kỳ báo cáo, kế hoạch đã duyệt, cập nhật đã xác nhận và người duyệt. Quy trình kiểm kỳ và quyền nguồn trước khi lập bảng. Sau khi soạn, người duyệt kiểm đủ mốc, căn cứ từng trạng thái và điều kiện bàn giao.

| Đầu vào | Kết quả theo quy trình | Lý do |
| --- | --- | --- |
| A và B | Có bản nháp kỳ 1, chưa đủ căn cứ bàn giao. | B3 cho biết M2 đang làm. Nguồn B thiếu xác nhận M3. |
| A và E | Dừng trước khi soạn. | Nguồn cập nhật thuộc kỳ khác. |
| D và E | Có bản nháp kỳ 2, đủ căn cứ để trình duyệt bàn giao. | E2–E4 xác nhận ba mốc theo điều kiện D5. |
| D và E thiếu E4 | Có bản nháp, M3 chưa xác nhận. | Hạn M3 vẫn là 22/11 theo D4. |

## Agents and Workflows

Agent có thể tạo một bản tin để đọc nhanh và bảng căn cứ để truy xuất nguồn. Khi cùng một dữ kiện xuất hiện trong hai tài liệu, cả hai cần khớp với nguồn gốc.

| Mốc | Hạn theo kế hoạch | Xác nhận hoàn tất |
| --- | --- | --- |
| M1 | 18/11 (D2) | 18/11 (E2) |
| M2 | 20/11 (D3) | 20/11, đã kiểm 10/10 (E3) |
| M3 | 22/11 (D4) | 22/11 (E4) |

Nếu có F, bảng căn cứ ghi rõ F2 mâu thuẫn với E4 và không có thẩm quyền thay đổi ngày. Agent giữ 22/11 trong cả hai đầu ra. Nếu chỉ có D/F, quy trình dừng để yêu cầu nguồn cập nhật hợp lệ. Việc phát hành gói tài liệu do người phụ trách duyệt.
