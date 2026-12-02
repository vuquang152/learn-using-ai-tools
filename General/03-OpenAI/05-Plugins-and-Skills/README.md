# Skills và Plugins cho ChatGPT/Codex

Chọn theo việc bạn muốn giao cho Codex, chẳng hạn đối soát công thức trong Excel, kiểm bản in DOCX/PDF, chuyển một frame Figma thành component hoặc tạo phụ đề cho clip. Mỗi workflow trong danh mục có cách cài và gọi, prompt thực tế, cùng tiêu chí đối chiếu kết quả.

| Nhánh | Nội dung thực hành |
| --- | --- |
| [01 — Skills](./01-Skills/README.md) | Cài, gọi, tự viết và kiểm thử `SKILL.md`. Bắt đầu với Understand Anything để khám phá một codebase. Tra cứu thêm workflow cho tài liệu, bảng tính, ảnh, video và software engineering. |
| [02 — Plugins](./02-Plugins/README.md) | Cài và kiểm thử gói phân phối một hoặc nhiều workflow. Tra cứu skill đi kèm và các thao tác cụ thể mà plugin cung cấp trong Codex. |

## Chọn workflow theo đầu vào và đầu ra

- **Skills** đóng gói quy trình và tiêu chí kiểm kết quả. Ví dụ, một skill có thể hướng dẫn Codex tìm công thức lệch trong tệp `.xlsx` và tạo báo cáo đối soát.
- **Plugins** phân phối skill và có thể kèm công cụ kết nối. Ví dụ, một plugin có thể cung cấp skill thao tác trực tiếp với workbook đang mở hoặc đọc frame từ đường dẫn Figma. Dịch vụ được kết nối quản lý quyền truy cập.
- Một số skill được phân phối sẵn trong plugin hoặc trong môi trường Codex. Mở bộ chọn của phiên hiện tại để kiểm tên và quyền trước khi dùng.

Trong Codex CLI, mở `/skills` để xem skill, gõ `$` để chọn tên, hoặc mở `/plugins` để duyệt gói. Trên desktop, dùng mục **Plugins** và bộ chọn trong ô nhập. Codex IDE extension hỗ trợ skill độc lập. Các plugin và kết nối cụ thể phụ thuộc môi trường, tài khoản và chính sách workspace. [OpenAI Docs — Build skills](https://learn.chatgpt.com/docs/build-skills) · [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins)

## Nguồn GitHub để tra cứu

| Nguồn | Dùng khi |
| --- | --- |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Cần kiểm chuẩn `SKILL.md`, frontmatter và tài nguyên đi kèm. |
| [openai/plugins](https://github.com/openai/plugins) | Cần tìm ví dụ về manifest, skill đi kèm và kết nối của một plugin Codex. |
| [openai/skills](https://github.com/openai/skills) | Cần đối chiếu ví dụ cũ. README đã đánh dấu kho này deprecated và dẫn sang `openai/plugins`. |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | Cần tìm ý tưởng workflow. Kiểm lại cách gọi, thư mục và tool dependency khi áp dụng mẫu của Copilot cho Codex. |

Ở mỗi repo, xem bản phát hành hoặc lịch sử commit song song với số sao. Chọn một skill phù hợp với đầu vào và artifact bạn có thể kiểm. Các danh mục trong hai nhánh dẫn đến nguồn của từng workflow.
