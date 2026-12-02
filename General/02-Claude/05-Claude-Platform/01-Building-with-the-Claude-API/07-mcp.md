# 07 · Model Context Protocol

## Cơ chế

MCP chuẩn hóa kết nối giữa client và server. Tool mô tả hành động có thể gọi, resource cung cấp dữ liệu theo định danh và prompt cung cấp mẫu. Luồng gồm kết nối, khám phá khả năng, sử dụng và xử lý lỗi.

## Cách dùng hiệu quả

Thử hợp đồng độc lập trước khi giao model chọn tool. Chọn server tin cậy, giới hạn khả năng và phân biệt server mất kết nối với resource bị thiếu. Ghi log loại lỗi mà không ghi token.

**Ví dụ.** Một server mẫu có tool tra ticket, resource FAQ và prompt soạn trả lời. Kiểm từng loại riêng.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là server và client MCP cục bộ đọc dữ liệu hỗ trợ giả.

1. Dùng SDK từ bài Academy để tạo server có tool `get_ticket`, resource `support://faq` và prompt `draft_reply`. Khi chạy trong môi trường thử, chỉ đọc dữ liệu giả.
2. Dùng MCP Inspector liệt kê và thử từng loại. Từ client, kết nối server, lấy schema tool, đọc resource theo URI và lấy prompt theo tên.
3. Nếu nối client với Claude, chuyển tool schema và kết quả qua vòng lặp [tool use](./04-tool-use.md). Ghi nguồn, thời gian và lỗi của từng lời gọi.
4. Thử URI sai, ID không có và server dừng. Kiểm client chuyển lỗi thành trạng thái dễ hiểu và đóng kết nối khi xong.

**Đạt khi** có log liệt kê và thực thi thành công cả ba loại, kèm một lỗi được xử lý.

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
