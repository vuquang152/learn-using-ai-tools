# ChangeLog

Folder này lưu snapshot dễ đọc của thay đổi chưa commit so với Git `HEAD` tại thời điểm người dùng gửi tín hiệu `<commit>`.

## Tên file

- Định dạng: `dd-mm-yy.md`, ví dụ `28-11-26.md`.
- Tiêu đề trong file dùng ngày `dd/mm/yy`.
- Dùng dấu `-` trong tên vì dấu `/` sẽ tạo thư mục thay vì một file.
- Nhiều snapshot trong cùng ngày được nối tiếp trong cùng file, mỗi entry có giờ địa phương.

## Nội dung mỗi entry

```md
## HH:mm — từ <short-sha>

### Tóm tắt
- ...

### File/phạm vi chính
- `path`: ...

### Kiểm chứng
- Đã chạy/đã kiểm: ...
- Chưa kiểm: ...
```

Snapshot bao gồm tracked diff và file untracked so với `HEAD`, nhưng không tự liệt kê thay đổi trong `ChangeLog/`. Việc tạo changelog không đồng nghĩa với tạo Git commit.
