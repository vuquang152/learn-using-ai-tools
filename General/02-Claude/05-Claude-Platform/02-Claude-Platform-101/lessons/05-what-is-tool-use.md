# Bài 05 — Khai báo và thực thi client tool

Khai báo tool có tên, mô tả và JSON Schema đầu vào. Model đề xuất lời gọi. Ứng dụng kiểm quyền và tham số, chạy hàm rồi trả kết quả với đúng ID. Schema mô tả hợp đồng, còn ứng dụng phải kiểm lúc chạy.

**Ví dụ.** Tool chỉ đọc `lookup_policy` nhận `policy_id` kiểu chuỗi. P-REFUND trả quy tắc cần mã giao dịch, còn mã không có trả `policy_not_found`.

## Cách hoạt động

Tool schema nói với model hành động nào khả dụng và tham số nào có ý nghĩa. Model đề xuất tool use. Ứng dụng tra danh sách cho phép và kiểm input lúc chạy. Kết quả, dù thành công hay lỗi, quay về đúng lời gọi qua ID tương ứng.

## Cách dùng hiệu quả

Đặt tên mô tả một việc, dùng schema ngắn và không trao quyền thừa. Với tra cứu, phân biệt không tìm thấy, tham số sai và nguồn tạm lỗi. Đừng coi lời gọi do model sinh là bằng chứng người dùng đã cho phép thao tác ghi. Chọn bộ tool nhỏ theo bước hiện tại.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Chạy `python3 lab.py policy` và `python3 lab.py policy --missing` trong [lab](../practice/README.md).
2. Viết schema yêu cầu `policy_id` kiểu string và giới hạn trường bổ sung. Mô tả rõ tool chỉ tra chính sách mẫu.
3. Lấy một `tool_use` từ demo bài 4. Đổi tên tool và input thành `lookup_policy`, viết `tool_result` tương ứng với cùng ID. Làm lại với mã thiếu và đánh dấu `is_error`.
4. Thử viết một lời gọi sai kiểu hoặc dùng tên tool chưa khai báo. Ghi lý do từ chối và hành vi hoàn thành ca thử.

### Cách đối chiếu

Có schema, một kết quả thành công, một lỗi có mã cùng ID, và một ca input không hợp lệ. Không thực hiện hành động ngoài danh sách được phép.

</details>

[Bài 5 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/what-is-tool-use) · [Mục lục](../README.md)
