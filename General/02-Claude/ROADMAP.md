# Roadmap Claude

Roadmap dùng đúng bốn nhóm trên [Claude Academy Courses](https://academy.claude.com/courses) để xác định thứ tự biên soạn. Nội dung vẫn nằm trong [thư mục theo sản phẩm](./README.md) để dễ tra cứu. Ưu tiên hiện tại là hoàn thiện ba khóa cơ bản còn thiếu, theo thứ tự Cowork → Tag → Platform 101.

Đánh dấu hoàn thành khi bản tiếng Việt bao phủ các bài của mục lục chính thức và có thực hành với đầu vào, kết quả mong đợi và cách tự kiểm. Một bài minh họa có thể được dùng trước khi biên soạn trọn khóa. Quiz chính thức và badge nằm trên Academy.

## Start your journey

| Thứ tự | Khóa Academy | Trạng thái trong repo |
| --- | --- | --- |
| 1 | [Claude 101](https://academy.claude.com/courses/claude-101) | **Đủ 13 bài.** Có tình huống xuyên suốt, dữ liệu mẫu và đáp án. [Lộ trình tiếng Việt](./01-Claude/README.md#claude-101) |
| 2 | [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | **Đủ 12 bài.** Có repo Ticket Labels, test và cấu hình mẫu. [Lộ trình tiếng Việt](./03-Claude-Code/01-Claude-Code-101/README.md) |
| 3 | [Introduction to Claude Cowork](https://academy.claude.com/courses/introduction-to-claude-cowork) | **Ưu tiên kế tiếp.** Đối chiếu 14 bài và phát triển bài giao việc nhiều bước thành lộ trình hoàn chỉnh. [Bài hiện có](./02-Cowork/README.md) |
| 4 | [Introduction to Claude Tag](https://academy.claude.com/courses/introduction-to-claude-tag) | **Chờ biên soạn.** Đối chiếu 11 bài và mở rộng từ bài recap trong Slack. [Bài hiện có](./04-Claude-Tag/README.md) |
| 5 | [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101) | **Chờ biên soạn.** Đối chiếu 13 bài và dùng bài phân loại ticket làm điểm bắt đầu. [Bài khởi động](./05-Claude-Platform/README.md#bài-khởi-động) |

Mốc hoàn thành giai đoạn là **5/5 khóa cơ bản** có nội dung tiếng Việt. Hiện có **2/5**.

## Learn the products

Biên soạn sau năm khóa cơ bản. Dùng lại repo Claude Code và bài MCP hiện có làm nền cho lab.

- [ ] [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action) · Có [bài phiên dài và automation](./03-Claude-Code/05-long-sessions-and-automation.md).
- [ ] [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) · Có [bài MCP](./05-Claude-Platform/01-Building-with-the-Claude-API/07-mcp.md).
- [ ] [Model Context Protocol: Advanced topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics) · Học sau khóa MCP nhập môn.
- [ ] [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents) · Có [bài thực hành subagents](./03-Claude-Code/04-subagents-mcp-hooks.md).
- [ ] [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) · Có [bài thực hành skills](./03-Claude-Code/06-project-skills.md).
- [ ] [The AI-native SDLC playbook](https://academy.claude.com/courses/ai-native-sdlc-playbook) · Chờ biên soạn.
- [ ] [Deploying Claude Enterprise with confidence](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence) · Chờ biên soạn.

## Become AI fluent

Ưu tiên ba khóa dùng chung trước. Sau đó chọn khóa theo vai trò để áp dụng vào tình huống thực tế.

- [ ] [AI Fluency: Framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations)
- [ ] [AI capabilities and limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations)
- [ ] [Building effective human-agent teams (beta)](https://academy.claude.com/courses/building-effective-human-agent-teams)

### Theo vai trò

- [ ] [AI Fluency for builders](https://academy.claude.com/courses/ai-fluency-for-builders)
- [ ] [AI Fluency for creative work](https://academy.claude.com/courses/ai-fluency-for-creative-work)
- [ ] [AI Fluency for educators](https://academy.claude.com/courses/ai-fluency-for-educators)
- [ ] [AI Fluency for pK–12 educators](https://academy.claude.com/courses/ai-fluency-for-k-12-educators)
- [ ] [AI Fluency for pK–12 Train the Trainer](https://academy.claude.com/courses/ai-fluency-for-pk-12-train-the-trainer)
- [ ] [Teaching AI Fluency](https://academy.claude.com/courses/teaching-ai-fluency)
- [ ] [AI Fluency for nonprofits](https://academy.claude.com/courses/ai-fluency-for-nonprofits)
- [ ] [AI Fluency for small businesses](https://academy.claude.com/courses/ai-fluency-for-small-businesses)
- [ ] [AI Fluency for students](https://academy.claude.com/courses/ai-fluency-for-students)

## Build with the API

Đây là giai đoạn cuối của roadmap. Dùng kiến thức Claude Platform 101 làm đầu vào và phát triển tiếp project Python đã có.

- [ ] [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) · Đã có lộ trình 10 phần và [project Python cho Messages API, prompt eval và tool calling](./05-Claude-Platform/01-Building-with-the-Claude-API/practice/README.md). Cần mở rộng phần còn lại theo 67 bài của Academy.
- [ ] [Tool use with the Messages API](https://academy.claude.com/courses/tool-use-with-the-messages-api) · Có [bài tool use](./05-Claude-Platform/01-Building-with-the-Claude-API/04-tool-use.md).
- [ ] [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) · Có [bài prompt evaluation](./05-Claude-Platform/01-Building-with-the-Claude-API/02-prompt-evaluation.md).
- [ ] [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) · Chờ biên soạn.
- [ ] [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) · Chờ biên soạn.
