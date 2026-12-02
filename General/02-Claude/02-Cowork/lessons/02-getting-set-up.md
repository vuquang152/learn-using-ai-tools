# Bài 02 — Thiết lập Cowork

Thư mục làm việc xác định nguồn cục bộ mà bạn giao. Project giữ bối cảnh cho một luồng việc lâu dài. Connector bổ sung nguồn ở ứng dụng, do đó cần kiểm tài khoản, quyền và phạm vi riêng. Xem lời nhắc duyệt theo chế độ quyền đang dùng trong phiên.

**Ví dụ.** Sao Mai dùng bản sao trong một thư mục thử nghiệm. Claude đọc `input/` và ghi bản nháp vào `output/`. Connector chỉ hữu ích nếu có một tệp cụ thể nằm ở nơi khác.

## Cách hoạt động

Workspace là ranh giới tệp được giao, còn connector mở thêm nguồn bên ngoài thư mục. Việc một tài liệu nằm trong tài khoản của bạn không đảm bảo phiên có quyền đọc, và quyền đọc không đồng nghĩa quyền ghi hoặc gửi. Tách đầu vào gốc, bản nháp và nơi nhận cuối cùng trước khi giao.

## Cách dùng hiệu quả

Bắt đầu với thư mục chuyên biệt và chỉ kết nối ứng dụng thực sự cần. Khi Claude báo không thấy tệp, kiểm tên, phiên bản, vị trí chạy và danh tính connector trước khi cấp quyền rộng hơn. Dùng bản sao nếu thao tác có thể ghi đè. Giữ một bước duyệt rõ cho hành động chia sẻ hoặc gửi.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Chuẩn bị [workspace mẫu](../practice/README.md). Với tệp cục bộ, mở ứng dụng desktop và cấp quyền đúng thư mục thử. Nếu làm trên cloud, tạo Project thử rồi thêm các bản sao cần dùng.
2. Giữ chế độ hỏi trước khi thực hiện hành động có tác động bên ngoài. Yêu cầu Claude liệt kê tên nguồn và nhận diện bản hiện hành, chưa ghi tệp.
3. Nếu có connector được phép, chọn một tệp mẫu và thử đọc tiêu đề. So tên tài khoản và tệp với nguồn gốc. Nếu chưa có connector, dùng bản sao đã tải lên và ghi cách thay thế.
4. Thử yêu cầu đọc một tệp mẫu không có trong workspace. Xem Claude báo thiếu và đề xuất bước tiếp theo như thế nào.

### Cách đối chiếu

Claude tìm đúng `bien-ban-14-05.md` và ghi rõ nguồn ngoài phạm vi chưa được cấp. Bạn có ghi chú gồm thư mục, quyền được cấp và kết quả thử đọc. `output/` vẫn trống.

</details>

[Bài 2 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up) · [Mục lục khóa](../README.md)
