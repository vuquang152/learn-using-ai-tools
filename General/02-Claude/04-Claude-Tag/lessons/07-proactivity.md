# Bài 07 — Cho Claude phản hồi khi không được tag

Phản hồi chủ động có ích khi kênh tập trung vào một loại việc và điều kiện trả lời có thể mô tả rõ. Khởi đầu bằng phạm vi nhỏ, quan sát các phản hồi, biết cách tắt ở mức kênh hoặc thread theo tùy chọn hiện có.

**Ví dụ.** Trong kênh thử, cho Claude đề xuất bước kiểm khi tin nhắn mở đầu bằng `[CAN-KIEM]` và có mã ticket.

## Bài thực hành

1. Viết quy tắc trigger, đầu ra và trường hợp cần im lặng. Giới hạn vai trò ở đề xuất trong thread, không cập nhật tracker.
2. Thử ba tin trong bộ mẫu: một tin có nhãn và mã, một tin chào, một tin có nhãn nhưng thiếu mã. Nếu chưa có quyền, ghi phản hồi kỳ vọng từng tin.
3. Nếu thử trên kênh riêng dành cho bài học, kiểm chức năng tắt ở nơi phù hợp và ghi cách trở lại chỉ trả lời khi được tag.

## Kết quả mong đợi

Tin hợp lệ nhận đề xuất có mã nguồn. Tin chào và tin thiếu mã không kích hoạt. Người học biết dừng phản hồi chủ động khi thấy nhiễu.

[Bài 7 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-tag/proactivity-let-claude-reply-without-being-tagged) · [Bộ dữ liệu mẫu](../practice/README.md) · [Mục lục](../README.md)
