# Repository instructions

## Current scope

- Ưu tiên nội dung trong `General/`.
- Không chỉnh `SoftwareEngineering/` trừ khi người dùng yêu cầu trực tiếp.
- Nội dung học theo dạng tutorial: có artifact, bước thực hiện, failure case và bằng chứng hoàn thành.

## ChangeLog signal

Khi và chỉ khi prompt của người dùng chứa token `<commit>`:

1. Lấy `HEAD` hiện tại làm baseline.
2. Tổng hợp thay đổi đã tracked và untracked trong working tree so với `HEAD`, nhưng loại trừ chính `ChangeLog/` để tránh tự tham chiếu.
3. Tạo hoặc cập nhật `ChangeLog/dd-mm-yy.md` theo ngày địa phương hiện tại. Dấu gạch ngang được dùng trong tên file vì `/` là dấu phân cách thư mục; tiêu đề bên trong dùng `dd/mm/yy`.
4. Ghi SHA ngắn của baseline, phạm vi thay đổi, file chính, thay đổi hành vi/nội dung, cách đã kiểm chứng và phần chưa kiểm chứng.
5. Nếu file ngày đó đã tồn tại, thêm một entry có thời gian thay vì ghi đè entry cũ.
6. Không chạy `git commit`, push hoặc tạo PR trừ khi người dùng yêu cầu riêng.

Không tạo file changelog theo ngày nếu prompt không có `<commit>`.

