# 05 — Tổng kết và tự kiểm tra

## Bài tổng hợp

Giao Claude Code xử lý một thay đổi thứ hai trong repo thử, chẳng hạn nhận diện “đòi hoàn tiền” là `billing`. Viết tiêu chí trước khi sửa. Thêm một test mới và chạy cả bộ để kiểm các nhãn cũ. Dùng `CLAUDE.md` và một trong các cơ chế mở rộng ở bài trước để kiểm lại thay đổi. Lưu prompt, diff, output test và một quyết định review có bằng chứng.

Nếu dùng ví dụ trên, test mới phải từng trả `general` trước fix, sau fix phải trả `billing`. Test khoảng trắng và ba test ban đầu vẫn đạt. Nộp diff, output trước và sau, cùng một bảng review có dẫn chứng. Tự chấm một điểm cho mỗi tiêu chí: đúng phạm vi, có red test, có bộ test xanh, có bằng chứng cấu hình và review có thể kiểm lại. Nếu test hồi quy thất bại, quay lại sửa trước khi chấm.

## Câu hỏi tự kiểm tra

1. Claude đề xuất sửa file khi bạn mới muốn hiểu phạm vi. Bạn chọn chế độ nào và xác nhận trạng thái repo bằng cách nào?
2. Sau khi buộc test mới thất bại, bạn cần kiểm gì trước khi coi bản sửa là xong?
3. Khi nào dùng `/compact`, khi nào dùng `/clear`?
4. Bạn chọn gì để ghi lệnh test của repo, tái sử dụng checklist, tra dữ liệu bên ngoài và tự chạy test sau chỉnh sửa?
5. Subagent review báo lỗi nhưng thiếu vị trí và ca tái hiện. Bạn xử lý thế nào?

<details>
<summary>Gợi ý đáp án</summary>

1. Dùng Plan Mode và đối chiếu `git status --short` hoặc diff với mốc trước khi giao việc.
2. Chạy lại test mới và test cũ, đọc diff và kiểm thay đổi ngoài phạm vi.
3. Dùng `/compact` khi muốn tiếp tục cùng việc với context gọn hơn. Dùng `/clear` khi cần phiên sạch, sau khi lưu ghi chú cần thiết.
4. Lần lượt dùng `CLAUDE.md`, skill, MCP và hook.
5. Hỏi vị trí, tiêu chí bị vi phạm và cách kiểm, rồi tự đối chiếu trước khi chấp nhận nhận xét.

</details>

Làm quiz chính thức và xem điều kiện nhận badge tại [Claude Academy — Claude Code 101](https://academy.claude.com/courses/claude-code-101).
