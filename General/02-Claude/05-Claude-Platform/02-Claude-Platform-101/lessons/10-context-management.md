# Bài 10 — Quản lý context dài

Context gồm system prompt, lịch sử, mô tả công cụ, tệp, skills và các khối model cần giữ. Bốn cách trong Academy giải quyết nhu cầu khác nhau: nạp đúng lúc, compaction, caching và memory. Nạp đúng lúc giảm dữ liệu thừa. Compaction giữ nội dung quan trọng từ lịch sử dài. Caching tái sử dụng tiền tố ổn định. Memory lưu thông tin cần dùng qua nhiều lần chạy.

**Ví dụ.** Ticket hoàn phí chỉ cần P-REFUND cho lượt này. Phiên dài có thể tóm các lượt đã xong, cache phần chỉ dẫn cố định và lưu một quyết định đã duyệt vào bộ nhớ của ứng dụng.

## Bài thực hành

1. Trong [lab](../practice/README.md), chạy `python3 lab.py context`. Đếm nguồn được chọn trước khi xây request.
2. Viết tóm tắt thử chứa ID ticket, quy tắc P-REFUND và câu hỏi còn mở. Chạy ca bổ sung mã giao dịch rồi kiểm tóm tắt cũ được cập nhật theo quy tắc.
3. Đánh dấu phần đầu ổn định có thể cache và phần dữ liệu thay đổi theo lượt. Nếu thử thật, xem trường usage tương ứng trước khi kết luận cache ăn.
4. Xác định quyết định nào đáng lưu qua lần chạy và thời điểm cần xem lại. Giả lập một quy tắc cũ để thử cách phát hiện trạng thái lỗi thời.

## Kết quả mong đợi

Lab chọn một trong hai chính sách. Tóm tắt vẫn giữ căn cứ và điểm còn mở. Bạn chỉ ra được bốn cơ chế dùng ở đâu và tránh dùng ký ức cũ như chính sách hiện hành.

[Bài 10 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/context-management) · [Mục lục](../README.md)
