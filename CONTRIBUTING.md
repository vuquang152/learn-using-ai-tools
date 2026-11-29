# Quy chuẩn biên soạn

Phạm vi ưu tiên hiện tại là `General`. Không mở rộng `SoftwareEngineering` nếu issue hoặc yêu cầu không nêu rõ.

## Cấu trúc một bài học

Mỗi bài học nên có các phần sau khi phù hợp:

1. Mục tiêu.
2. Kiến thức cần có.
3. Vấn đề thực tế.
4. Khái niệm chính.
5. Hướng dẫn từng bước.
6. Ví dụ tốt và ví dụ chưa tốt.
7. Bài thực hành.
8. Tiêu chí hoàn thành.
9. Lỗi thường gặp.
10. Checklist kiểm chứng.
11. Tài liệu tham khảo và ngày cập nhật.

Không bắt buộc dùng đủ 11 heading. Một tutorial ngắn vẫn phải có đầu ra, các bước thao tác, ca lỗi/edge case và tiêu chí hoàn thành.

## Quy ước tên

- Thư mục dùng `PascalCase` cho tên lộ trình cấp cao và `kebab-case` có đánh số cho các bước học.
- Dùng tiền tố `00`, `01`, `02` khi thứ tự học có ý nghĩa.
- Không đánh số các tài nguyên độc lập nếu người học có thể chọn tự do.
- Tên file dùng tiếng Anh ngắn gọn để đường dẫn ổn định; nội dung bên trong viết bằng tiếng Việt.

## Phân loại nội dung

- `lesson`: kiến thức và hướng dẫn.
- `exercise`: bài tập nhỏ, có đầu vào và tiêu chí hoàn thành.
- `project`: bài toán nhiều bước tạo ra sản phẩm hoàn chỉnh.
- `playbook`: quy trình có thể tái sử dụng trong công việc.
- `reference`: tài liệu tra cứu, không bắt buộc đọc tuần tự.

## Quy tắc cho tutorial công cụ

- Bắt đầu từ một job-to-be-done, không bắt đầu bằng danh sách tính năng.
- Dùng dữ liệu giả, công khai hoặc đã được phép sử dụng.
- Tách thao tác tạo draft khỏi gửi, publish, deploy hoặc xóa.
- Có ít nhất một happy path và một failure/edge case.
- Nêu rõ artifact và bằng chứng cần giữ lại.
- Link tới nguồn chính thức và ghi ngày kiểm tra.

## Chất lượng

- Tách khái niệm ổn định khỏi hướng dẫn giao diện dễ lỗi thời.
- Không khẳng định tính năng hoặc giới hạn sử dụng nếu không có nguồn và ngày kiểm tra.
- Ví dụ phải nêu rõ dữ liệu đầu vào, đầu ra mong muốn và cách đánh giá.
- Prompt mẫu cần giải thích mục tiêu, context, constraint và acceptance criteria; không gọi chúng là “prompt thần kỳ”.

## ChangeLog

Không tự tạo changelog cho mọi lần sửa. Chỉ tạo hoặc cập nhật khi yêu cầu có tín hiệu `<commit>`, theo [ChangeLog/README.md](./ChangeLog/README.md).
