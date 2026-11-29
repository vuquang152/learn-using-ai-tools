# OpenAI API Platform

**Đầu ra** là một bảng kết quả kiểm thử khi dùng Responses API để rút trích dữ kiện từ ghi chú mẫu.

1. Theo Developer quickstart, cấu hình API key qua biến môi trường và chọn model bạn có quyền dùng. Dùng SDK hoặc ví dụ request trong tài liệu.
2. Tạo request yêu cầu trả về việc, hạn và trạng thái từ câu “Mai gửi báo cáo thứ Năm”. Lưu prompt và nội dung trả về. Kiểm tra ba trường với ghi chú gốc.
3. Chạy ca “Mai sẽ gửi báo cáo” và yêu cầu để hạn trống. Tự thêm một mẫu response sai định dạng để thử bộ kiểm đầu ra hoặc checklist.
4. Ghi riêng lỗi API và lỗi nội dung. Lưu trạng thái, mô tả lỗi đã bỏ thông tin nhạy cảm và kết quả của ba ca.

**Đạt khi** ca đủ dữ kiện có đúng hạn, ca thiếu dữ kiện giữ hạn trống và ca sai định dạng bị phát hiện.

Nguồn: [OpenAI API — Developer quickstart](https://developers.openai.com/api/docs/quickstart).
