# Bài 04 — Hiểu vòng lặp agent

Vòng lặp gồm gửi lịch sử, đọc phản hồi, thực thi tool nếu có, trả kết quả và hỏi model lần sau. Lưu toàn bộ lượt assistant và trả đúng kết quả tool liền sau. Dừng khi kết quả phù hợp hoặc khi cần báo lỗi.

**Ví dụ.** Hỏi trạng thái T-01. Model yêu cầu tra ticket, ứng dụng đọc kho mẫu, rồi gửi kết quả để model viết câu trả lời tiếp theo.

## Bài thực hành

1. Chạy `python3 tools_demo.py found` và `python3 tools_demo.py missing` trong [demo tool calling](../../01-Building-with-the-Claude-API/practice/README.md#bài-04--tool-calling-với-phản-hồi-giả).
2. Dựng bảng `lượt | đầu vào | stop reason | hành động ứng dụng` cho hai lượt. Theo dõi `tool_use` sang `tool_result`, rồi `end_turn`.
3. Chạy lớp test ToolTests của project. Đọc vì sao vòng lặp có giới hạn và điều gì xảy ra khi stop reason yêu cầu tool nhưng thiếu block.
4. Nêu phần giống nhau giữa vòng lặp tự viết và khi dùng Tool Runner. Ghi ai định nghĩa và kiểm chức năng tool trong cả hai cách.

## Kết quả mong đợi

Nhận ra được hai lượt, kết quả tìm thấy hoặc lỗi thiếu mục, và điểm dừng hữu hạn. Có bằng chứng ca lặp lại bị chặn trong test.

[Bài 4 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/the-agent-loop-explained) · [Mục lục](../README.md)
