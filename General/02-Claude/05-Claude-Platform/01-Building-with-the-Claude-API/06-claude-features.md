# 06 · Tính năng Claude

## Cơ chế

Thinking dành tài nguyên cho bài cần suy luận. Ảnh, PDF và file mở rộng loại dữ liệu đầu vào. Trích dẫn chỉ ra vị trí nguồn, caching tái sử dụng tiền tố ổn định và code execution hỗ trợ phép tính kiểm được.

## Cách dùng hiệu quả

Chọn khả năng theo phép kiểm. So trang PDF, đối chiếu phép tính và đọc usage để xác minh cache. So effort trên cùng ca thông qua độ đúng và thời gian.

**Ví dụ.** Khi trang PDF bị thiếu, đánh dấu thiếu dữ liệu. Nếu số liệu đủ, xác minh tổng bằng phép tính độc lập.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là bảng đối chiếu độ đúng, token và thời gian cho một số cấu hình.

1. Tạo ảnh chụp lỗi giả và PDF FAQ có số trang. Hỏi mã lỗi trong ảnh và quy tắc trong PDF. Kiểm giá trị gốc và vị trí trích dẫn. Thử một ảnh mờ hoặc trang PDF thiếu dữ liệu.
2. Với ca cần đối chiếu nhiều điều kiện, thử cấu hình thinking phù hợp model theo tài liệu. Đánh giá câu trả lời bằng kết quả đúng và thời gian thực tế.
3. Nếu được hỗ trợ, dùng Files API để tải lại cùng tài liệu qua file ID và dùng code execution cho một phép tính trên dữ liệu giả. Kiểm bằng phép tính độc lập.
4. Thử prompt caching trên tiền tố FAQ cố định, so với lượt thay đổi tiền tố. Dùng đầu vào đáp ứng ngưỡng cache của model và đọc trường usage để phân biệt cache hit, cache write và lượt thường.

**Đạt khi** có bằng chứng cho trích dẫn, ca dữ liệu kém và phép đo cache. Ghi rõ tính năng nào đã thử và tính năng nào chưa được bật. [Claude Platform Docs](https://platform.claude.com/docs/en/get-started)

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
