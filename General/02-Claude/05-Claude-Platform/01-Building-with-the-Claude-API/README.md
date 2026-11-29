# Building with the Claude API

Khóa thực hành Python cho người muốn tích hợp Claude vào ứng dụng. Khóa gốc có 67 bài, khoảng 9 giờ và 8 quiz. Tài liệu trong repo gom nội dung thành chín phần thực hành và một bài tổng hợp. [Claude Academy — Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api)

## Chuẩn bị

Biết Python, JSON và cách dùng terminal. Cần API key từ Claude Console cho các lượt gọi thật. Dùng dữ liệu giả và cấu hình key bằng biến môi trường. Bạn có thể thử bộ kiểm và luồng xử lý bằng phản hồi giả trước khi dùng API.

Mở [project Python thực hành](./practice/README.md) cho các bài 01, 02 và 04. Project có lệnh chạy, dữ liệu JSONL, phản hồi giả, kết quả mong đợi và bộ test chạy bằng thư viện chuẩn của Python.

## Lộ trình

| Phần | Sản phẩm thực hành |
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

Dùng cùng một ứng dụng hỗ trợ khách hàng thử nghiệm xuyên suốt. Mỗi phần ghi kết quả cần giữ lại và một ca lỗi để tự kiểm. Quiz và badge thực hiện trên Claude Academy.
