# Điều khiển phiên bằng Remote Control

## Cách hoạt động

Remote Control cho phép tiếp tục tương tác với phiên đang chạy từ thiết bị khác tùy cấu hình. Vị trí bạn mở giao diện và vị trí chạy lệnh là hai việc khác nhau.

## Cách dùng hiệu quả

Xác nhận đúng phiên, repo và máy chủ trước khi duyệt. Khi kết nối gián đoạn, kiểm trạng thái và diff trước khi gửi lại lệnh. Thiết bị từ xa phù hợp để theo dõi và chuyển hướng, còn phép kiểm vẫn dựa trên môi trường thực thi.

<details>
<summary>Xem ví dụ chi tiết và hướng dẫn thao tác</summary>

**Đầu ra** là một ghi chú review được tạo trong phiên Claude Code đang chạy ở repo thử nghiệm. Bài cần tài khoản và thiết bị có quyền dùng Remote Control.

1. Mở phiên Claude Code trên máy làm việc và kết nối thiết bị thứ hai theo tutorial của Academy. Xác nhận tên phiên và repo trước khi gửi yêu cầu.
2. Trên thiết bị thứ hai, yêu cầu liệt kê file trong diff và đề xuất hai cách kiểm. Quay lại máy làm việc, đối chiếu kết quả với `git diff --name-only`.
3. Thử ngắt kết nối thiết bị thứ hai khi chưa gửi yêu cầu. Kiểm tra trạng thái kết nối trước khi thử kết nối lại. Đối chiếu transcript để biết yêu cầu nào đã được nhận.

**Đạt khi** bạn nối lại đúng phiên, xác minh được kết quả trên máy làm việc và nhận biết được khi kết nối bị gián đoạn.

Nguồn: [Claude Academy — Using Claude Code Remote Control](https://academy.claude.com/tutorials/using-claude-code-remote-control).

</details>
