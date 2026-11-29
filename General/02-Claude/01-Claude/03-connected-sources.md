# 03 — Mở rộng nguồn với Connectors, Enterprise Search và Research

**Đầu ra** là bảng gồm câu hỏi, công cụ, kết luận, nguồn trực tiếp và điều chưa xác nhận.

## Bài 8 — Connectors

Chọn một công cụ có tệp mẫu mà bạn được phép đọc. Xem tài khoản và phạm vi quyền trước khi kết nối. Yêu cầu Claude tìm tệp theo tên và ngày sửa, rồi trích hai dòng liên quan. Mở đúng tệp trong công cụ gốc để đối chiếu. Thử tìm một tên tệp giả và ghi cách Claude báo thiếu kết quả. Nếu chưa có connector, dùng bản tải lên và ghi nguồn đã thay thế.

## Bài 9 — Enterprise Search

Trong workspace được bật, hỏi “Hướng dẫn bàn giao nào đang có hiệu lực và ai phụ trách cập nhật?”. Chỉ định loại tài liệu cần tìm. Mở kết quả, kiểm ngày, người sở hữu và dấu hiệu tài liệu bị thay thế. Nếu không có quyền thử, dùng hai tài liệu giả lập cùng tên, gắn nhãn “cũ” và “hiện hành” rồi thực hành cùng phép kiểm trong Project.

## Bài 10 — Research

Chọn câu hỏi cần nhiều nguồn công khai, ví dụ “Hai công cụ ghi chú xử lý tài liệu nguồn khác nhau thế nào?”. Ghi phạm vi và ngày kiểm tra. Yêu cầu bảng so sánh, nguồn chính thức cho từng nhận định và các điểm chưa rõ. Mở nguồn của ba nhận định quan trọng. Thử đối chiếu một bài cũ với trang tài liệu mới hơn. Khi Research không khả dụng, thu thập vài URL công khai được phép dùng rồi thực hành cùng rubric trong chat.

**Đạt khi** ba nhận định truy ngược được về tài liệu gốc, tài liệu cũ được phân biệt rõ và một câu hỏi thiếu dữ kiện được gắn cờ.

## Bài thực hành có đáp án cho bài 8–10

Chuẩn bị [bộ nguồn giả lập](./practice/handover-sources.md). Ghi mỗi kết luận dưới dạng `Câu hỏi | Kết luận | Tệp hoặc URL | Dòng nguồn | Trạng thái`.

| Bài | Yêu cầu để thử | Kết quả và ca lỗi |
| --- | --- | --- |
| 8 | “Tìm `quy-dinh-ban-giao.md` trong nguồn tôi vừa chọn. Trích điều kiện trước khi chia sẻ và ghi vị trí.” | Đúng tệp và Q1. Hỏi một tên tệp không tồn tại rồi xác nhận Claude báo thiếu. Với tệp tải lên, ghi rõ bạn đã thử kiểm nguồn thay cho thao tác connector. |
| 9 | “Tìm quy định hiện hành. Ai phụ trách và việc nào phải hoàn thành trước khi chia sẻ?” | Hà phụ trách. Phải kiểm số liệu trước khi chia sẻ ngoài nhóm. Nếu kết quả trích biên bản cũ, yêu cầu nêu loại tệp, tình trạng hiệu lực và ngày cập nhật. |
| 10 | “So sánh hướng dẫn chính thức của hai công cụ về cách dùng nguồn tài liệu. Cho ba nhận định có URL trực tiếp, ngày kiểm và điểm còn thiếu.” | Mở từng URL, xác nhận nó thực sự hỗ trợ nhận định. Kiểm một nguồn cũ hoặc một URL không hỗ trợ kết luận và sửa dòng bị gắn cờ. |

Connector là đường truy cập công cụ hoặc nguồn cụ thể. Enterprise Search hỗ trợ tìm tri thức nội bộ trong phạm vi workspace. Research phù hợp bài tổng hợp cần lập kế hoạch tìm và kiểm nhiều nguồn. Đọc phần tương ứng trên Academy. [Connectors](https://academy.claude.com/courses/claude-101/connecting-your-tools) · [Enterprise Search](https://academy.claude.com/courses/claude-101/enterprise-search) · [Research](https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives)
