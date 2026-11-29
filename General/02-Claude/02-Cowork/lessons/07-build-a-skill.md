# Bài 07 — Dạy Claude cách làm việc bằng Skills

Skill đóng gói một quy trình. `SKILL.md` mô tả mục đích, điều kiện dùng và các bước. Có thể bổ sung mẫu, tài liệu tham chiếu, tài sản hoặc script phục vụ một phần cần làm giống nhau.

**Ví dụ.** Skill bàn giao đọc phiên bản nguồn, đếm việc theo ID, tạo bảng có mã nguồn và ghi các điểm còn mở. Xem [mẫu nội dung](../practice/skill-reference.md).

## Bài thực hành

1. Giao Claude tạo skill từ mẫu. Trả lời các câu hỏi về khi nào kích hoạt, nguồn cần có và định dạng đầu ra. Đọc lại mô tả để giới hạn nó trong nhiệm vụ bàn giao.
2. Nếu có quyền, cài skill trong môi trường thử. Nếu chưa có, dùng nội dung mẫu làm chỉ dẫn trong một phiên thử và ghi rõ cách diễn tập.
3. Gọi skill tường minh với nguồn Sao Mai. Thử một yêu cầu tương đương với chữ khác và một yêu cầu viết lời chúc.
4. Nếu Claude điền người cho T-03, sửa chỉ dẫn để yêu cầu bằng chứng cho cả người và hạn rồi chạy lại.

## Kết quả mong đợi

Hai yêu cầu bàn giao tạo cùng cấu trúc, còn lời chúc không bị ép vào bảng. Bản cuối giữ người của T-03 chưa xác nhận và ghi nguồn từng dòng.

[Bài 7 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks) · [Mục lục khóa](../README.md)
