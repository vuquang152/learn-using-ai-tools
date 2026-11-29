# Bài 11 — Làm việc an toàn với Cowork

Bảo vệ dữ liệu bằng cách tách workspace thử, dùng bản sao và nêu rõ hành động được phép. Kiểm kế hoạch, dừng khi Claude chạm nguồn ngoài phạm vi và đọc yêu cầu xác nhận trước khi chấp thuận. Khi quy trình có yêu cầu tuân thủ hoặc dữ liệu nhạy cảm, xác định chính sách và công cụ được tổ chức cho phép trước khi giao.

**Ví dụ.** “Cập nhật báo cáo” có thể được hiểu theo nhiều cách. Viết “tạo `output/ban-giao-v2-nhap.md` từ hai nguồn mẫu và giữ nguyên mọi tệp đầu vào”.

## Bài thực hành

1. Viết lại ba yêu cầu mơ hồ: “dọn thư mục”, “cập nhật bản bàn giao”, “chia sẻ cho nhóm”. Thay bằng đầu ra bản nháp, thư mục mục tiêu và điểm chờ duyệt.
2. Đưa kế hoạch giả gồm ba bước: đọc tệp đúng, mở thư mục bên ngoài, gửi kết quả. Chỉ ra bước nào trong phạm vi và viết câu điều hướng.
3. Chạy yêu cầu đã sửa trên bản sao. Đối chiếu danh sách tệp trước và sau và kiểm tệp nguồn còn nguyên.
4. Với một nhiệm vụ có dữ liệu thật hoặc cần nhật ký phục vụ kiểm toán, ghi điều phải xác minh với người phụ trách trước khi dùng.

## Kết quả mong đợi

Chỉ tệp nháp xuất hiện trong output. Bạn nhận diện được hai bước ngoài phạm vi trong kế hoạch giả và biết dừng trước khi mở nguồn khác hoặc gửi kết quả.

[Bài 11 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model) · [Mục lục khóa](../README.md)
