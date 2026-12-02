# Bài 02 — Gửi API request đầu tiên

Messages API nhận model, giới hạn output và lịch sử messages. Phản hồi gồm các content block, cách dừng và thông tin usage theo API. Học cách đọc các trường trước khi đưa kết quả vào sản phẩm.

**Ví dụ.** Gửi nội dung T-02 và yêu cầu trả JSON có `label` và `evidence`. Nhãn dự kiến là `technical`, căn cứ lấy từ nội dung ticket.

## Cách hoạt động

Request gồm model, giới hạn tạo đầu ra, messages và phần chỉ dẫn khi cần. Ứng dụng đọc content block theo kiểu dữ liệu, rồi xem stop reason và usage. Một phản hồi có text vẫn có thể dừng do giới hạn, nên việc đọc được text không đảm bảo hoàn thành hợp đồng.

## Cách dùng hiệu quả

Dùng dữ liệu nhỏ và kiểm nhãn, trường bắt buộc, trích dẫn trước khi ghi kết quả. Phân biệt lỗi cấu hình hoặc kết nối với câu trả lời chưa đạt. Ghi model, phiên bản prompt và lý do dừng, giữ credential ngoài log và mã nguồn.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Chạy `python3 messages_demo.py` trong [project Python Messages API](../../01-Building-with-the-Claude-API/practice/README.md) để thấy hai lượt offline và cấu trúc kết quả.
2. Nếu có quyền gọi thật, làm theo ví dụ TypeScript của Academy hoặc dùng lệnh `python3 messages_demo.py --live` của project sau khi cài SDK và đặt thông tin môi trường. Giữ API key ngoài mã nguồn.
3. Chỉ ra `model`, `messages`, `max_tokens`, `content` và `stop_reason` trong request/response của bản mẫu. Lấy output từ block kiểu text.
4. Chạy test ca bị cắt theo hướng dẫn demo. Phân biệt cấu hình sai, lỗi API và đầu ra sai schema.

### Cách đối chiếu

Demo offline trả hai lượt `technical`. Với lượt thật, kết quả có thể khác về câu chữ nhưng phải có nhãn đúng và evidence trong tin nhắn. Phản hồi dừng do giới hạn token không được ghi là đã phân loại xong.

</details>

[Bài 2 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/your-first-api-call) · [Mục lục](../README.md)
