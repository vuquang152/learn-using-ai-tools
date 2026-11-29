# Bài 05 — Khai báo và thực thi client tool

Khai báo tool có tên, mô tả và JSON Schema đầu vào. Model đề xuất lời gọi. Ứng dụng kiểm quyền và tham số, chạy hàm rồi trả kết quả với đúng ID. Schema mô tả hợp đồng, còn ứng dụng phải kiểm lúc chạy.

**Ví dụ.** Tool chỉ đọc `lookup_policy` nhận `policy_id` kiểu chuỗi. P-REFUND trả quy tắc cần mã giao dịch, còn mã không có trả `policy_not_found`.

## Bài thực hành

1. Chạy `python3 lab.py policy` và `python3 lab.py policy --missing` trong [lab](../practice/README.md).
2. Viết schema yêu cầu `policy_id` kiểu string và giới hạn trường bổ sung. Mô tả rõ tool chỉ tra chính sách mẫu.
3. Lấy một `tool_use` từ demo bài 4. Đổi tên tool và input thành `lookup_policy`, viết `tool_result` tương ứng với cùng ID. Làm lại với mã thiếu và đánh dấu `is_error`.
4. Thử viết một lời gọi sai kiểu hoặc dùng tên tool chưa khai báo. Ghi lý do từ chối và hành vi hoàn thành ca thử.

## Kết quả mong đợi

Có schema, một kết quả thành công, một lỗi có mã cùng ID, và một ca input không hợp lệ. Không thực hiện hành động ngoài danh sách được phép.

[Bài 5 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/what-is-tool-use) · [Mục lục](../README.md)
