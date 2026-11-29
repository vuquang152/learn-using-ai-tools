# Tạo, chia sẻ và sửa lỗi skill nhiều file

**Đầu ra** là một skill đọc diff và lập bảng review trong repo thử nghiệm.

1. Thực hiện [bài thiết kế skill](../../06-Skills/02-create-and-test.md) để chọn nhiệm vụ và ca kích hoạt. Tạo `.claude/skills/diff-review/SKILL.md` trong repo thử nghiệm với tên `diff-review`, mô tả khi nào dùng và định dạng đầu ra.
2. Đặt rubric trong `references/review-checklist.md`. Thêm chỉ dẫn trong `SKILL.md` để đọc rubric khi review diff. Yêu cầu mỗi nhận xét gồm đường dẫn, bằng chứng và cách kiểm.
3. Gọi `/diff-review` trên một diff mẫu. Sau đó thử yêu cầu giải thích một hàm để kiểm skill có kích hoạt ngoài phạm vi hay không.
4. Cố tình sửa sai đường dẫn rubric. Quan sát kết quả, sửa đường dẫn và chạy lại trong session mới. Đưa cả thư mục skill vào bản chia sẻ của repo thử nghiệm, sau đó thử từ một bản checkout sạch.

**Đạt khi** skill đọc đúng rubric từ checkout sạch và bạn có kết quả trước và sau khi sửa đường dẫn.

Nguồn: [Tạo skill](https://academy.claude.com/tutorials/creating-your-first-skill), [Skill nhiều file](https://academy.claude.com/tutorials/configuration-and-multi-file-skills), [Chia sẻ](https://academy.claude.com/tutorials/sharing-skills) và [Sửa lỗi](https://academy.claude.com/tutorials/troubleshooting-skills).
