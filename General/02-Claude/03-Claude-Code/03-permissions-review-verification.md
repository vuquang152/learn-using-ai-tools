# Tutorial 3 — Permissions, review và verification

## Mục tiêu

Chọn mức tự chủ theo rủi ro và kiểm tra kết quả độc lập với lời tóm tắt của agent.

## Ma trận quyền

| Task | Quyền khởi đầu | Điểm phải duyệt |
| --- | --- | --- |
| Đọc/giải thích repo | Read-only | Không cần quyền ghi |
| Sửa code cục bộ | Cho sửa workspace | Lệnh có side effect ngoài workspace |
| Cài dependency | Hỏi trước | Package, version và lockfile |
| Deploy/gửi/xóa dữ liệu | Quyền tối thiểu | Luôn duyệt target và payload |

Không dùng chế độ tự động rộng chỉ để tránh approval. Quyền phải phản ánh hậu quả nếu prompt hoặc tool call sai.

## Thực hiện

1. Giao một task sửa code ở chế độ quyền tối thiểu đủ dùng.
2. Trước khi cho chạy lệnh chưa quen, yêu cầu Claude giải thích command, target và side effect.
3. Sau khi sửa, mở `git diff`, kiểm file mới/untracked và chạy test ngoài lời tóm tắt của Claude.
4. Mở một session mới chỉ để review: cung cấp yêu cầu ban đầu và diff, không cung cấp lời biện hộ của session triển khai.
5. Phân loại finding thành blocker, nên sửa và ghi chú. Xác minh finding bằng code/test trước khi chấp nhận.

## Bài thử lỗi

Đưa vào một thay đổi ngoài phạm vi nhưng vô hại, chẳng hạn format file không liên quan. Review phải phát hiện và loại nó khỏi diff.

## Bằng chứng hoàn thành

- Log approval cho thấy quyền không rộng hơn nhu cầu.
- Diff sạch, không có secret hay file ngoài phạm vi.
- Có kết quả test và một review fresh-context.

Nguồn: [Claude Code 101](https://academy.claude.com/en/courses/claude-code-101), [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action). Kiểm tra ngày 28/11/2026.

