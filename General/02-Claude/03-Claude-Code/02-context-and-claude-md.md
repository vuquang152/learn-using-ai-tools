# Tutorial 2 — Context và CLAUDE.md

## Mục tiêu

Giảm việc nhắc lại quy ước dự án mà không nhồi toàn bộ repository vào context.

## Thực hiện

1. Chạy một task đọc hiểu và quan sát Claude tìm file nào. Dùng lệnh context của phiên bản Claude Code hiện tại để xem mức sử dụng; compact khi phần lịch sử cũ không còn cần thiết, clear khi đổi sang task không liên quan.
2. Tạo hoặc tinh gọn `CLAUDE.md`. Chỉ ghi các thông tin có tính ổn định: lệnh build/test, cấu trúc module, quy ước bắt buộc, file không được sửa và định nghĩa hoàn thành.
3. Đặt hướng dẫn cục bộ gần module nếu quy tắc chỉ áp dụng ở đó. Không lặp lại tài liệu có thể được Claude tìm trực tiếp.
4. Mở session mới, giao lại cùng loại task nhưng không nhắc quy ước. Kiểm tra Claude có tự chạy đúng lệnh và tôn trọng phạm vi hay không.

Mẫu tối thiểu:

```md
# Project instructions

## Verify
- Unit: `<command>`
- Full check: `<command>`

## Boundaries
- Không sửa generated files trong `<path>`.
- Thay đổi public API phải được xác nhận trước.

## Done
- Test mục tiêu pass.
- Không có thay đổi ngoài phạm vi trong diff.
```

## Bài thử lỗi

Thêm một chỉ dẫn dài, mơ hồ như “luôn viết code tốt nhất”. So sánh hành vi trước/sau khi thay bằng điều kiện cụ thể có thể kiểm tra. Xóa chỉ dẫn không tạo ra khác biệt hữu ích.

## Bằng chứng hoàn thành

- `CLAUDE.md` ngắn, có lệnh thật và boundary rõ.
- Một session mới tuân thủ file mà không cần lặp prompt.
- Bạn biết khi nào dùng compact, clear và session mới.

Nguồn: [Claude Code 101](https://academy.claude.com/en/courses/claude-code-101), [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action). Kiểm tra ngày 28/11/2026.

