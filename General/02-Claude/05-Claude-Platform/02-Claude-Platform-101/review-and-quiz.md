# Tự kiểm · Claude Platform 101

1. Phân loại một ticket đã có đủ dữ liệu cần chat, API đơn, workflow hay agent? Khi nào thay đổi cách chọn?
2. Trong Messages API, bạn kiểm trường nào để phân biệt câu trả lời hoàn chỉnh và phản hồi dừng vì hết token?
3. Khi có hai model, bạn so chất lượng, thời gian và chi phí như thế nào?
4. Khi model trả `tool_use`, ai chạy client tool và liên kết kết quả với lời gọi bằng gì?
5. Skills, tool tích hợp và MCP giải quyết ba nhu cầu nào khác nhau?
6. Caching, compaction, just-in-time context và memory khác nhau ở việc gì?
7. Một managed agent báo `session.status_idle` với `requires_action`. Ứng dụng nên làm gì?
8. Claude Code sinh một patch tích hợp API. Cần kiểm gì trước khi dùng?

<details>
<summary>Gợi ý đáp án</summary>

1. Một API request thường đủ cho bài phân loại tự động. Workflow phù hợp khi có chuỗi cố định. Chọn agent nếu hệ thống phải tự quyết định truy xuất hoặc gọi tool nào.
2. Xem `stop_reason` cùng content blocks. `max_tokens` là dấu hiệu kết quả có thể chưa đủ.
3. Chạy cùng dữ liệu, prompt và rubric. Ghi điểm đạt, độ trễ và token hoặc chi phí quan sát được trên cùng ca.
4. Ứng dụng thực thi client tool. Dùng `tool_use_id` để ghép với `tool_result`.
5. Skill là quy trình tái sử dụng. Tool thực hiện một hành động cụ thể. MCP kết nối công cụ do server cung cấp.
6. Caching tái sử dụng tiền tố ổn định. Compaction tóm lịch sử. Just-in-time nạp đúng phần cần ở lượt hiện tại. Memory giữ phát hiện qua lần chạy.
7. Báo đang chờ hành động và xử lý yêu cầu theo hợp đồng. Giữ ID phiên và trạng thái.
8. Đọc diff, kiểm cách cấu hình key, schema, quyền tool, test ca lỗi và điều kiện dừng.

</details>

Làm bài cuối khóa bằng cách chạy [lab](./practice/README.md), rồi giải thích cái gì đã được thực thi và cái gì vẫn là fixture. [Quiz chính thức trên Academy](https://academy.claude.com/courses/claude-platform-101/claude-platform-101-quiz)
