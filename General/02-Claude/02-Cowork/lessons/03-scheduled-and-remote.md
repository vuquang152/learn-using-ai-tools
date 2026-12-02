# Bài 03 — Việc phù hợp, lịch chạy và theo dõi từ xa

Cowork có giá trị khi công việc có nhiều bước, đầu vào là tệp hoặc cần lấy dữ kiện từ vài công cụ. Với việc lặp lại, lịch chạy cần có tần suất, múi giờ, nguồn, đầu ra và điều kiện dừng. Kiểm nơi tác vụ chạy và khả năng truy cập nguồn khi theo dõi từ thiết bị khác.

**Ví dụ.** Mỗi thứ Sáu lúc 15:00 theo giờ Việt Nam, đọc các bản sao của Sao Mai và lưu bản nháp. Nếu thiếu biên bản hiện hành, ghi phần còn thiếu. Bản nháp chờ duyệt.

## Cách hoạt động

Tác vụ theo lịch chạy dựa trên một yêu cầu được lưu. Thiết bị bạn dùng để theo dõi và môi trường thực thi là hai việc khác nhau. Một phiên mở từ điện thoại có thể xem tiến độ, nhưng vẫn phụ thuộc vào việc môi trường thực thi truy cập được những nguồn đã chỉ định.

## Cách dùng hiệu quả

Chuẩn hóa công việc bằng một lần chạy theo yêu cầu trước. Chỉ đặt lịch khi có nguồn cập nhật đều, định dạng đầu ra rõ và cách xử lý khi thiếu dữ liệu. Ghi rõ múi giờ, điểm nhận, cách dừng và quy tắc tránh tạo bản trùng. Dùng chế độ tạo nháp ở các lượt đầu để có thể kiểm trước khi sử dụng.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Phân loại ba việc: tóm tắt một câu, làm bản bàn giao từ nhiều tệp, và tổng hợp tuần từ tệp cùng portal. Chọn một việc lặp lại.
2. Viết yêu cầu lịch có tên, giờ, múi giờ, phạm vi và đường dẫn đầu ra. Chạy tay một lượt trên workspace mẫu rồi xem kết quả.
3. Nếu tài khoản có lịch chạy, tạo lịch thử ở chế độ chỉ tạo bản nháp. Kiểm lần chạy kế tiếp và tạm dừng sau bài. Nếu chưa có, lưu lịch dưới dạng đề bài và mô phỏng một lượt chạy tay.
4. Mở cùng tài khoản trên điện thoại hoặc trình duyệt nếu dùng được. Xác nhận đúng tên phiên và trạng thái. Kiểm riêng tác vụ dùng tệp cục bộ cần máy hoặc Desktop khả dụng theo hướng dẫn của Academy.

### Cách đối chiếu

Có một bản nháp thử, một bản mô tả lịch và bằng chứng cho thấy bạn biết xem trạng thái và dừng lịch. Khi nguồn không khả dụng, nhiệm vụ báo thiếu dữ liệu trước khi kết luận.

</details>

[Bài 3 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/scheduled-tasks) · [Mục lục khóa](../README.md)
