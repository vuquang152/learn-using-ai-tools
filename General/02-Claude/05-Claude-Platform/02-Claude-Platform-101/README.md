# Claude Platform 101

Khóa cơ bản về cách đưa Claude vào ứng dụng. Bản tiếng Việt theo thứ tự 13 bài của Academy, từ API request đến Managed Agents và Claude Code. [Khóa gốc trên Claude Academy](https://academy.claude.com/courses/claude-platform-101)

## Cách đọc khóa

Tài liệu giải thích cơ chế từ request/response đến quyền của tool và trạng thái của agent. Kiến thức code cơ bản giúp đọc ví dụ. [Lab Sao Mai](./practice/README.md) là tài liệu tự chọn để xem mô phỏng bằng Python 3.10 trở lên.

Để chạy demo thật cần quyền truy cập Claude Console và API key. Học theo SDK và cấu hình của bài Academy tương ứng. Bài dùng Managed Agents, Skills và MCP connector cần môi trường hỗ trợ tính năng đó. API key đặt ngoài repo. Ghi rõ kết quả đo từ API và kết quả đến từ fixture.

## Lộ trình 13 bài

### What is the Claude Platform?

1. [Claude Platform là gì?](./lessons/01-what-is-the-platform.md)
2. [Gửi API request đầu tiên](./lessons/02-first-api-call.md)
3. [Chọn model bằng một phép thử nhỏ](./lessons/03-choosing-model.md)

### Teaching your agent

4. [Hiểu vòng lặp agent](./lessons/04-agent-loop.md)
5. [Khai báo và thực thi client tool](./lessons/05-what-is-tool-use.md)
6. [Thinking và khi nào nên dùng](./lessons/06-thinking.md)

### Extending your agent

7. [Dùng công cụ tích hợp trên Claude Platform](./lessons/07-built-in-tools.md)
8. [Dùng Skills trong Claude API](./lessons/08-skills-in-api.md)
9. [Kết nối công cụ bằng MCP](./lessons/09-mcp-connector.md)
10. [Quản lý context dài](./lessons/10-context-management.md)

### Managed Agents

11. [Managed Agents là gì?](./lessons/11-what-are-managed-agents.md)
12. [Xây Managed Agent đầu tiên và đọc event stream](./lessons/12-first-managed-agent.md)

### Building with Claude Code

13. [Xây tính năng Claude API bằng Claude Code](./lessons/13-build-with-claude-code.md)

## Tự kiểm

Dùng [câu hỏi ôn tập có đáp án](./review-and-quiz.md) để đối chiếu cách chọn model, giới hạn tool và xử lý event. Quiz chính thức và badge nằm trên Academy.
