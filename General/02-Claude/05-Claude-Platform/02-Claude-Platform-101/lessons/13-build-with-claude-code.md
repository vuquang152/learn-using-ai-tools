# Bài 13 — Xây tính năng Claude API bằng Claude Code

Dùng Claude Code để viết bản nháp tích hợp trong repo. Bài Academy bắt đầu từ stub, giao hợp đồng tool cùng kịch bản, rồi kiểm diff và test. Dùng hướng dẫn Claude API của công cụ nếu phiên có hỗ trợ và kiểm SDK hoặc phiên bản API trong tài liệu chính thức.

**Ví dụ.** Thêm tool chỉ đọc `lookup_policy` vào ứng dụng mẫu. Tool trả P-REFUND và lỗi rõ với mã lạ.

## Bài thực hành

1. Sao chép lab vào Git repo thử hoặc dùng stub TypeScript của Academy để thực hành Tool Runner. Ghi input, output, chính sách chỉ đọc và lệnh test.
2. Giao Claude Code đọc trước rồi đề xuất thay đổi. Duyệt trước khi cài phụ thuộc hoặc gọi mạng. Giao tiếp chỉ tạo patch trong repo thử.
3. Duyệt diff. Chạy `python3 -m unittest -v` nếu dùng lab Python, hoặc lệnh test đã chọn cho stub TypeScript. Tạo thêm một ca input thiếu hoặc tool báo lỗi.
4. Kiểm key nằm ngoài repo, giới hạn lượt tool và bằng chứng cho lỗi. Lưu một bản review với kết quả và việc chưa kiểm. Làm [câu hỏi ôn tập](../review-and-quiz.md).

## Kết quả mong đợi

Có diff nhỏ, hai ca tìm thấy và thiếu được kiểm, và giải thích được ứng dụng tự kiểm schema, quyền và điều kiện dừng ở đâu.

[Bài 13 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/building-with-claude-code) · [Mục lục](../README.md)
