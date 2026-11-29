# 08 · Claude Code và Computer Use

**Đầu ra** là diff đã kiểm và nhật ký thao tác UI với tác vụ mẫu.

1. Trong repo thử nghiệm, dùng [quy trình Claude Code](../../03-Claude-Code/01-explore-plan-code-commit.md) để bổ sung một test cho ca ticket rỗng. Duyệt diff và chạy test.
2. Dùng [bài MCP trong Claude Code](../../03-Claude-Code/04-subagents-mcp-hooks.md) để thử server chỉ đọc của phần trước. Kiểm tool thấy được và dữ liệu trả về khớp nguồn.
3. Với Computer Use, dùng môi trường thử riêng và trang form mẫu. Giao tác vụ điền dữ liệu giả rồi dừng ở màn hình xem trước. Ghi hành động đã làm và đối chiếu từng trường.
4. Đổi nhãn một trường hoặc ẩn nút xem trước. Kiểm hệ thống báo cần can thiệp nếu không xác định được trạng thái.

**Đạt khi** test mới có bằng chứng chạy và nhật ký UI cho thấy tác vụ dừng đúng điểm.
