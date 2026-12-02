# Tạo và duy trì skill nhiều tệp

## Cách hoạt động

Skill có mô tả kích hoạt, hướng dẫn chính và tham chiếu. Chia nội dung theo mục đích giúp phần bắt đầu ngắn và giới hạn dữ liệu nạp khi chưa cần. Thay đổi mô tả có thể ảnh hưởng phạm vi áp dụng.

## Cách dùng hiệu quả

Đặt ví dụ dài trong tham chiếu, kiểm đường dẫn tương đối và giữ các ca dùng, cách nói tương đương, ngoài phạm vi. Khi skill chia sẻ được, mô tả phiên bản, phụ thuộc và cách khôi phục.

<details>
<summary>Xem ví dụ chi tiết và hướng dẫn thao tác</summary>

**Đầu ra** là một skill đọc diff và lập bảng review trong repo thử nghiệm.

1. Thực hiện [bài thiết kế skill](../../06-Skills/02-create-and-test.md) để chọn nhiệm vụ và ca kích hoạt. Tạo `.claude/skills/diff-review/SKILL.md` trong repo thử nghiệm với tên `diff-review`, mô tả khi nào dùng và định dạng đầu ra.
2. Đặt rubric trong `references/review-checklist.md`. Thêm chỉ dẫn trong `SKILL.md` để đọc rubric khi review diff. Yêu cầu mỗi nhận xét gồm đường dẫn, bằng chứng và cách kiểm.
3. Gọi `/diff-review` trên một diff mẫu. Sau đó thử yêu cầu giải thích một hàm để kiểm skill có kích hoạt ngoài phạm vi hay không.
4. Cố tình sửa sai đường dẫn rubric. Quan sát kết quả, sửa đường dẫn và chạy lại trong session mới. Đưa cả thư mục skill vào bản chia sẻ của repo thử nghiệm, sau đó thử từ một bản checkout sạch.

**Đạt khi** skill đọc đúng rubric từ checkout sạch và bạn có kết quả trước và sau khi sửa đường dẫn.

Nguồn: [Tạo skill](https://academy.claude.com/tutorials/creating-your-first-skill), [Skill nhiều file](https://academy.claude.com/tutorials/configuration-and-multi-file-skills), [Chia sẻ](https://academy.claude.com/tutorials/sharing-skills) và [Sửa lỗi](https://academy.claude.com/tutorials/troubleshooting-skills).

</details>
