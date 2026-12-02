# Building with the Claude API

Chuyên đề cho người muốn hiểu và tích hợp Claude vào ứng dụng. Khóa gốc có 67 bài, khoảng 9 giờ và 8 quiz. Tài liệu trong repo gom nội dung thành chín nhóm cơ chế và một phần tổng hợp. [Claude Academy — Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api)

## Cách đọc chuyên đề

Kiến thức Python và JSON giúp đọc ví dụ. Mỗi phần giải thích cách hoạt động, lựa chọn thiết kế và cách kiểm. API key chỉ cần khi gọi thật.

[Project Python](./practice/README.md) là phụ lục tùy chọn cho Messages API, eval và tool calling, với dữ liệu JSONL, phản hồi giả và test.

## Lộ trình

| Phần | Chủ đề và ví dụ |
| --- | --- |
| [01 · Messages API](./01-messages-api.md) | Script phân loại ticket, có hội thoại nhiều lượt và streaming |
| [02 · Prompt evaluation](./02-prompt-evaluation.md) | Bộ dữ liệu gắn nhãn và báo cáo điểm |
| [03 · Prompt engineering](./03-prompt-engineering.md) | Hai phiên bản prompt được so trên cùng bộ test |
| [04 · Tool use](./04-tool-use.md) | Tra ticket qua tool chỉ đọc và xử lý lỗi |
| [05 · RAG và Agentic Search](./05-rag-and-search.md) | Tìm đoạn FAQ, trả lời kèm nguồn và so hai cách tìm |
| [06 · Tính năng Claude](./06-claude-features.md) | Báo cáo kiểm ảnh, PDF, trích dẫn và cache |
| [07 · MCP](./07-mcp.md) | Server và client cục bộ với tool, resource và prompt |
| [08 · Claude Code và Computer Use](./08-anthropic-apps.md) | Diff đã duyệt và nhật ký thao tác trên giao diện mẫu |
| [09 · Agents và workflows](./09-agents-and-workflows.md) | Pipeline có routing, log và điều kiện dừng |
| [10 · Bài tổng hợp](./10-final-assessment.md) | Trợ lý hỗ trợ khách hàng chạy từ ticket mẫu đến bản nháp có nguồn |

Các ví dụ xoay quanh ứng dụng hỗ trợ khách hàng. Đối chiếu mỗi quyết định với trường hợp bình thường, thiếu dữ liệu hoặc lỗi công cụ. Quiz và badge thực hiện trên Claude Academy.
