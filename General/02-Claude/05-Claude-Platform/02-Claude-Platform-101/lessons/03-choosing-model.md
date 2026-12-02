# Bài 03 — Chọn model bằng một phép thử nhỏ

So các lựa chọn model bằng nhiệm vụ đại diện thay vì chọn chỉ theo tên dòng. Với cùng prompt và dữ liệu, ghi độ chính xác, độ trễ và token hoặc chi phí quan sát được. Lấy model ID và thông tin tính năng hiện hành từ đường dẫn trong Academy trước khi chạy thật.

**Ví dụ.** Model giả A nhanh hơn trên fixture nhưng gán sai T-03. B chậm hơn trong fixture nhưng nhận ra thiếu dữ kiện.

## Cách hoạt động

Tên dòng model chỉ là điểm bắt đầu. Chất lượng phụ thuộc kiểu nhiệm vụ, prompt và nguồn. Độ trễ cũng chịu ảnh hưởng độ dài context, effort và số lần gọi công cụ. So trên cùng mốc đầu vào giúp biết khác biệt đến từ lựa chọn nào.

## Cách dùng hiệu quả

Xác định ngưỡng chất lượng trước, ví dụ ca thiếu dữ liệu phải báo cần làm rõ. So điểm đạt, lỗi quan trọng, thời gian và token trên ca đại diện. Chọn cấu hình ít tốn nhất trong các cấu hình đạt ngưỡng. Khi đổi model hoặc prompt, chạy lại cùng bộ eval trước khi dùng.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Trong [lab](../practice/README.md), chạy `python3 lab.py models`. Đọc nhãn đúng và giải thích ca làm lệch điểm.
2. Chọn tiêu chí trước khi so, ví dụ “không gán nhãn chắc chắn khi ticket thiếu thông tin”. Lập bảng có số ca đạt, thời gian, token hoặc chi phí.
3. Nếu chạy thật, chọn hai model khả dụng, cố định prompt và ca thử. Tách lỗi giới hạn output khỏi lỗi phân loại trước khi so.
4. Thay nhãn T-03 trong fixture A bằng nhãn đúng, rồi xem lựa chọn đổi ra sao nếu chất lượng ngang nhau.

### Cách đối chiếu

Kết quả gốc A 2/3, B 3/3. 90 và 160 ms là số mô phỏng. Quyết định model dựa vào ngưỡng chất lượng và chi phí, không xem số fixture là benchmark.

</details>

[Bài 3 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model) · [Mục lục](../README.md)
