# Claude Code 101

Khóa mở đầu cho người muốn dùng Claude Code trong repo. Khóa gốc gồm 12 bài, khoảng 1,5 giờ và một quiz. Bản thực hành tiếng Việt gom 12 bài theo bốn cụm của Academy và thêm phần ôn tập. [Claude Academy — Claude Code 101](https://academy.claude.com/courses/claude-code-101)

## Chuẩn bị

Biết thao tác cơ bản với terminal, trình soạn thảo và Git. Cần quyền dùng Claude Code. Lộ trình minh họa bằng CLI, còn phần đọc repo, giao việc và kiểm tra áp dụng được trên các giao diện khác có tính năng tương ứng. [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)

Dùng Node.js 22 trở lên và [repo mẫu Ticket Labels](./practice/README.md) cho toàn khóa. Dữ liệu là ticket giả, test chạy cục bộ, và bạn có thể giữ toàn bộ kết quả trên máy.

Tiến hành theo thứ tự. Bài 1–2 có thể đọc và tự chạy trước khi cài, rồi kiểm lại trong Claude Code ở bài 3–4. Bài 5–7 dùng cùng một thay đổi để luyện test và review. Bài 8–12 dùng [tệp cấu hình mẫu](./practice/README.md#tệp-để-làm-bài-812) để bạn thử từng cơ chế và xem tác dụng trong phiên mới.

## Lộ trình

| Bài gốc | Bài thực hành | Đầu ra |
| --- | --- | --- |
| 1–2 | [Làm quen với coding agent](./01-meet-claude-code.md) | Bản đồ repo và nhật ký đọc, chạy, kiểm |
| 3–4 | [Cài đặt và prompt đầu tiên](./02-first-session.md) | Phiên thử và kế hoạch chưa sửa file |
| 5–7 | [Quy trình hằng ngày](./03-daily-workflow.md) | Thay đổi có test, diff và review độc lập |
| 8–12 | [Tùy chỉnh Claude Code](./04-customize-claude-code.md) | Hướng dẫn repo, subagent, skill, MCP và hook đã thử |
| Ôn tập | [Bài tổng hợp và tự kiểm tra](./05-review-and-quiz.md) | Gói bằng chứng để duyệt thay đổi |

Hoàn thành khóa khi bạn có thể giải thích Claude dựa vào đâu để sửa code, kiểm được kết quả bằng test và diff, và cho thấy ít nhất một cấu hình thực sự được áp dụng trong phiên mới.
