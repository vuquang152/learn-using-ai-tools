# Bài 06 — Thinking và khi nào nên dùng

Thinking cho phép model dành thêm tính toán cho bài cần suy luận. Cách bật và chỉnh effort phụ thuộc model. Đọc ví dụ tương ứng trong bài Academy. Đánh giá bằng độ đúng, usage và thời gian trên cùng dữ liệu.

**Ví dụ.** Một ticket có cả lỗi tải PDF và yêu cầu hoàn phí cần phân biệt hai vấn đề. Một ticket nói “bị tính phí hai lần” đơn giản hơn và chỉ đòi hỏi nhãn.

## Bài thực hành

1. Viết hai ca trên và dự kiến thế nào là đúng. Ca phức tạp cần nhận diện cả hai vấn đề, hỏi điều ưu tiên khi đề bài thiếu, và giữ chứng cứ.
2. Nếu có API, chọn hai cấu hình effort được model hỗ trợ từ Academy. Giữ nguyên prompt và dữ liệu, ghi usage và thời gian. Nếu làm offline, lập bảng phép đo và dùng hai đầu ra giả có ghi rõ giả lập.
3. Tạo ca phản hồi bị cắt. Ghi `stop_reason` và quyết định cần chạy lại hay thu hẹp yêu cầu.
4. Chọn mức phù hợp cho từng ca. Dùng giải thích ngắn có căn cứ để duyệt kết quả.

## Kết quả mong đợi

Có bảng so trên cùng ca, lý do lựa chọn cho ca đơn giản và ca khó, cùng cách phát hiện phản hồi chưa hoàn chỉnh.

[Bài 6 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/what-is-thinking) · [Mục lục](../README.md)
