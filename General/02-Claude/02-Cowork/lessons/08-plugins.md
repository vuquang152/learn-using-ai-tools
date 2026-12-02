# Bài 08 — Đóng gói quy trình của nhóm bằng Plugins

Plugin kết hợp skills và có thể kèm kết nối cần thiết cho một nhóm công việc. Hai cách gom phổ biến là đóng gói một quy trình nhiều bước hoặc tập hợp các skill độc lập mà cùng nhóm thường dùng.

**Ví dụ.** Plugin Sao Mai có thể gom đọc số liệu → soạn bàn giao → kiểm căn cứ. Một plugin cho nhóm vận hành cũng có thể gom chuẩn bị họp và bàn giao tuần thành hai tác vụ độc lập.

## Cách hoạt động

Plugin có thể gói một chuỗi bước liên tiếp hoặc nhiều khả năng phục vụ cùng một nhóm. Khi thêm plugin, xem lại skill, connector và quyền đi kèm. Việc đóng gói giúp dùng lại cách làm, còn phạm vi hành động do công cụ, tài khoản và thiết lập nơi cài quyết định.

## Cách dùng hiệu quả

Chọn plugin theo một đầu ra cần cải thiện, ví dụ bản chuẩn bị họp, rồi xác định tính năng nào thực sự được dùng. Bắt đầu với dữ liệu mẫu và quyền đọc. Sau khi tùy chỉnh, so với bản trước trên một ca bình thường và một ca thiếu nguồn. Nếu một connector không cần thiết, giữ gói nhỏ hơn để giảm phụ thuộc.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Viết một bản mô tả plugin gồm tên, người dùng, skills, nguồn cần đọc, quyền và đầu ra. Giải thích plugin của bạn thuộc cách gom nào.
2. Trong Claude, nếu được phép, mở Directory, chọn một plugin phù hợp, xem nhà phát hành và các kết nối được yêu cầu. Cài thử trong môi trường học và dùng dữ liệu mẫu. Nếu chưa có quyền, làm bảng năng lực từ màn hình hoặc mô tả khóa học.
3. Thử tùy chỉnh một bước, ví dụ yêu cầu mỗi hàng ghi mã nguồn. Chạy lại trên Sao Mai và so kết quả với trước khi sửa.
4. Nếu plugin yêu cầu quyền gửi email hoặc ghi vào hệ thống cho bài chỉ đọc, bỏ bước đó hoặc dùng bản mô phỏng. Kiểm lần cuối chỉ tạo bản nháp.

### Cách đối chiếu

Có bản mô tả gói, bảng quyền, một ví dụ tùy chỉnh và kết quả của hai lượt chạy hoặc diễn tập. Phần publish cho nhóm nằm ở bài 13.

</details>

[Bài 8 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist) · [Mục lục khóa](../README.md)
