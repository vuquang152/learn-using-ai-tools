# Tutorial 4 — Subagents, MCP và hooks

## Mục tiêu

Phân biệt ba cơ chế mở rộng và dùng đúng cơ chế cho một workflow.

| Cơ chế | Dùng khi | Không dùng để |
| --- | --- | --- |
| Subagent | Tách context và giao một đầu ra độc lập | Chia nhỏ vô cớ một task tuần tự |
| MCP | Cần đọc hoặc thao tác hệ thống bên ngoài qua tool có schema | Nhúng secret vào prompt |
| Hook | Cần quy tắc deterministic ở một lifecycle point | Thay thế mọi reasoning bằng script |

## Thực hiện

1. Tạo một subagent review với đầu vào giới hạn: yêu cầu, diff và rubric. Đầu ra bắt buộc có severity, bằng chứng và đề xuất test.
2. Kết nối một MCP an toàn hoặc mock MCP read-only. Kiểm tra danh sách tool, schema, identity và dữ liệu được gửi trước khi gọi.
3. Tạo một hook không phá hủy, ví dụ chạy formatter/check sau khi sửa hoặc chặn command khớp danh sách nguy hiểm.
4. Chạy cùng một task khi bật/tắt từng cơ chế. Ghi cơ chế nào tạo ra bằng chứng hữu ích và chi phí context/thời gian của nó.

## Bài thử lỗi

- Subagent trả finding không có dòng/bằng chứng: loại finding.
- MCP yêu cầu quyền ghi khi bài chỉ cần đọc: từ chối và đổi cấu hình.
- Hook thất bại: lỗi phải hiện rõ và không được coi task là pass.

## Bằng chứng hoàn thành

Có một cấu hình subagent, một lần gọi MCP có log và một hook được thử cả nhánh pass/fail. Không lưu credential trong repository.

Nguồn: [Build with Claude](https://academy.claude.com/collections/build-with-claude), [Claude Code 101](https://academy.claude.com/en/courses/claude-code-101). Kiểm tra ngày 28/11/2026.

