# Bài 01 — Claude Cowork là gì?

Cowork phù hợp khi bạn có thể giao một kết quả cụ thể và để Claude thực hiện nhiều bước trên tệp, ứng dụng đã kết nối hoặc trình duyệt. Với trao đổi từng lượt, bạn thường tiếp tục dẫn dắt cách suy nghĩ hoặc sửa từng đoạn. Claude Code phù hợp khi đầu ra chính là thay đổi và kiểm thử phần mềm.

**Ví dụ.** Hỏi “Trong biên bản đã chốt điều gì?” là một lượt trao đổi. Giao “Đọc biên bản và bảng việc tuần này, tạo bản bàn giao trong thư mục output” là một nhiệm vụ Cowork. Sửa chương trình sinh báo cáo và chạy test là việc của Claude Code.

## Cách hoạt động

Cowork tiếp nhận một mục tiêu rồi dùng ngữ cảnh và công cụ được cấp để triển khai các bước. Kết quả có thể nằm trong một tệp hoặc ứng dụng, nên câu trả lời trong chat chỉ là một phần của phiên làm việc. Nơi chạy tác vụ và nguồn nào có thể truy cập phụ thuộc vào cách bạn mở phiên.

## Cách dùng hiệu quả

Chọn Cowork khi giải thích mong muốn một lần rồi duyệt sản phẩm cuối có lợi hơn trao đổi qua nhiều lượt. Nếu chỉ cần làm rõ một ý, dùng Chat. Nếu yêu cầu xoay quanh diff, test và Git, chọn Claude Code. Đặt tiêu chí cho tệp cuối, ví dụ các quyết định phải có nguồn, để việc duyệt không phụ thuộc vào lời tóm tắt của agent.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Đọc [bộ nguồn Sao Mai](../practice/README.md). Viết ba yêu cầu tương ứng với ba cách làm trên.
2. Với mỗi yêu cầu, ghi đầu vào, đầu ra, bề mặt làm việc và bước bạn sẽ duyệt. Với Cowork, nêu rõ nguồn nào được đọc và tệp nào được tạo.
3. Phân loại lại nếu chỉ cần hỏi nhanh giờ gửi của Mai. Giải thích tại sao yêu cầu hẹp hơn có thể giải quyết ngay trong chat.

### Cách đối chiếu

Bảng ba dòng có ba lựa chọn khác nhau. Dòng Cowork nêu được tệp bản nháp, nguồn và điểm dừng để bạn duyệt. Câu hỏi về giờ gửi có thể trả từ M1 trong một lượt.

</details>

[Bài 1 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/what-is-cowork) · [Mục lục khóa](../README.md)
