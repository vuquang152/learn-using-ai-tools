# Bài 07 — Dạy Claude cách làm việc bằng Skills

Skill đóng gói một quy trình. `SKILL.md` mô tả mục đích, điều kiện dùng và các bước. Có thể bổ sung mẫu, tài liệu tham chiếu, tài sản hoặc script phục vụ một phần cần làm giống nhau.

**Ví dụ.** Skill bàn giao đọc phiên bản nguồn, đếm việc theo ID, tạo bảng có mã nguồn và ghi các điểm còn mở. Xem [mẫu nội dung](../practice/skill-reference.md).

## Cách hoạt động

Skill mô tả quy trình và khi nào nên áp dụng. Tệp hướng dẫn chỉ cần đủ để Claude nhận diện tác vụ và thực hiện đúng các bước, còn mẫu dài hoặc bảng đối chiếu có thể tách thành tài liệu tham chiếu. Script hữu ích cho phép tính hoặc bước cần lặp chính xác, sau khi có cách kiểm đầu vào và đầu ra.

## Cách dùng hiệu quả

Chọn một quy trình có điểm bắt đầu và kết thúc rõ. Mô tả loại đầu vào, thứ tự thực hiện, định dạng và tình huống cần dừng. Kiểm một yêu cầu đúng phạm vi, một cách nói khác cùng ý và một yêu cầu ngoài phạm vi. Nếu chỉ cách nói chính xác mới kích hoạt, sửa mô tả trước khi nới rộng các bước.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Giao Claude tạo skill từ mẫu. Trả lời các câu hỏi về khi nào kích hoạt, nguồn cần có và định dạng đầu ra. Đọc lại mô tả để giới hạn nó trong nhiệm vụ bàn giao.
2. Nếu có quyền, cài skill trong môi trường thử. Nếu chưa có, dùng nội dung mẫu làm chỉ dẫn trong một phiên thử và ghi rõ cách diễn tập.
3. Gọi skill tường minh với nguồn Sao Mai. Thử một yêu cầu tương đương với chữ khác và một yêu cầu viết lời chúc.
4. Nếu Claude điền người cho T-03, sửa chỉ dẫn để yêu cầu bằng chứng cho cả người và hạn rồi chạy lại.

### Cách đối chiếu

Hai yêu cầu bàn giao tạo cùng cấu trúc, còn lời chúc không bị ép vào bảng. Bản cuối giữ người của T-03 chưa xác nhận và ghi nguồn từng dòng.

</details>

[Bài 7 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks) · [Mục lục khóa](../README.md)
