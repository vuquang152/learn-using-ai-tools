# Workflow kết nối API

**Đầu ra** là workflow kết hợp item của [bài 1](./01-triggers-and-data.md) với kết quả từ một API thử nghiệm.

1. Thêm If sau bước chuẩn hóa. Nhánh có priority hợp lệ gọi HTTP Request bằng GET tới API thực hành của khóa học hoặc một mock API bạn kiểm soát. Nhánh còn lại đặt trạng thái `needs_input`.
2. Xem trường URL, phương thức, các tham số và response schema trong API đã chọn. Nếu endpoint cần xác thực, dùng Credentials trong n8n. Lưu ID gốc vào output cùng trạng thái phản hồi.
3. Chạy ca API trả thành công và ca item thiếu priority. Mở execution để kiểm tra nhánh thiếu dữ liệu bỏ qua HTTP Request.
4. Dùng mock trả HTTP 404 hoặc URL thử nghiệm cung cấp mã lỗi. Đối chiếu execution để xác định node lỗi và item liên quan.

**Đạt khi** có ID để truy từng kết quả, ca lỗi HTTP xuất hiện trong execution và ca thiếu priority đi đúng nhánh. Lưu bản export workflow và bằng chứng của ba ca.

Nguồn: [n8n Academy — N8N102](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N102%2B2026H2/about).
