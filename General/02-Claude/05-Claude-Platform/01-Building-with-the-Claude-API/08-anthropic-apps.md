# 08 · Claude Code và Computer Use

## Cơ chế

Claude Code làm việc với repo và bằng chứng từ Git cùng test. Computer Use làm việc với trạng thái giao diện nên cần biết trang, quyền và tác động thực tế. Hình thức review khác nhau theo bề mặt.

## Cách dùng hiệu quả

Với repo, đọc diff và chạy test. Với UI, dùng dữ liệu thử và xác nhận trang trước khi điền, giữ điểm dừng trước thao tác gửi khi bài chỉ cần nháp. Xác minh lại nếu giao diện đổi.

**Ví dụ.** Một bản nháp form được kiểm ở màn hình xem trước. Nếu sửa chương trình điền form, phần sửa được kiểm riêng bằng diff và test.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là diff đã kiểm và nhật ký thao tác UI với tác vụ mẫu.

1. Trong repo thử nghiệm, dùng [quy trình Claude Code](../../03-Claude-Code/01-explore-plan-code-commit.md) để bổ sung một test cho ca ticket rỗng. Duyệt diff và chạy test.
2. Dùng [bài MCP trong Claude Code](../../03-Claude-Code/04-subagents-mcp-hooks.md) để thử server chỉ đọc của phần trước. Kiểm tool thấy được và dữ liệu trả về khớp nguồn.
3. Với Computer Use, dùng môi trường thử riêng và trang form mẫu. Giao tác vụ điền dữ liệu giả rồi dừng ở màn hình xem trước. Ghi hành động đã làm và đối chiếu từng trường.
4. Đổi nhãn một trường hoặc ẩn nút xem trước. Kiểm hệ thống báo cần can thiệp nếu không xác định được trạng thái.

**Đạt khi** test mới có bằng chứng chạy và nhật ký UI cho thấy tác vụ dừng đúng điểm.

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
