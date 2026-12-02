# Applied AI Foundations — Từ prompt đến quy trình lặp lại

Khóa này giải thích cách biến một lần dùng ChatGPT thành quy trình người khác có thể hiểu và dùng lại. Ví dụ xuyên suốt là bản tin dự án Mây qua hai kỳ. Năm phần đi theo đề cương Academy. [Applied AI Foundations trên OpenAI Academy](https://academy.openai.com/public/courses/applied-ai-foundations-szsmv)

## 1. Từ prompt đến workflow

Prompt mô tả công việc cần AI làm trong một lần gọi. Workflow mô tả cả cách chuẩn bị đầu vào, các bước xử lý, điều kiện dừng và người duyệt. Workflow có ích khi công việc lặp lại, dữ liệu thay mỗi lần hoặc nhiều người cần làm theo cùng một tiêu chuẩn.

Một bản tin hằng tuần có thể đi theo trình tự chọn nguồn đúng kỳ → kiểm thẩm quyền → lập bảng → soạn bản tin → duyệt. ChatGPT có thể lập bảng và soạn câu chữ. Người phụ trách xác định nguồn hợp lệ và quyết định bản nháp đã đủ căn cứ để dùng. Khi nguồn cập nhật thuộc kỳ khác, quy trình dừng trước khi soạn. Nếu chỉ thiếu trạng thái một mốc trong bộ nguồn hợp lệ, bản nháp vẫn có thể ghi mốc đó là chưa xác nhận.

## 2. Mô hình suy luận

Công việc định dạng lại nội dung thường chỉ cần một yêu cầu trực tiếp. Mô hình hoặc chế độ suy luận, khi có trong môi trường của bạn, đáng cân nhắc cho bài toán phải kết hợp nhiều điều kiện, tìm xung đột hoặc so sánh nhiều phương án. Chọn theo độ chính xác, thời gian phản hồi và công sức duyệt. Mô hình vẫn cần nguồn chính xác để kết luận.

Ví dụ, chuyển ba mốc đã xác nhận sang bảng là việc đơn giản. Xác định mốc nào chưa đủ căn cứ bàn giao đòi hỏi kết hợp trạng thái, phiên bản nguồn và điều kiện bàn giao. Cách giao việc “lập bảng bằng chứng rồi kết luận” làm đầu ra dễ duyệt. Khi so hai cách, dùng cùng dữ liệu và chấm xem hạn, trạng thái và kết luận có đúng không.

## 3. Chọn khả năng phù hợp

| Việc cần làm | Cách dùng phù hợp |
| --- | --- |
| Làm rõ yêu cầu, thử cách diễn đạt, sửa từng đoạn | Dùng Chat để trao đổi và điều chỉnh qua vài lượt. |
| Tóm tắt hoặc đối chiếu tài liệu đã có | Dán phần liên quan hoặc cung cấp tệp được phép dùng. Ghi rõ bản và kỳ. |
| Tìm dữ kiện hiện hành từ bên ngoài | Dùng tra cứu khi cần dữ kiện ngoài bộ nguồn, rồi mở nguồn để kiểm. |
| Đi từ nhiều đầu vào đến gói tài liệu để duyệt | Cân nhắc Work nếu môi trường hỗ trợ và nhiệm vụ có ranh giới rõ. |

Bản tin Mây chỉ cần nguồn nội bộ. Tra cứu web không thể xác nhận một trạng thái nội bộ còn thiếu. Nếu tệp xác nhận không mở được, yêu cầu nguồn thay thế được phép dùng hoặc chờ người phụ trách. [ChatGPT Learn — Chọn cách làm việc](https://learn.chatgpt.com/docs/use-chatgpt)

## 4. Thiết kế workflow

Tách phần cố định khỏi phần thay đổi. Cố định cấu trúc bản tin, quy tắc thẩm quyền, điểm kiểm và cách xử lý thiếu dữ liệu. Đưa kỳ, tệp nguồn và người duyệt thành đầu vào riêng. Cách này giúp tránh mang nhầm hạn và kết luận của tuần trước sang tuần sau.

Trong hai kỳ của dự án Mây, quy tắc “chỉ bàn giao khi cả ba mốc có xác nhận hoàn tất” luôn giữ nguyên. Kỳ 1 thiếu xác nhận M3 nên chưa đủ căn cứ. Kỳ 2 đủ ba xác nhận nên có thể trình người phụ trách duyệt bàn giao. Nếu mất dòng xác nhận M3 ở kỳ 2, hạn vẫn là 22/11 và kết luận thay đổi. Đây là một ví dụ điển hình về việc giữ ổn định quy tắc khi thay nguồn.

## 5. Dùng AI có trách nhiệm trong workflow

Đặt kiểm soát ở bước phát sinh rủi ro. Trước khi xử lý, chỉ dùng tài liệu đúng kỳ, đúng quyền và vừa đủ. Trước khi chuyển bản tin cho người khác, kiểm từng kết luận quan trọng và xác định ai có quyền duyệt. Nếu quy trình làm sai nhiều lần ở cùng một điểm, sửa quy tắc hoặc nguồn ở bước đó để những lần sau được hưởng cùng thay đổi.

Ví dụ, khi bản tin có một cập nhật xác nhận và một bình luận ngoài luồng mâu thuẫn, quy trình có thể tiếp tục với nguồn xác nhận và ghi lại mâu thuẫn. Nếu chỉ có bình luận ngoài luồng, điều kiện đầu vào chưa đạt và người điều phối cần lấy nguồn hợp lệ trước khi soạn.

Xem [ví dụ có chú giải](../../practice/foundations-pathway-answers.md#applied-ai-foundations) hoặc đọc tiếp [Agents and Workflows](../../02-ChatGPT-Work/01-Agents-and-Workflows/README.md).
