# Repo mẫu Ticket Labels

Tạo một thư mục mới bên ngoài repo giáo trình. Sao chép [hàm gắn nhãn](./label-ticket.mjs) và [test](./label-ticket.test.mjs) vào đó. Mở terminal trong thư mục mới rồi chạy:

```sh
git init
node --test label-ticket.test.mjs
git add label-ticket.mjs label-ticket.test.mjs
git commit -m "Add ticket labels practice baseline"
```

Kỳ vọng baseline có ba test đạt. Ca chỉ có khoảng trắng được để lại cho bài thực hành. Giữ bản nguồn này làm mốc và thực hiện thay đổi trong bản sao.

## Tệp để làm bài 8–12

Sao chép tệp theo từng bài để biết cơ chế nào tạo ra kết quả.

| Tệp mẫu | Đích trong repo thử |
| --- | --- |
| [Chỉ dẫn repo](./config/CLAUDE.md.example) | `CLAUDE.md` |
| [Subagent review](./config/ticket-reviewer.md) | `.claude/agents/ticket-reviewer.md` |
| [Thư mục skill ticket-review](./config/ticket-review/SKILL.md) và [checklist](./config/ticket-review/checklist.md) | `.claude/skills/ticket-review/` |
| [MCP server](./config/ticket_mcp.py) và [smoke test](./config/smoke_mcp.py) | Cả hai tệp ở gốc repo thử |
| [Cấu hình hook](./config/settings.local.json) và [script kiểm test](./config/check-ticket-hook.mjs) | `.claude/settings.local.json` và `check-ticket-hook.mjs` ở gốc repo |

Nếu repo thử đã có thiết lập Claude, gộp các trường cần thiết thay vì thay tệp. Đặt môi trường ảo MCP và cấu hình cục bộ ngoài phạm vi stage khi tạo commit ở bài tổng hợp.
