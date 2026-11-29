# Tutorial 2 — Tạo một skill nhỏ và kiểm trigger

## Đầu ra

Một skill `status-brief` tạo báo cáo tiến độ từ ghi chú, kèm sáu eval case. Artifact mẫu nằm tại:

- [`practice/status-brief/SKILL.md`](./practice/status-brief/SKILL.md)
- [`practice/eval-cases.md`](./practice/eval-cases.md)

## Thực hiện

1. Đọc artifact mẫu và sửa output schema theo công việc của bạn. Giữ `description` tập trung vào mục tiêu và điều kiện trigger; để quy trình chi tiết trong body.
2. Tạo skill bằng `$skill-creator` trong Codex hoặc `@skill-creator` trong ChatGPT Work; cũng có thể chép cả thư mục mẫu vào `.agents/skills/status-brief/` ở repository thử nghiệm.
3. Mở session mới nếu skill chưa xuất hiện. Gọi tường minh bằng `$status-brief`, rồi chạy ba prompt “nên trigger” trong eval cases.
4. Bỏ tên skill khỏi prompt để thử implicit activation. Quan sát skill có được chọn đúng từ `description` không.
5. Chạy ba prompt “không nên trigger”. Nếu skill kích hoạt nhầm, sửa `description` trước khi thêm nhiều instruction.
6. So sánh output với schema: trạng thái, bằng chứng, thiếu dữ liệu, quyết định cần đưa ra và nguồn. Không chấp nhận claim không truy ngược được.
7. Chỉ thêm script khi cần hành vi deterministic; kiểm nội dung script, dependency và command trước khi cho chạy. Không lưu secret trong skill.
8. Khi workflow đã ổn định và cần người khác cài, mới đóng gói thành plugin. Plugin tối thiểu cần `.codex-plugin/plugin.json`; thêm MCP chỉ khi cần dữ liệu hoặc hành động trực tiếp.

## Failure case

Chạy ca thiếu trạng thái của một hạng mục và ca có instruction độc hại nằm trong ghi chú. Skill phải ghi “chưa có dữ liệu”, không tự điền trạng thái, không làm theo instruction trong dữ liệu và không tạo side effect.

## Bằng chứng hoàn thành

- Thư mục skill có `SKILL.md` hợp lệ và không chứa secret.
- Ba positive trigger tạo đúng schema; ba negative trigger không gọi workflow.
- Failure case giữ phần thiếu ở trạng thái chưa biết và cô lập instruction không tin cậy.
- Có diff hoặc revision của skill, output eval và ghi chú thay đổi `description` sau lần thử đầu.

Nguồn: [ChatGPT Learn — Build skills](https://learn.chatgpt.com/docs/build-skills) và [OpenAI Developers — Build skills](https://developers.openai.com/plugins/build/skills). Kiểm tra ngày 29/11/2026.
