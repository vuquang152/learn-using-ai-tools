# 02 — Cài đặt và prompt đầu tiên

**Đầu ra** là phiên Claude Code đã mở đúng repo và một kế hoạch thay đổi chưa được thực hiện.

## Bài 3 — Cài đặt và mở phiên

Theo [Quickstart chính thức](https://code.claude.com/docs/en/quickstart) để cài và đăng nhập. Với CLI, dùng `claude --version`, vào thư mục Git thử nghiệm rồi chạy `claude`. Nếu dùng IDE, desktop hoặc web, chọn đúng thư mục hoặc repo thử tương ứng. Trước khi giao việc, xác nhận tên repo và dùng `git status --short` để ghi trạng thái ban đầu.

**Bài kiểm tra sau cài.** Chạy `git rev-parse --show-toplevel` để đối chiếu thư mục gốc. Trong phiên, yêu cầu liệt kê tên hai file của bài và dừng. Ở terminal bên ngoài, chạy test nền. Nếu lệnh `claude` không tìm thấy, mở terminal mới và làm theo mục PATH của Quickstart. Nếu nhìn thấy repo khác, thoát phiên và mở lại từ đúng thư mục trước khi duyệt quyền.

## Bài 4 — Prompt đầu tiên và chế độ quyền

Trong Plan Mode, giao việc sau.

```text
Trong repo này, tìm hàm gắn nhãn ticket và các test của nó.
Lập kế hoạch coi nội dung chỉ có khoảng trắng là needs_clarification.
Giữ nguyên nhãn của các ticket hoàn phí và lỗi kỹ thuật.
Nêu file cần sửa, test sẽ thêm và lệnh kiểm. Dừng khi có kế hoạch.
```

So chế độ duyệt thủ công, Accept Edits và Auto theo cách chúng xử lý yêu cầu quyền trên môi trường của bạn. Giữ bài tập ở Plan Mode cho đến khi bạn đọc kế hoạch và sẵn sàng triển khai. Nếu chưa rõ dạng khoảng trắng cần xử lý, hỏi Claude liệt kê giả định rồi chốt dấu cách, tab và xuống dòng.

| Chế độ | Câu hỏi để tự kiểm |
| --- | --- |
| Manual hoặc mặc định | Phiên hỏi duyệt hành động nào theo cấu hình hiện tại? |
| Accept Edits | Bước sửa file có được duyệt sẵn không? Những công cụ khác còn chịu quy tắc nào? |
| Auto nếu được cấp | Quyết định nào có thể được tự xử lý và bạn sẽ kiểm lại bằng gì? |
| Plan Mode | Kế hoạch đã rõ file, ca test và tiêu chí dừng chưa? |

Ghi trạng thái và phạm vi thực tế của phiên. Kế hoạch tốt cần phân biệt chuỗi rỗng đã có test với chuỗi khoảng trắng chưa có test. Nếu thấy đề xuất đổi toàn bộ bộ phân loại, yêu cầu thu hẹp còn thay đổi điều kiện nhận diện đầu vào trống. [Bài prompt đầu tiên của Academy](https://academy.claude.com/courses/claude-code-101/your-first-prompt)

**Đạt khi** bạn mở đúng repo, có kế hoạch kiểm được bằng test và `git status --short` vẫn khớp trạng thái ban đầu.
