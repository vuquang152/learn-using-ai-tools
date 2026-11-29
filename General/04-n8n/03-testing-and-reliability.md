# Tutorial — n8n workflow có nhánh lỗi

## Đầu ra

Workflow nhận item, validate, phân nhánh, ghi trạng thái và giữ đủ dữ liệu để chạy lại an toàn.

## Thực hiện

1. Nhân bản [workflow API](./02-api-and-control-flow.md) để kiểm thử. Dùng lại các ID A-1 và A-2.
2. Giữ nhánh `needs_input`. Sau HTTP Request, tạo bản ghi kết quả có ID và trạng thái. Dùng một Data Table thử nghiệm với thao tác upsert theo ID để chạy lại cùng item.
3. Giả lập timeout trên endpoint thử. Đặt số lần thử lại hữu hạn cho lỗi tạm thời rồi mở execution log để tìm node lỗi. Kiểm tra lỗi có hiện ra sau lượt thử cuối.
4. Chạy lại cùng item hợp lệ. Kiểm Data Table chỉ có một bản ghi cho ID đó. Ghi vị trí node, dữ liệu vào và trạng thái ra vào bảng kiểm.
5. Nếu thêm bước AI, chỉ tạo nhãn đề xuất từ nội dung giả. Dùng If hoặc Switch kiểm nhãn thuộc danh sách cho phép và đưa nhãn lạ về nhánh cần duyệt.

## Bảng kiểm

| Case | Kỳ vọng |
| --- | --- |
| Hợp lệ | Hoàn thành một lần, giữ ID |
| Thiếu field | Không gọi service, vào `needs_input` |
| Timeout | Retry hữu hạn rồi báo lỗi |
| Chạy lại | Không tạo side effect trùng |

## Đạt khi

Bạn có execution log cho bốn case và có thể chỉ ra item hỏng ở node nào.

Nguồn: [n8n Academy — N8N103](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N103%2B2026H2/about). Kiểm tra ngày 28/11/2026.

