# Bài 08 — Đặt công việc định kỳ theo lịch

Routine chạy theo thời điểm định trước. Khi giao, nêu việc, giờ, múi giờ, nguồn, nơi nhận và cách xử lý dữ liệu thiếu. Sau lượt đầu, dùng phản hồi trong thread để cải thiện, rồi kiểm cách liệt kê, đổi lịch, tạm dừng hoặc dừng.

**Ví dụ.** Thứ Sáu 15:00 giờ Việt Nam, tạo recap nháp cho thread launch của kênh thử.

## Cách hoạt động

Routine lưu thời điểm và nhiệm vụ, rồi trả kết quả ở đích đã chọn. Nguồn có thể đổi theo từng lượt, vì vậy đặc tả cần nêu mốc thời gian và cách báo thiếu. Reply trong thread đầu tiên có thể giúp điều chỉnh đầu ra.

## Cách dùng hiệu quả

Chạy tay để thử nguồn và người nhận trước. Ghi cadence, múi giờ, phạm vi, đầu ra cùng cách dừng. Khi đổi lịch hoặc nguồn, liệt kê các routine đang có để tránh trùng. Với báo cáo nháp, giữ điểm duyệt trước khi nội dung được công bố.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Viết chỉ dẫn với cadence, cột cần có, đích trả và điều kiện báo thiếu. Chạy tay một lượt.
2. Nếu được phép tạo routine thử, kiểm lịch và đích nhận trước khi bật. Nếu diễn tập, vẽ lịch với lượt đầu và lượt sau khi chỉnh.
3. Dựa vào lượt đầu, thêm yêu cầu ghi link của quyết định và liệt kê routine đang có. Tạm dừng hoặc dừng routine thử khi học xong.

### Cách đối chiếu

Có bản nháp đúng phạm vi, lịch gắn múi giờ, ghi chú sửa từ lượt đầu và dấu vết của cách dừng. Khi thread không đủ nguồn, kết quả báo thiếu.

</details>

[Bài 8 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule) · [Bộ dữ liệu mẫu](../practice/README.md) · [Mục lục](../README.md)
