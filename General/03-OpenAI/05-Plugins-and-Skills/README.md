# Plugins và Skills cho ChatGPT/Codex

Phần này dùng thuật ngữ hiện hành của OpenAI:

- **Skill** là một thư mục workflow có `SKILL.md`, có thể kèm `scripts/`, `references/`, `assets/` và metadata giao diện. Skill nói **làm việc như thế nào**.
- **MCP server** cung cấp dữ liệu trực tiếp, xác thực, quyền và hành động có kiểm soát. MCP nói agent **có thể đọc hoặc làm gì**.
- **Plugin** là gói cài đặt có thể chứa một hay nhiều skill, MCP server, hook và metadata. Dùng plugin khi cần phân phối workflow hoặc connector như một đơn vị cài đặt.

Không cần plugin cho mọi workflow. Một quy trình nội bộ, chỉ dùng trong một repository và không cần dữ liệu trực tiếp thường nên bắt đầu bằng skill. Chỉ nâng thành plugin khi cần phân phối, ghép connector hoặc quản lý phiên bản như một bundle.

## Chọn đúng hình thức

| Nhu cầu | Nên bắt đầu bằng | Ví dụ |
| --- | --- | --- |
| Lặp lại checklist/format, không gọi dịch vụ ngoài | Skill | Review tài liệu theo rubric của nhóm |
| Cần dữ liệu hoặc hành động trong dịch vụ ngoài | MCP server + skill | Tìm issue rồi tạo status brief |
| Cần người khác cài cả workflow và connector | Plugin | Bundle quản lý issue cho một team |
| Chỉ là yêu cầu một lần | Prompt rõ | Tóm tắt một tệp duy nhất |

## Surface và cách gọi

| Surface | Skill khả dụng | Plugin | Cách gọi thường dùng |
| --- | --- | --- | --- |
| ChatGPT web/mobile | Qua plugin hoặc capability được workspace cung cấp | Có | `@plugin` hoặc `@skill` |
| ChatGPT desktop / Work | Có | Có | `@plugin`, `@skill`, hoặc mô tả task để tự chọn |
| Codex trong ChatGPT desktop | Có | Có | `$skill` hoặc chọn plugin |
| Codex CLI | Có | Có, qua `/plugins` | `/skills`, `$skill`, `/plugins` |
| Codex IDE extension | Có | **Không** | `/skills` hoặc `$skill` |

Availability còn phụ thuộc plan, workspace policy, authentication và rollout. Hook của plugin cũng không chạy trong mọi môi trường; đặc biệt cloud-orchestrated ChatGPT Work không hỗ trợ plugin hooks.

## Nhóm plugin phổ biến và hữu ích

- **Knowledge và tài liệu:** Google Drive, Notion; dùng để tìm nguồn, so sánh phiên bản và tạo brief có link truy ngược.
- **Giao tiếp:** Gmail, Slack; nên bắt đầu bằng search/read và tạo draft, chưa gửi.
- **Developer workflow:** GitHub, Codex Security; giới hạn vào repository được phép và xác minh finding trước khi sửa.
- **Thiết kế và sản phẩm:** Figma, SVG & 3D Design; kiểm artifact render được và còn chỉnh sửa được.
- **Xây ứng dụng:** các ví dụ `build-web-apps`, Expo, Netlify và Remotion trong kho OpenAI Plugins cho thấy cách ghép nhiều skill với MCP/tool dependency.

Tên và availability có thể đổi. Hãy kiểm Plugins Directory đang hiển thị cho tài khoản thay vì coi danh sách này là catalog cố định.

## Lộ trình thực hành

1. [Chọn, cài và đánh giá plugin/skill](./01-select-install-evaluate.md).
2. [Tạo một skill nhỏ và kiểm trigger](./02-build-a-skill.md).
3. [Thử skills và plugins dành cho software engineer](./03-popular-github-resources.md), bắt đầu với Understand Anything để khám phá codebase. Mỗi mục có cách cài, prompt mẫu và đầu ra để đối chiếu.

Sau ba bài, bạn phải có một evaluation card, một skill chạy được trên dữ liệu mẫu, test trigger/negative trigger và bằng chứng rằng hành động có side effect vẫn cần review.

## Nguồn chính thức

- [ChatGPT Learn — Plugins](https://learn.chatgpt.com/docs/plugins)
- [ChatGPT Learn — Build skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI Developers — Skills](https://developers.openai.com/plugins/concepts/skills)
- [OpenAI Developers — Build skills](https://developers.openai.com/plugins/build/skills)

Kiểm tra ngày 29/11/2026.
