# 04 — Tùy chỉnh Claude Code

Năm chủ đề dưới đây phân biệt chỉ dẫn dự án, vai trò độc lập, quy trình tái sử dụng, nguồn công cụ và tự động hóa theo sự kiện. [Tệp cấu hình mẫu](./practice/README.md#tệp-để-làm-bài-812) minh họa chúng trên cùng một repo.

## Bài 8 — CLAUDE.md

CLAUDE.md giữ chỉ dẫn lâu dài của codebase, như lệnh test, quy ước dự án và ranh giới thay đổi. Dữ kiện chỉ áp dụng cho một ticket nên nằm trong prompt. Chỉ dẫn có phạm vi và không tự thay đổi quyền tool.

**Cách dùng hiệu quả.** Ưu tiên những điều dễ sai và có thể kiểm, như lệnh test chính xác, thư mục sinh tự động và điều kiện báo kết quả. Giữ ngắn và cập nhật khi lệnh thay đổi. Mở phiên sạch để kiểm chỉ dẫn thực sự được dùng.

**Ví dụ.** Một quy tắc hữu ích là giữ nguyên các nhãn hiện có và báo test đã chạy, thay vì ghi chung chung “hãy viết code tốt”.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Tạo `CLAUDE.md` với lệnh `node --test label-ticket.test.mjs`, nhóm nhãn cần giữ và yêu cầu báo test đã chạy. Trong phiên mới, hỏi Claude lệnh kiểm của repo và đối chiếu với tệp. Làm tiếp [bài về CLAUDE.md](../02-context-and-claude-md.md) để tinh gọn hướng dẫn.

Sao chép `CLAUDE.md.example` thành `CLAUDE.md` ở gốc repo thử. Trong phiên mới, hỏi nơi đặt bộ phân loại và lệnh verify mà không nêu lệnh trong prompt. Sau đó giao một thay đổi nhỏ và kiểm báo cáo có nêu test đã chạy. Nếu câu trả lời chỉ đoán, kiểm vị trí tệp và khởi động lại phiên từ gốc repo.

</details>

## Bài 9 — Subagents

Subagent có vai trò, ngữ cảnh công việc và tập công cụ riêng. Nó phù hợp với việc có thể tách như tìm hiểu module hoặc review diff. Phiên chính tổng hợp kết quả và kiểm giả định trước khi hành động.

**Cách dùng hiệu quả.** Giao câu hỏi cụ thể, nguồn và định dạng trả lại. Công việc review chỉ cần đọc nên giới hạn công cụ tương ứng. Nếu thông tin cần đồng bộ liên tục, giữ trong phiên chính có thể ít tốn công hơn.

**Ví dụ.** Reviewer ở Ticket Labels trả bảng file, assertion và ca tái hiện, còn phiên chính quyết định sửa theo bằng chứng.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Tạo subagent review với nhiệm vụ chỉ đọc diff. Giao yêu cầu trả nhận xét kèm đường dẫn và assertion liên quan. Thử đưa một nhận xét giả thiếu bằng chứng và kiểm cách phân biệt với finding có thể tái hiện. Xem [bài subagent, MCP và hook](../04-subagents-mcp-hooks.md).

Sao chép cấu hình `ticket-reviewer.md` vào `.claude/agents/`, mở phiên mới, rồi dùng `/agents` để kiểm subagent xuất hiện. Giao review kèm tiêu chí và nội dung diff vì mẫu chỉ có công cụ đọc file, tìm văn bản và tìm đường dẫn. Hỏi lại với diff thiếu test output. Kỳ vọng reviewer phân biệt điều đã chứng minh với điều cần chạy lại. [Claude Code Docs — Subagents](https://code.claude.com/docs/en/sub-agents)

</details>

## Bài 10 — Skills

Skill đóng gói tri thức hoặc quy trình tái sử dụng. Mô tả cho biết điều kiện kích hoạt, còn chỉ dẫn chính nói cách thực hiện. Tài liệu tham chiếu bổ sung chi tiết khi cần. Skill không thay cho cơ chế thực thi bắt buộc.

**Cách dùng hiệu quả.** Tách kỹ thuật lặp khỏi dữ liệu từng nhiệm vụ. Viết một mô tả đủ hẹp để tránh kích hoạt nhầm, rồi thử câu gọi trực tiếp, cách diễn đạt tương đương và yêu cầu ngoài phạm vi.

**Ví dụ.** Skill review diff có thể tham chiếu checklist của Ticket Labels. Hook phù hợp hơn nếu cần lệnh test tự chạy theo sự kiện.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Tạo skill đóng gói quy trình kiểm diff và test theo [bài project skills](../06-project-skills.md). Gọi skill trên diff mẫu, rồi thử một yêu cầu ngoài phạm vi như giải thích tên hàm. Lưu kết quả của cả hai lần.

Sao chép cả thư mục `ticket-review/` và giữ `checklist.md` cạnh `SKILL.md`. Gọi `/ticket-review` kèm diff và output test. Kỳ vọng bảng có tiêu chí, bằng chứng và trạng thái. Tạm đổi tên checklist để thử trường hợp tham chiếu hỏng. Khôi phục tên, chạy lại và xác nhận Claude đọc đúng tệp. [Claude Code Docs — Skills](https://code.claude.com/docs/en/skills)

</details>

## Bài 11 — MCP

MCP cho Claude Code truy cập công cụ do server cung cấp. Claude cần thấy cấu hình, kết nối và công cụ trước khi gọi. Việc server báo đang chạy không đảm bảo một tool cụ thể hoặc dữ liệu cần thiết thực sự khả dụng.

**Cách dùng hiệu quả.** Dùng server tin cậy, giới hạn tool và ưu tiên quyền đọc khi đủ. Kiểm list tools trước, sau đó kiểm một ca có dữ liệu và một ca thiếu. Phân biệt lỗi kết nối, lỗi xác thực và không tìm thấy bản ghi.

**Ví dụ.** Server mẫu trả ticket cho T-01 và lỗi thiếu cho T-99. Log hai ca giúp kiểm hợp đồng mà không cần dữ liệu thật.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Kết nối một server cục bộ chỉ đọc theo hướng dẫn của Academy. Cho server trả ticket mẫu `T-01` với nội dung “Muốn hoàn phí”, rồi kiểm trạng thái kết nối và yêu cầu Claude tra ticket đó. Thử ID không có và kiểm kết quả nêu đúng lỗi tra cứu. Giữ log tool và dữ liệu gốc để đối chiếu.

Sao chép `ticket_mcp.py` và `smoke_mcp.py` vào repo thử. Các lệnh sau dùng shell POSIX trên macOS hoặc Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'mcp>=1,<2'
.venv/bin/python smoke_mcp.py
claude mcp add --transport stdio --scope local ticket-lab -- "$PWD/.venv/bin/python" "$PWD/ticket_mcp.py"
```

Smoke test cần in `MCP: get_ticket, T-01 found, T-99 handled`. Sau đó mở phiên Claude Code và kiểm `/mcp`. Hỏi “Dùng tool của ticket-lab để tra T-01, rồi tra T-99”. Kỳ vọng tool trả “Muốn hoàn phí” và lỗi `ticket_not_found`. Nếu smoke test đạt nhưng Claude báo không kết nối, đối chiếu đường dẫn Python, tệp server và phạm vi cấu hình. [Claude Code Docs — MCP](https://code.claude.com/docs/en/mcp) · [MCP Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/)

</details>

## Bài 12 — Hooks

Hook là thao tác tự động gắn với sự kiện của Claude Code. Ví dụ, sau Edit hoặc Write, một hook có thể chạy kiểm tra. Đổi file bằng editor bên ngoài không đi qua sự kiện tool của Claude Code. Xem tác động của hook trong đúng môi trường.

**Cách dùng hiệu quả.** Chọn điểm kích hoạt, matcher và lệnh cho đúng mục tiêu. Giữ lệnh nhanh và dễ quan sát. Thử ca đạt và ca lỗi trước khi chia sẻ. Nếu lệnh không chạy, kiểm phạm vi cấu hình, loại sự kiện và thông báo lỗi.

**Ví dụ.** Hook mẫu chạy test sau khi sửa file. Chạy script độc lập giúp kiểm exit code, còn phiên Claude Code dùng để xác nhận sự kiện thực sự kích hoạt.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Đặt hook sau thao tác sửa file để chạy lệnh test cục bộ. Kiểm hook trên một chỉnh sửa hợp lệ rồi tạm tạo một assertion sai để thấy hook báo lỗi. Khôi phục assertion và xác nhận test đạt. Lưu cấu hình, sự kiện kích hoạt và output của hai lượt.

Sao chép `settings.local.json` và `check-ticket-hook.mjs` theo bảng tệp mẫu. Chạy `node check-ticket-hook.mjs` trong repo thử. Kỳ vọng dòng `Ticket Labels tests passed.` và exit code 0. Tạm thêm assertion sai và chạy lại để thấy output lỗi và exit code 2. Sau khi khôi phục, kiểm `/hooks` trong Claude Code, rồi yêu cầu một chỉnh sửa vô hại qua Edit hoặc Write. Matcher của bài bắt thao tác của Claude Code. Một chỉnh sửa bằng editor bên ngoài dùng để thử script riêng, không kích hoạt matcher này. [Claude Code Docs — Hooks](https://code.claude.com/docs/en/hooks-guide)

**Đạt khi** mỗi cơ chế để lại một dấu vết kiểm được, từ hướng dẫn được Claude đọc đến output của hook khi test lỗi. [Claude Code 101](https://academy.claude.com/courses/claude-code-101)

</details>
