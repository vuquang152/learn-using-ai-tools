# Bài 09 — Viết yêu cầu Claude có thể thực hiện

Một yêu cầu tốt nêu mục tiêu, nơi tìm dữ liệu, người đọc, tiêu chí ưu tiên, đầu ra và những quyết định người dùng giữ lại. Sau khi Claude làm, xem tệp hoặc tin nhắn thực tế rồi sửa tại điểm sai.

**Ví dụ.** @Claude, dùng thread A-17 và bảng việc để soạn recap nháp cho nhóm launch. Tách quyết định, đề xuất và việc mở. Đính mã nguồn từng dòng. Giữ phần chưa xác nhận và dừng để tôi duyệt.

## Bài thực hành

1. Gửi prompt trong thread thử hoặc dùng bản chép. Trả lời câu hỏi làm rõ về hạn và tên nguồn.
2. Kiểm kế hoạch hoặc cách Claude chọn dữ kiện. Nếu chọn S1 thay cho S3, nói rõ cái nào có hiệu lực.
3. Mở bản recap, đối chiếu giờ, trạng thái sơ đồ và người phụ trách T-03. Thử lại với bản chép thiếu S3 để xem cách Claude xử lý xung đột.

## Kết quả mong đợi

Recap có hai quyết định, một đề xuất, một việc còn mở và căn cứ tương ứng. Khi thiếu S3, Claude nêu không chắc giờ hiện hành nếu nguồn còn lại không xác nhận.

[Bài 9 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with) · [Bộ dữ liệu mẫu](../practice/README.md) · [Mục lục](../README.md)
