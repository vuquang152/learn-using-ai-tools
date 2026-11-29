# Bài 08 — Dùng Skills trong Claude API

Một skill mang quy trình, hướng dẫn và tài nguyên tái sử dụng vào agent. Tool tra dữ liệu hoặc thực hiện thao tác cụ thể. Ở API, bài Academy minh họa việc tải skill lên, quản lý ID và phiên bản, rồi gắn vào cấu hình container của request khi được hỗ trợ.

**Ví dụ.** Skill tạo bản nháp phản hồi chứa chủ đề, bằng chứng và câu hỏi còn mở. Tool `lookup_policy` vẫn chịu trách nhiệm tra mã chính sách.

## Bài thực hành

1. Viết bản `SKILL.md` mẫu với tên, mô tả kích hoạt và ba bước tạo bản nháp. Dùng T-01 và P-REFUND trong [lab](../practice/README.md).
2. Nếu có tính năng API, làm theo ví dụ tải skill của Academy. Ghi ID, phiên bản và cấu hình container, giữ ID workspace ngoài tài liệu chia sẻ. Nếu chạy offline, chỉ lập bản ghi cấu hình với giá trị giả.
3. So hai bản nháp có và không có skill trên cùng ticket. Kiểm ba phần bắt buộc và lý do hỏi mã giao dịch.
4. Thử yêu cầu ngoài phạm vi, chẳng hạn tra trạng thái ticket mà chưa yêu cầu soạn bản nháp. Kiểm workflow không ép định dạng của skill.

## Kết quả mong đợi

Có bản mô tả skill, bằng chứng hai lượt so sánh và log phiên bản hoặc bản mô phỏng. Bản nháp T-01 hỏi mã giao dịch và dẫn P-REFUND.

[Bài 8 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/skills) · [Mục lục](../README.md)
