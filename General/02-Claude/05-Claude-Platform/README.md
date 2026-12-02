# Claude Platform

## Khóa học

| Khóa trên Claude Academy | Nội dung | Nội dung trong repo |
| --- | --- | --- |
| [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101) | Làm quen với Claude Platform và API. | [Lộ trình đủ 13 bài và lab Python](./02-Claude-Platform-101/README.md) |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Xây ứng dụng với Messages API, evals, tool use, RAG, MCP và agents. | [Lộ trình và project Python](./01-Building-with-the-Claude-API/README.md) |
| [Tool use with the Messages API](https://academy.claude.com/courses/tool-use-with-the-messages-api) | Khai báo công cụ và xử lý vòng lặp tool calls với Messages API. | [Bài tool use](./01-Building-with-the-Claude-API/04-tool-use.md) |
| [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | Thiết kế dữ liệu và tiêu chí đánh giá đầu ra. | [Bài prompt evaluation](./01-Building-with-the-Claude-API/02-prompt-evaluation.md) |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Làm quen với client, server và các thành phần của MCP. | [Bài MCP](./01-Building-with-the-Claude-API/07-mcp.md) |
| [Model Context Protocol: Advanced topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics) | Mở rộng tích hợp MCP sau khi nắm các thành phần cơ bản. | — |
| [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) | Xây ứng dụng dùng Claude qua Amazon Bedrock. | — |
| [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) | Xây ứng dụng dùng Claude trên Google Cloud. | — |

## Lộ trình theo mức độ

Bắt đầu với [Claude Platform 101](./02-Claude-Platform-101/README.md). [Building with the Claude API](./01-Building-with-the-Claude-API/README.md) nằm ở giai đoạn chuyên sâu của roadmap. Bài khởi động dưới đây làm quen với tình huống dùng xuyên suốt.

## Bài khởi động

Một request phù hợp khi chỉ cần phân loại một ticket. Workflow phù hợp khi cần thêm các bước kiểm và phân luồng cố định. Agent phù hợp khi bước tiếp theo phụ thuộc vào quan sát hoặc công cụ. Cùng một ca, hãy chọn cách đơn giản nhất giữ được phép kiểm.

<details>
<summary>Xem ví dụ phân loại ticket</summary>

**Đầu ra** là bảng thử prompt phân loại yêu cầu hỗ trợ với các nhãn `billing`, `technical` và `needs_clarification`.

1. Bắt đầu bằng một request vì chỉ cần phân loại một đầu vào. Chuyển sang workflow khi cần thêm các bước cố định như validate và chuyển hàng chờ. Chỉ cân nhắc agent nếu bài toán cần tự chọn bước hoặc tool.
2. Trong Claude Console hoặc qua Messages API theo hướng dẫn khóa học, thử prompt trên ba câu mẫu: “Tôi bị tính phí hai lần”, “Trang báo lỗi khi tải tệp” và “Tôi cần giúp”.
3. Yêu cầu mỗi kết quả gồm nhãn và cụm từ làm căn cứ. Kiểm nhãn thuộc tập cho phép trước khi lưu. Thử đầu vào rỗng và ghi trạng thái cần làm rõ.
4. Lưu phiên bản prompt, model đã chọn, kết quả mong đợi và kết quả thực tế. Bài đạt khi ba câu mẫu ra đúng ba nhãn theo thứ tự và đầu vào rỗng có cách xử lý rõ.

Nguồn: [Claude Platform](https://academy.claude.com/products/platform). Khóa học ở đây cũng có các nhánh Amazon Bedrock và Google Cloud khi cần triển khai theo hạ tầng cụ thể.

</details>
