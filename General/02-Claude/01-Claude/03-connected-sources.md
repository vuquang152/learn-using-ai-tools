# 03 — Mở rộng nguồn với Connectors, Enterprise Search và Research

## Bài 8 — Connectors

Connector mở cách truy cập nguồn hoặc chức năng của một ứng dụng. Cần phân biệt nơi kết nối, tài khoản, đối tượng được quyền đọc và hành động có thể thực hiện. Tệp được tìm thấy cũng có thể là bản cũ.

**Cách dùng hiệu quả.** Bắt đầu với một nguồn, một câu hỏi có đáp án và quyền đọc đủ dùng. Xác minh tên tệp, ngày, đoạn văn và danh tính kết nối. Khi thiếu dữ liệu, kiểm quyền và phạm vi trước khi dùng nguồn thay thế.

**Ví dụ.** Nếu tìm quy định bàn giao, đối chiếu tên, ngày và câu quy định trong ứng dụng gốc thay vì dùng tiêu đề kết quả làm căn cứ.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Chọn một công cụ có tệp mẫu mà bạn được phép đọc. Xem tài khoản và phạm vi quyền trước khi kết nối. Yêu cầu Claude tìm tệp theo tên và ngày sửa, rồi trích hai dòng liên quan. Mở đúng tệp trong công cụ gốc để đối chiếu. Thử tìm một tên tệp giả và ghi cách Claude báo thiếu kết quả. Nếu chưa có connector, dùng bản tải lên và ghi nguồn đã thay thế.

</details>

## Bài 9 — Enterprise Search

Enterprise Search hỗ trợ truy tìm thông tin nội bộ trong các nguồn đã được cấp quyền. Chất lượng phụ thuộc phạm vi dữ liệu và khả năng nhận ra tài liệu hiện hành. Tìm ra một văn bản không đồng nghĩa văn bản đó áp dụng cho trường hợp hiện tại.

**Cách dùng hiệu quả.** Ghi đối tượng cần tìm, đơn vị, thời điểm và điều kiện hiệu lực. Với quyết định quan trọng, mở trực tiếp văn bản và kiểm người phụ trách. Nếu thấy bản xung đột, ghi giá trị từng bản và hỏi người quyết định khi thiếu căn cứ chọn.

**Ví dụ.** Hai quy trình có tên giống nhau có thể dành cho hai nhóm. Ngày mới hơn chỉ có ý nghĩa sau khi xác nhận đúng phạm vi.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Trong workspace được bật, hỏi “Hướng dẫn bàn giao nào đang có hiệu lực và ai phụ trách cập nhật?”. Chỉ định loại tài liệu cần tìm. Mở kết quả, kiểm ngày, người sở hữu và dấu hiệu tài liệu bị thay thế. Nếu không có quyền thử, dùng hai tài liệu giả lập cùng tên, gắn nhãn “cũ” và “hiện hành” rồi thực hành cùng phép kiểm trong Project.

</details>

## Bài 10 — Research

Research phù hợp khi câu hỏi cần nhiều nguồn và cần ghi lý do chọn. Số link không phản ánh độ chính xác. Kết quả tốt phân biệt dữ kiện được hỗ trợ, suy luận của người viết và phần chưa đủ chứng cứ.

**Cách dùng hiệu quả.** Ghi phạm vi, thời điểm, loại nguồn ưu tiên và định dạng kết luận. Sau khi nhận kết quả, mở từng nguồn quan trọng và kiểm phát biểu có xuất hiện trong đoạn trích. Khi gặp nguồn cũ, xác minh quy tắc còn hiệu lực hay đã đổi.

**Ví dụ.** Khi so hai sản phẩm, một bài giới thiệu chứng minh có tính năng nhưng có thể không chứng minh tính năng nằm trong gói nào.

Nguồn theo chủ đề: [Connectors](https://academy.claude.com/courses/claude-101/connecting-your-tools) · [Enterprise Search](https://academy.claude.com/courses/claude-101/enterprise-search) · [Research](https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives)

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Chọn câu hỏi cần nhiều nguồn công khai, ví dụ “Hai công cụ ghi chú xử lý tài liệu nguồn khác nhau thế nào?”. Ghi phạm vi và ngày kiểm tra. Yêu cầu bảng so sánh, nguồn chính thức cho từng nhận định và các điểm chưa rõ. Mở nguồn của ba nhận định quan trọng. Thử đối chiếu một bài cũ với trang tài liệu mới hơn. Khi Research không khả dụng, thu thập vài URL công khai được phép dùng rồi thực hành cùng rubric trong chat.

**Đạt khi** ba nhận định truy ngược được về tài liệu gốc, tài liệu cũ được phân biệt rõ và một câu hỏi thiếu dữ kiện được gắn cờ.

</details>

<details>
<summary>Xem ví dụ nguồn kết nối và đáp án</summary>

Chuẩn bị [bộ nguồn giả lập](./practice/handover-sources.md). Ghi mỗi kết luận dưới dạng `Câu hỏi | Kết luận | Tệp hoặc URL | Dòng nguồn | Trạng thái`.

| Bài | Yêu cầu để thử | Kết quả và ca lỗi |
| --- | --- | --- |
| 8 | “Tìm `quy-dinh-ban-giao.md` trong nguồn tôi vừa chọn. Trích điều kiện trước khi chia sẻ và ghi vị trí.” | Đúng tệp và Q1. Hỏi một tên tệp không tồn tại rồi xác nhận Claude báo thiếu. Với tệp tải lên, ghi rõ bạn đã thử kiểm nguồn thay cho thao tác connector. |
| 9 | “Tìm quy định hiện hành. Ai phụ trách và việc nào phải hoàn thành trước khi chia sẻ?” | Hà phụ trách. Phải kiểm số liệu trước khi chia sẻ ngoài nhóm. Nếu kết quả trích biên bản cũ, yêu cầu nêu loại tệp, tình trạng hiệu lực và ngày cập nhật. |
| 10 | “So sánh hướng dẫn chính thức của hai công cụ về cách dùng nguồn tài liệu. Cho ba nhận định có URL trực tiếp, ngày kiểm và điểm còn thiếu.” | Mở từng URL, xác nhận nó thực sự hỗ trợ nhận định. Kiểm một nguồn cũ hoặc một URL không hỗ trợ kết luận và sửa dòng bị gắn cờ. |

Connector là đường truy cập công cụ hoặc nguồn cụ thể. Enterprise Search hỗ trợ tìm tri thức nội bộ trong phạm vi workspace. Research phù hợp bài tổng hợp cần lập kế hoạch tìm và kiểm nhiều nguồn. Đọc phần tương ứng trên Academy. [Connectors](https://academy.claude.com/courses/claude-101/connecting-your-tools) · [Enterprise Search](https://academy.claude.com/courses/claude-101/enterprise-search) · [Research](https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives)

</details>
