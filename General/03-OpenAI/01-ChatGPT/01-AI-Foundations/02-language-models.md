# 2. Mô hình ngôn ngữ hoạt động thế nào?

Mô hình ngôn ngữ lớn (LLM) học các mẫu từ dữ liệu huấn luyện và sinh văn bản theo ngữ cảnh nhận được. Nó biểu diễn văn bản bằng token, các đơn vị có thể là một từ hoặc một phần của từ. Khả năng sinh văn bản giúp mô hình diễn đạt, tổng hợp và đề xuất phương án. Độ trôi chảy của câu trả lời tự nó không xác nhận độ đúng của dữ kiện.

## Phân biệt ba loại kết quả

| Loại | Ví dụ dự án Mây | Cách đọc |
| --- | --- | --- |
| Dữ kiện trực tiếp | Cập nhật ghi M1 hoàn tất 12/11. | Mở đúng dòng cập nhật và đối chiếu. |
| Kết luận theo quy tắc | Chưa đủ căn cứ bàn giao vì một mốc đang làm và một mốc chưa có xác nhận. | Kiểm cả điều kiện bàn giao và từng trạng thái liên quan. |
| Thông tin chưa biết | Ngày M3 hoàn thành. | Ghi “chưa có xác nhận” khi nguồn chỉ cho biết hạn. |

## Dùng hiểu biết này để giảm lỗi

Câu hỏi “M3 đã hoàn thành ngày nào?” ngầm giả định mốc đã xong. Cách hỏi “Nguồn nào xác nhận M3 đã hoàn thành? Nếu không có, ghi chưa xác nhận” giúp đầu ra phản ánh bằng chứng. Với kết luận quan trọng, nên yêu cầu dòng nguồn và tự mở dòng ấy. Khi cần thông tin mới, cấp một nguồn có hiệu lực hoặc dùng công cụ tra cứu phù hợp rồi kiểm kết quả.
