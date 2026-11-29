# 04 — Tùy chỉnh Claude Code

**Đầu ra** là một bộ cấu hình thử nghiệm có bằng chứng từ các phiên Claude Code mới. Dùng dữ liệu giả và giữ cấu hình trong repo thử.

Xem [tệp mẫu và vị trí sao chép](./practice/README.md#tệp-để-làm-bài-812). Thêm từng cơ chế một, chạy ca thành công và ca lỗi rồi ghi lại kết quả. Nếu thay nhiều thứ cùng lúc, sẽ khó biết phần nào tạo ra hành vi quan sát được.

## Bài 8 — CLAUDE.md

Tạo `CLAUDE.md` với lệnh `node --test label-ticket.test.mjs`, nhóm nhãn cần giữ và yêu cầu báo test đã chạy. Trong phiên mới, hỏi Claude lệnh kiểm của repo và đối chiếu với tệp. Làm tiếp [bài về CLAUDE.md](../02-context-and-claude-md.md) để tinh gọn hướng dẫn.

Sao chép `CLAUDE.md.example` thành `CLAUDE.md` ở gốc repo thử. Trong phiên mới, hỏi nơi đặt bộ phân loại và lệnh verify mà không nêu lệnh trong prompt. Sau đó giao một thay đổi nhỏ và kiểm báo cáo có nêu test đã chạy. Nếu câu trả lời chỉ đoán, kiểm vị trí tệp và khởi động lại phiên từ gốc repo.

## Bài 9 — Subagents

Tạo subagent review với nhiệm vụ chỉ đọc diff. Giao yêu cầu trả nhận xét kèm đường dẫn và assertion liên quan. Thử đưa một nhận xét giả thiếu bằng chứng và kiểm cách phân biệt với finding có thể tái hiện. Xem [bài subagent, MCP và hook](../04-subagents-mcp-hooks.md).

Sao chép cấu hình `ticket-reviewer.md` vào `.claude/agents/`, mở phiên mới, rồi dùng `/agents` để kiểm subagent xuất hiện. Giao review kèm tiêu chí và nội dung diff vì mẫu chỉ có công cụ đọc file, tìm văn bản và tìm đường dẫn. Hỏi lại với diff thiếu test output. Kỳ vọng reviewer phân biệt điều đã chứng minh với điều cần chạy lại. [Claude Code Docs — Subagents](https://code.claude.com/docs/en/sub-agents)

## Bài 10 — Skills

Tạo skill đóng gói quy trình kiểm diff và test theo [bài project skills](../06-project-skills.md). Gọi skill trên diff mẫu, rồi thử một yêu cầu ngoài phạm vi như giải thích tên hàm. Lưu kết quả của cả hai lần.

Sao chép cả thư mục `ticket-review/` và giữ `checklist.md` cạnh `SKILL.md`. Gọi `/ticket-review` kèm diff và output test. Kỳ vọng bảng có tiêu chí, bằng chứng và trạng thái. Tạm đổi tên checklist để thử trường hợp tham chiếu hỏng. Khôi phục tên, chạy lại và xác nhận Claude đọc đúng tệp. [Claude Code Docs — Skills](https://code.claude.com/docs/en/skills)

## Bài 11 — MCP

Kết nối một server cục bộ chỉ đọc theo hướng dẫn của Academy. Cho server trả ticket mẫu `T-01` với nội dung “Muốn hoàn phí”, rồi kiểm trạng thái kết nối và yêu cầu Claude tra ticket đó. Thử ID không có và kiểm kết quả nêu đúng lỗi tra cứu. Giữ log tool và dữ liệu gốc để đối chiếu.

Sao chép `ticket_mcp.py` và `smoke_mcp.py` vào repo thử. Các lệnh sau dùng shell POSIX trên macOS hoặc Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'mcp>=1,<2'
.venv/bin/python smoke_mcp.py
claude mcp add --transport stdio --scope local ticket-lab -- "$PWD/.venv/bin/python" "$PWD/ticket_mcp.py"
```

Smoke test cần in `MCP: get_ticket, T-01 found, T-99 handled`. Sau đó mở phiên Claude Code và kiểm `/mcp`. Hỏi “Dùng tool của ticket-lab để tra T-01, rồi tra T-99”. Kỳ vọng tool trả “Muốn hoàn phí” và lỗi `ticket_not_found`. Nếu smoke test đạt nhưng Claude báo không kết nối, đối chiếu đường dẫn Python, tệp server và phạm vi cấu hình. [Claude Code Docs — MCP](https://code.claude.com/docs/en/mcp) · [MCP Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/)

## Bài 12 — Hooks

Đặt hook sau thao tác sửa file để chạy lệnh test cục bộ. Kiểm hook trên một chỉnh sửa hợp lệ rồi tạm tạo một assertion sai để thấy hook báo lỗi. Khôi phục assertion và xác nhận test đạt. Lưu cấu hình, sự kiện kích hoạt và output của hai lượt.

Sao chép `settings.local.json` và `check-ticket-hook.mjs` theo bảng tệp mẫu. Chạy `node check-ticket-hook.mjs` trong repo thử. Kỳ vọng dòng `Ticket Labels tests passed.` và exit code 0. Tạm thêm assertion sai và chạy lại để thấy output lỗi và exit code 2. Sau khi khôi phục, kiểm `/hooks` trong Claude Code, rồi yêu cầu một chỉnh sửa vô hại qua Edit hoặc Write. Matcher của bài bắt thao tác của Claude Code. Một chỉnh sửa bằng editor bên ngoài dùng để thử script riêng, không kích hoạt matcher này. [Claude Code Docs — Hooks](https://code.claude.com/docs/en/hooks-guide)

**Đạt khi** mỗi cơ chế để lại một dấu vết kiểm được, từ hướng dẫn được Claude đọc đến output của hook khi test lỗi. [Claude Code 101](https://academy.claude.com/courses/claude-code-101)
