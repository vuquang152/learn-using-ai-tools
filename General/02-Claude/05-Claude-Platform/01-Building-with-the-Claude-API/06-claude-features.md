# 06 · Tính năng Claude

**Đầu ra** là bảng đối chiếu độ đúng, token và thời gian cho một số cấu hình.

1. Tạo ảnh chụp lỗi giả và PDF FAQ có số trang. Hỏi mã lỗi trong ảnh và quy tắc trong PDF. Kiểm giá trị gốc và vị trí trích dẫn. Thử một ảnh mờ hoặc trang PDF thiếu dữ liệu.
2. Với ca cần đối chiếu nhiều điều kiện, thử cấu hình thinking phù hợp model theo tài liệu. Đánh giá câu trả lời bằng kết quả đúng và thời gian thực tế.
3. Nếu được hỗ trợ, dùng Files API để tải lại cùng tài liệu qua file ID và dùng code execution cho một phép tính trên dữ liệu giả. Kiểm bằng phép tính độc lập.
4. Thử prompt caching trên tiền tố FAQ cố định, so với lượt thay đổi tiền tố. Dùng đầu vào đáp ứng ngưỡng cache của model và đọc trường usage để phân biệt cache hit, cache write và lượt thường.

**Đạt khi** có bằng chứng cho trích dẫn, ca dữ liệu kém và phép đo cache. Ghi rõ tính năng nào đã thử và tính năng nào chưa được bật. [Claude Platform Docs](https://platform.claude.com/docs/en/get-started)
