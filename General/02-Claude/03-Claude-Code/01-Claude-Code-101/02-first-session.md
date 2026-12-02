# 02 — Cài đặt và prompt đầu tiên

## Bài 3 — Cài đặt và mở phiên

Terminal, IDE, Desktop và Web là các điểm vào với môi trường và quyền có thể khác nhau. Phiên cục bộ sử dụng thư mục repo và các công cụ trên máy. Với môi trường từ xa, cần kiểm repo, branch, phụ thuộc và những gì phiên có thể truy cập.

**Cách dùng hiệu quả.** Cài theo Quickstart chính thức, rồi kiểm phiên bản, danh tính đăng nhập và thư mục gốc. Trước thao tác ghi, xem trạng thái Git để phân biệt thay đổi từ trước với thay đổi mới.

**Ví dụ.** Nếu Claude liệt kê file ngoài repo dự định, kết thúc và mở lại đúng thư mục. [Quickstart](https://code.claude.com/docs/en/quickstart)

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Theo [Quickstart chính thức](https://code.claude.com/docs/en/quickstart) để cài và đăng nhập. Với CLI, dùng `claude --version`, vào thư mục Git thử nghiệm rồi chạy `claude`. Nếu dùng IDE, desktop hoặc web, chọn đúng thư mục hoặc repo thử tương ứng. Trước khi giao việc, xác nhận tên repo và dùng `git status --short` để ghi trạng thái ban đầu.

**Bài kiểm tra sau cài.** Chạy `git rev-parse --show-toplevel` để đối chiếu thư mục gốc. Trong phiên, yêu cầu liệt kê tên hai file của bài và dừng. Ở terminal bên ngoài, chạy test nền. Nếu lệnh `claude` không tìm thấy, mở terminal mới và làm theo mục PATH của Quickstart. Nếu nhìn thấy repo khác, thoát phiên và mở lại từ đúng thư mục trước khi duyệt quyền.

</details>

## Bài 4 — Prompt đầu tiên và chế độ quyền

Một brief tốt gồm hành vi mong muốn, hành vi cần giữ, giới hạn thay đổi và phép kiểm. Chế độ quyền xác định tool có thể làm gì và dựa trên điều kiện nào cần hỏi. Plan Mode phù hợp lúc cần xác định hướng trước khi sửa.

**Cách dùng hiệu quả.** Bắt đầu ở mức quyền hẹp nhất đáp ứng nhiệm vụ. Với việc chưa rõ, yêu cầu đọc và lập kế hoạch, rồi kiểm giả định. Chỉ nới quyền khi biết lệnh, đích và tác động. Dùng phạm vi repo nhỏ cho các lượt đầu.

**Ví dụ.** Yêu cầu Claude tìm điều kiện chuỗi rỗng, đề xuất test khoảng trắng và dừng. Khi đọc kế hoạch, kiểm hai nhãn cũ được giữ.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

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

</details>
