# Mẫu nội dung cho skill bàn giao

Dùng nội dung sau để yêu cầu Claude tạo skill hoặc làm mẫu khi soạn `SKILL.md`. Giữ tài liệu dự án và đáp án riêng với skill.

```md
---
name: sao-mai-handover
description: Draft or review a weekly Sao Mai operations handover from supplied source files. Use it for handovers, not general writing.
---

1. Xác nhận tên và trạng thái của từng nguồn; ưu tiên biên bản hiện hành.
2. Đọc danh sách công việc; chỉ tính hàng có ID.
3. Xuất bảng hạng mục, người, hạn, trạng thái, nguồn.
4. Ghi chưa xác nhận nếu thiếu dữ kiện. Giữ đề xuất ngoài số việc đã chốt.
5. Đặt tên đầu ra dạng nháp, ghi câu hỏi còn mở và dừng để người dùng duyệt.
```

Phần tham chiếu có thể gồm mẫu bảng và ví dụ đã ẩn dữ liệu. Nếu cần phép tính lặp lại, mô tả công thức trước khi cân nhắc thêm script. Tệp trên dùng để học, còn cài skill thực tế thực hiện theo bài 7.
