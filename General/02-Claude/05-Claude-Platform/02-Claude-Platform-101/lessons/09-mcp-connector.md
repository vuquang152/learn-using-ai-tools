# Bài 09 — Kết nối công cụ bằng MCP

MCP chuẩn hóa cách một server cung cấp công cụ. Client tool do ứng dụng bạn khai báo và chạy. Skill cung cấp quy trình. Với MCP connector của API, bài Academy minh họa phần khai báo server và phần `mcp_toolset` để chọn công cụ từ server.

**Ví dụ.** Đưa tool tra chính sách chỉ đọc vào workflow. Tình huống thiếu mã cần trả lỗi rõ, và tính năng ngoài phạm vi không được đưa vào tập tool.

## Bài thực hành

1. Chạy hai nhánh tra policy trong lab để xác định hợp đồng dữ liệu. Lấy ví dụ server và toolset từ Academy, ghi chỗ đặt URL, tên server và cấu hình phạm vi.
2. Nếu có server thử được phép và môi trường API phù hợp, khai báo nó rồi giới hạn tool vào khả năng đọc cần dùng. Không đưa key hoặc token vào log.
3. Nếu chưa có server từ xa, dùng [MCP server và smoke test cục bộ của Claude Code 101](../../../03-Claude-Code/01-Claude-Code-101/practice/README.md) để quan sát list/call. Tách rõ phép thử stdio cục bộ và kết nối remote qua API.
4. Thử một ID thiếu hoặc server chưa kết nối. Ghi lỗi nào đến từ tool và lỗi nào xảy ra ở kết nối.

## Kết quả mong đợi

Có sơ đồ agent → server → tool, danh sách tool được phép và kết quả của hai nhánh. Báo chính xác đã thử API connector hay chỉ thử stdio.

[Bài 9 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/mcp) · [Mục lục](../README.md)
