# Claude Platform 101

Khóa cơ bản về cách đưa Claude vào ứng dụng. Bản tiếng Việt theo thứ tự 13 bài của Academy, từ API request đến Managed Agents và Claude Code. [Khóa gốc trên Claude Academy](https://academy.claude.com/courses/claude-platform-101)

## Chuẩn bị

Biết đọc code và dùng terminal. Dùng [lab Sao Mai](./practice/README.md) với Python 3.10 trở lên để mô phỏng model, policy, context và event stream. Các bài về Messages API và tool calls dùng thêm project Python đã có. Lab chạy cục bộ bằng thư viện chuẩn.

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

Lưu một request mẫu, bảng so model, trace tool và log replay sự kiện. Chạy test của lab rồi trả lời [câu hỏi ôn tập có đáp án](./review-and-quiz.md). Quiz chính thức và badge nằm trên Academy.
