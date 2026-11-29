# 07 · Model Context Protocol

**Đầu ra** là server và client MCP cục bộ đọc dữ liệu hỗ trợ giả.

1. Dùng SDK từ bài Academy để tạo server có tool `get_ticket`, resource `support://faq` và prompt `draft_reply`. Khi chạy trong môi trường thử, chỉ đọc dữ liệu giả.
2. Dùng MCP Inspector liệt kê và thử từng loại. Từ client, kết nối server, lấy schema tool, đọc resource theo URI và lấy prompt theo tên.
3. Nếu nối client với Claude, chuyển tool schema và kết quả qua vòng lặp [tool use](./04-tool-use.md). Ghi nguồn, thời gian và lỗi của từng lời gọi.
4. Thử URI sai, ID không có và server dừng. Kiểm client chuyển lỗi thành trạng thái dễ hiểu và đóng kết nối khi xong.

**Đạt khi** có log liệt kê và thực thi thành công cả ba loại, kèm một lỗi được xử lý.
