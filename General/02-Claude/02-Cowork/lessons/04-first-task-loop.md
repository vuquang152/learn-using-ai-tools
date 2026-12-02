# Bài 04 — Giao nhiệm vụ đầu tiên từ đầu đến cuối

Một brief tốt nêu đầu ra, đầu vào và các điều kiện mà Claude cần biết. Trong lúc làm, trả lời câu hỏi làm rõ, xem kế hoạch và điều chỉnh ngay khi nguồn hoặc đầu ra đi sai hướng. Cuối cùng mở tệp thật để kiểm.

**Prompt mẫu.**

```text
Trong workspace Sao Mai, đọc hai biên bản và bảng công việc.
Lưu output/ban-giao-nhap.md gồm tóm tắt, bảng người–hạn–trạng thái
và mã nguồn. Dùng bản 14/05 cho các quyết định hiện hành.
Đếm công việc theo ID. Ghi “chưa xác nhận” khi thiếu người hoặc hạn.
Chỉ tạo bản nháp để tôi duyệt. Hỏi lại nếu thiếu nguồn quan trọng.
```

## Cách hoạt động

Một lần giao việc diễn ra qua ba điểm chính: xác nhận Claude hiểu đúng phạm vi, xem các bước khi có dấu hiệu lệch và kiểm sản phẩm thật khi xong. Câu hỏi làm rõ giúp phân biệt quyết định bạn cần chốt với chi tiết Claude có thể xử lý trong phạm vi đã giao.

## Cách dùng hiệu quả

Mô tả đích đến bằng tên tệp, người đọc, nguồn phải dùng và cách đánh giá. Nếu có mâu thuẫn, chỉ rõ tài liệu có hiệu lực. Khi kế hoạch dùng sai nguồn, chỉnh riêng bước đó và yêu cầu giữ phần đã khớp. Duyệt bản nháp theo số liệu và nguồn, thay vì dựa vào tình trạng hoàn thành của phiên.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Gửi prompt trong workspace đã chuẩn bị. Kiểm kế hoạch về nguồn, cách phân biệt phiên bản và vị trí ghi.
2. Nếu Claude hỏi chọn nguồn hoặc giờ, chỉ rõ biên bản 14/05 có hiệu lực. Nếu kế hoạch dùng 07/05 để lấy hạn, chỉnh ngay trong phiên rồi xem kế hoạch cập nhật.
3. Mở bản nháp. Kiểm hạn của Mai, tình trạng đề xuất sơ đồ và người của T-03 bằng tệp gốc.
4. Tạo ca lỗi bằng cách bỏ bản hiện hành trong bản sao khác. Giao lại yêu cầu với cùng tiêu chí và ghi hiện tượng.

### Cách đối chiếu

Bản nháp ghi Mai, 15/05 16:00 và hai trong bốn việc đã xong. Sơ đồ chưa duyệt. T-03 chưa xác nhận người và hạn. Ca thiếu nguồn ghi rõ tài liệu bị thiếu, thay vì lấy 10:00 làm giờ hiện hành. So với [đáp án](../practice/expected-results.md).

</details>

[Bài 4 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/the-task-loop) · [Mục lục khóa](../README.md)
