# Bài 13 — Chia sẻ plugin và quy trình với nhóm

Với tổ chức có marketplace riêng, người quản trị hoặc người sở hữu marketplace duyệt và phân phối plugin. Chế độ có thể là cho phép tự cài, cài mặc định hoặc bắt buộc theo chính sách tổ chức. Mỗi plugin dùng chung cần người phụ trách, phiên bản, kiểm thử trước khi cập nhật và lịch xem lại.

**Ví dụ.** Chuẩn bị gói Sao Mai phiên bản 0.1 cho nhóm vận hành tự cài thử. Đính kèm mô tả các skill, quyền chỉ đọc và bằng chứng eval.

## Cách hoạt động

Chia sẻ plugin là chuyển một quy trình đến người dùng mới. Họ cần biết cách cài, nguồn được quyền dùng, khi nào nên kích hoạt và ai hỗ trợ khi kết quả sai. Marketplace của tổ chức có thể do người quản trị kiểm soát với chính sách phân phối khác nhau.

## Cách dùng hiệu quả

Chuẩn bị gói nhỏ có phiên bản, ví dụ, ca eval và điều kiện dừng. Chọn nhóm thử trước và chỉ định một người theo dõi. Khi thay đổi, ghi lại tác động lên quyền và đầu ra, thử lại rồi mới đề xuất phát hành, đồng thời giữ cách quay về phiên bản đã kiểm.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Viết phiếu bàn giao gồm tên plugin, phiên bản, đối tượng, người phụ trách, quyền yêu cầu, ví dụ prompt và giới hạn.
2. Đính kèm kết quả bài 12 và nêu điều kiện đạt trước khi gửi người duyệt. Chọn một cách phân phối cho pilot và giải thích lựa chọn.
3. Nếu chưa có marketplace, mô phỏng bằng phiếu bàn giao và nhờ một người đọc hoặc tự đóng vai người dùng mới. Kiểm họ có làm lại được với nguồn giả.
4. Viết phương án ngừng dùng hoặc trở về bản trước nếu E02 hoặc E04 trượt sau cập nhật. Ghi ai quyết định, người dùng cần được báo điều gì và ngày xem lại.

### Cách đối chiếu

Người duyệt thấy rõ plugin làm gì, quyền nào được yêu cầu và căn cứ nào cho phép thử. Có người sở hữu và phương án thu hồi. Bài hoàn thành với gói đề xuất, trước bước xuất bản trên marketplace thật.

</details>

[Bài 13 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/share-what-you-build-with-your-team) · [Mục lục khóa](../README.md)
