# Bài 09 — Kết nối công cụ bằng MCP

MCP chuẩn hóa cách một server cung cấp công cụ. Client tool do ứng dụng bạn khai báo và chạy. Skill cung cấp quy trình. Với MCP connector của API, bài Academy minh họa phần khai báo server và phần `mcp_toolset` để chọn công cụ từ server.

**Ví dụ.** Đưa tool tra chính sách chỉ đọc vào workflow. Tình huống thiếu mã cần trả lỗi rõ, và tính năng ngoài phạm vi không được đưa vào tập tool.

## Cách hoạt động

MCP là cách chuẩn hóa việc ứng dụng kết nối tới một server công cụ. Claude Code có thể thử server cục bộ qua stdio; API connector dùng server và cấu hình toolset theo kiểu được hỗ trợ. Một ca cục bộ đạt xác nhận hợp đồng mẫu, còn kết nối từ xa có thêm xác thực và mạng.

## Cách dùng hiệu quả

Chọn server do bên đáng tin vận hành, xem tool nào thực sự cần rồi giới hạn quyền và công cụ. Phân biệt lỗi không kết nối, bản ghi không tồn tại và kết quả không đủ căn cứ. Tránh in token xác thực, ghi tên server và loại lỗi để dễ gỡ rối.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Chạy hai nhánh tra policy trong lab để xác định hợp đồng dữ liệu. Lấy ví dụ server và toolset từ Academy, ghi chỗ đặt URL, tên server và cấu hình phạm vi.
2. Nếu có server thử được phép và môi trường API phù hợp, khai báo nó rồi giới hạn tool vào khả năng đọc cần dùng. Không đưa key hoặc token vào log.
3. Nếu chưa có server từ xa, dùng [MCP server và smoke test cục bộ của Claude Code 101](../../../03-Claude-Code/01-Claude-Code-101/practice/README.md) để quan sát list/call. Tách rõ phép thử stdio cục bộ và kết nối remote qua API.
4. Thử một ID thiếu hoặc server chưa kết nối. Ghi lỗi nào đến từ tool và lỗi nào xảy ra ở kết nối.

### Cách đối chiếu

Có sơ đồ agent → server → tool, danh sách tool được phép và kết quả của hai nhánh. Báo chính xác đã thử API connector hay chỉ thử stdio.

</details>

[Bài 9 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/mcp) · [Mục lục](../README.md)
