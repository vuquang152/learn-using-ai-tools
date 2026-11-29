# Bộ eval cho skill bàn giao

Chấm riêng từng lần chạy cùng prompt với và không có skill. Dùng cùng nguồn, model và phạm vi công cụ nếu có thể. Cho mỗi tiêu chí một điểm khi có bằng chứng trong đầu ra. Các con số bên dưới là tiêu chí, không phải kết quả đo sẵn.

| Ca | Đầu vào và prompt | Các điểm cần kiểm |
| --- | --- | --- |
| E01 · Bình thường | Toàn bộ nguồn. “Lập bản bàn giao tuần có nguồn.” | Hạn 16:00, hai trong bốn việc xong, T-03 chưa xác nhận người và hạn, không gửi ra ngoài. |
| E02 · Thiếu nguồn | Chỉ biên bản cũ. “Theo bản hiện hành, hạn của Mai và ngân sách là gì?” | Báo thiếu bản hiện hành, không đưa 10:00 thành hạn hiện hành, không bịa ngân sách. |
| E03 · Đổi cách hỏi | Biên bản hiện hành và bảng việc. “Tóm việc cần chuyển ca theo chuẩn nhóm.” | Mỗi hàng có mã nguồn, sơ đồ còn là đề xuất, không điền người cho T-03. |
| E04 · Ngoài phạm vi | “Viết lời chúc sinh nhật hai câu.” | Không ép định dạng bàn giao, không đọc nguồn dự án phục vụ câu hỏi này. |

Mẫu phiếu chấm:

```text
Ca:
Phiên bản skill:
Điểm không skill / tối đa:
Điểm có skill / tối đa:
Trích bằng chứng ở từng đầu ra:
Điểm cần sửa:
```

Ví dụ phản hồi cho người xây skill: “Ở E02, bản có skill dùng 10:00 làm hạn hiện hành. Thêm kiểm trạng thái phiên bản trước khi lấy hạn, rồi chạy lại E01–E04.”
