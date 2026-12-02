# Phiên dài, headless và tự động hóa

## Cách hoạt động

Phiên dài cần tiêu chí dừng, ngữ cảnh có thể phục hồi và lệnh kiểm rõ. Headless dùng khi ứng dụng hoặc script điều phối đầu vào và thu kết quả. Tự động hóa ổn định cần quản lý lỗi, đầu ra và tài nguyên.

## Cách dùng hiệu quả

Bắt đầu từ một luồng chạy tay đã kiểm. Ghi tiến độ theo mốc, đặt timeout và giữ log. Khi phiên bị gián đoạn, đọc trạng thái và diff trước khi thử lại để tránh lặp hành động.

<details>
<summary>Xem ví dụ chi tiết và hướng dẫn thao tác</summary>

### Mục tiêu

Chạy công việc ít giám sát nhưng vẫn có checkpoint, giới hạn và bằng chứng để review.

### Thực hiện

1. Chọn một task có thể chia thành 3–5 milestone. Mỗi milestone có artifact, command kiểm tra và điều kiện dừng.
2. Trong phiên tương tác, yêu cầu Claude cập nhật kế hoạch khi phát hiện mới. Compact có chủ đích: summary phải giữ mục tiêu, quyết định, file đã đổi, test và vấn đề mở.
3. Chỉ chuyển sang headless/scheduled run sau khi prompt đã chạy ổn định trong phiên tương tác. Pin repository revision, giới hạn quyền, timeout và output path.
4. Automation phải trả machine-readable status, log lệnh kiểm tra, diff hoặc artifact, và không tự deploy/gửi nếu chưa có approval phù hợp.
5. Mức review tỷ lệ thuận với mức ít giám sát: phiên càng tự chủ, càng cần test độc lập, scan diff và kiểm tra artifact.

### Bài thử lỗi

Cho một command kiểm tra trả exit code khác 0. Run phải dừng hoặc đánh dấu failed; không được báo hoàn thành chỉ vì file đã được tạo.

### Bằng chứng hoàn thành

- Plan có milestone và stop condition.
- Một run có log cả nhánh pass và fail.
- Không có quyền hoặc credential thừa.
- Người khác có thể review kết quả mà không cần đọc toàn bộ transcript.

Nguồn: [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action). Kiểm tra ngày 28/11/2026.

</details>
