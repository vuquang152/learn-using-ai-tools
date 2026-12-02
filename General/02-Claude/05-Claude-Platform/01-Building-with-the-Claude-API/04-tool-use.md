# 04 · Tool use với Claude

## Cơ chế

Tool use phân vai rõ: model đề xuất, ứng dụng kiểm tham số và quyền, chạy tool rồi trả kết quả theo cùng ID. Với server tool, phần thực thi nằm ở phía nền tảng. Mỗi lượt có thể chứa nhiều lời gọi cần giữ quan hệ đúng.

## Cách dùng hiệu quả

Giới hạn tool, lượt, thời gian và tác động. Tách lỗi không tìm thấy, input sai và lỗi hạ tầng. Thao tác ghi cần hợp đồng quyền riêng chứ không suy từ tên tool.

**Ví dụ.** T-99 trả ticket_not_found. Câu trả lời yêu cầu kiểm lại ID thay vì gán trạng thái ticket.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là nhật ký một lượt Claude dùng tool để tra ticket giả.

### Thực hành trong repo

Trong thư mục `practice/`, chạy `python3 tools_demo.py found` và `python3 tools_demo.py missing`. Kỳ vọng T-01 trả `open`, T-99 trả `ticket_not_found` với `is_error`. Chạy `python3 -m unittest -v test_practice.ToolTests` để kiểm các mã gọi, tham số không hợp lệ và giới hạn vòng lặp. [Kết quả mẫu và bài thử](./practice/README.md#bài-04--tool-calling-với-phản-hồi-giả)

### Mở rộng tool gọi được từ Claude

1. Tạo hàm chỉ đọc `get_ticket(ticket_id)` với hai ID mẫu, rồi khai báo tên, mô tả và JSON Schema đầu vào trong request.
2. Khi Claude trả `tool_use`, giữ nguyên lượt assistant, kiểm tên và tham số rồi gọi hàm theo danh sách cho phép. Trả `tool_result` trong lượt user với đúng `tool_use_id`.
3. Cho bài thêm tool `lookup_policy` chỉ đọc. Thử một câu hỏi cần cả hai tool, kiểm từng ID gọi và đặt giới hạn số vòng. Nếu thử streaming đối số, chỉ chạy sau khi JSON hoàn chỉnh và hợp lệ.
4. Với ID không tồn tại, trả lỗi rõ và kiểm Claude phân biệt lỗi tra cứu với trạng thái ticket. Thử web search trên nguồn công khai hoặc thử công cụ chỉnh văn bản trên một bản sao cục bộ nếu được hỗ trợ.

**Đạt khi** trạng thái lấy đúng từ kho mẫu, kết quả gắn đúng lượt gọi và lỗi được ghi mà vòng lặp vẫn kết thúc. [Messages API Python](https://platform.claude.com/docs/en/api/python/messages/create)

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
