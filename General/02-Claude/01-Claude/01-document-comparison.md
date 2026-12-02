# So sánh hai phiên bản tài liệu

## Cách hoạt động

Đối chiếu phiên bản là tìm phần thay đổi và xác định thông tin hiện hành. Claude có thể lập bảng thay đổi, nhưng cần tên bản, ngày hiệu lực và tiêu chí để phân biệt nội dung sửa với nội dung chỉ chuyển vị trí.

## Cách dùng hiệu quả

Yêu cầu mỗi mục có trích đoạn trước và sau. Giữ thứ tự nguồn, phân biệt đổi nghĩa với đổi cách trình bày và đánh dấu xung đột chưa giải quyết. Ví dụ, giờ mới chỉ thay thế giờ cũ khi biên bản xác nhận.

<details>
<summary>Xem ví dụ chi tiết và hướng dẫn thao tác</summary>

### Đầu ra

Một change matrix giữa hai phiên bản tài liệu và thông báo ngắn chỉ dùng dữ kiện đã xác minh.

### Thực hiện

1. Đặt tên hai file theo phiên bản và tuyên bố bản nào có hiệu lực.
2. Yêu cầu Claude lập inventory theo section trước khi so sánh.
3. So sánh bằng schema: `Hạng mục | Bản cũ | Bản mới | Ảnh hưởng | Căn cứ`. Dùng “không nêu” khi thiếu, không tự suy luận.
4. Mở lại các đoạn có ảnh hưởng cao. Với PDF scan, bảng hoặc chú thích, đối chiếu trực quan.
5. Chỉ sau khi duyệt matrix mới yêu cầu viết thông báo; khóa các dữ kiện không được thay đổi.

### Bài thử lỗi

Đưa một chi tiết chỉ có ở bản cũ. Claude phải đánh dấu “không nêu” ở bản mới thay vì kết luận nó vẫn còn hiệu lực.

### Đạt khi

Mỗi dòng có căn cứ, số liệu được tính lại và thông báo cuối không thêm chi tiết ngoài tài liệu.

Nguồn: [Claude Academy Tutorials](https://academy.claude.com/tutorials). Kiểm tra ngày 28/11/2026.

</details>
