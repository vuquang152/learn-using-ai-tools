# Tutorial 2 — Context và AGENTS.md

## Mục tiêu

Biến quy ước ngầm của repository thành hướng dẫn ngắn mà Codex có thể tự áp dụng.

## Thực hiện

1. Liệt kê những điều agent thường đoán sai: lệnh test, module ownership, generated files, quy ước migration, hoặc điều kiện hoàn thành.
2. Tạo `AGENTS.md` ở phạm vi chung. Nếu một thư mục con có quy tắc khác, đặt hướng dẫn gần thư mục đó thay vì làm file root phình to.
3. Viết chỉ dẫn có thể hành động và kiểm tra:

```md
## Commands
- Targeted test: `<command>`
- Full verification: `<command>`

## Scope
- Không chỉnh `<generated-path>`.
- Giữ backward compatibility cho `<public-interface>`.

## Completion
- Test mục tiêu và lint pass.
- Báo mọi bước không chạy được.
```

4. Mở chat Codex mới và giao một task không lặp lại các chỉ dẫn trên. Kiểm tra agent đọc đúng file, chọn đúng command và không chạm boundary.
5. Xóa câu mơ hồ hoặc thông tin dễ tự khám phá. Context repository nên ghi quyết định ổn định, không phải transcript của task trước.

## Bài thử lỗi

Tạo hai chỉ dẫn xung đột ở hai cấp. Yêu cầu Codex giải thích chỉ dẫn nào áp dụng cho file mục tiêu; sau đó sửa cấu trúc để không còn mâu thuẫn.

## Bằng chứng hoàn thành

`AGENTS.md` đã được thử ở session mới và tạo ra hành vi khác biệt có ích. Mỗi rule quan trọng có một cách quan sát xem agent đã tuân thủ hay chưa.

Nguồn: [ChatGPT Learn — Developers](https://learn.chatgpt.com/docs/developers). Kiểm tra ngày 28/11/2026.

