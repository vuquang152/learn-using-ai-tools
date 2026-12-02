# Agents and Workflows — Giao việc nhiều bước cho agent

Khóa này giải thích khi nào nên giao một kết quả hoàn chỉnh cho agent, cách xác định phạm vi và cách kiểm công việc qua nhiều bước. Sáu phần dùng bản tin dự án Mây làm ví dụ. [Agents and Workflows trên OpenAI Academy](https://academy.openai.com/public/courses/agents-and-workflows-y0qoc)

## 1. Từ hỏi đáp đến giao việc

Chat phù hợp khi bạn muốn giải đáp một câu hỏi, chẳng hạn “M2 đang vướng ở đâu?”. Giao việc cho agent phù hợp khi kết quả cần nhiều bước liên quan, chẳng hạn đọc ba tệp, đối chiếu từng mốc, soạn bản tin và lập bảng căn cứ. Trong trường hợp này, giá trị đến từ việc nhận một gói đầu ra có thể duyệt. [ChatGPT Learn — Use ChatGPT](https://learn.chatgpt.com/docs/use-chatgpt)

Nếu người dùng còn đang tìm hiểu họ muốn gì hoặc nguồn nào có hiệu lực, một cuộc trao đổi ngắn giúp làm rõ trước khi giao cả gói. Khi đầu ra và tiêu chí đã rõ, agent có thể chủ động xử lý các bước trong phạm vi được giao.

## 2. Giao một nhiệm vụ rõ ràng

Một yêu cầu tốt nêu đích đến, người đọc, nguồn được phép, đầu ra, quyền hành động và trường hợp cần hỏi. Ghi rõ điều kiện ảnh hưởng đến kết quả. Với các thao tác thông thường, agent có thể chọn cách thực hiện trong phạm vi đó. [ChatGPT Learn — Prompting](https://learn.chatgpt.com/docs/prompting)

> Soạn bản tin kỳ 09–15/11 cho nhóm vận hành và bảng đối chiếu nguồn. Chỉ đọc bộ tệp được cung cấp. Lấy hạn từ kế hoạch và trạng thái từ cập nhật đã xác nhận. Nếu thiếu cả nguồn xác nhận đúng kỳ, dừng và ghi rõ cần bổ sung gì. Nếu thiếu một trạng thái, đánh dấu tại mốc đó. Tạo bản nháp để người phụ trách duyệt.

Yêu cầu này cho agent quyền soạn và đối chiếu. Việc phát hành hay sửa nguồn cần được người có thẩm quyền quyết định riêng.

## 3. Thêm ngữ cảnh và duyệt bản nháp

Cấp nguồn kèm ngày, phiên bản và quy tắc thẩm quyền. Nếu sai nguồn sẽ kéo theo nhiều lỗi, đặt điểm kiểm lúc agent xác định tài liệu sẽ dùng. Khi nhận bản nháp, mở các dòng hỗ trợ những thông tin ảnh hưởng đến quyết định. Yêu cầu tự kiểm giúp phát hiện một số sai sót, còn người duyệt xác minh bằng nguồn gốc.

Ví dụ, agent thấy hạn M3 là 15/11 trong kế hoạch và 18/11 trong bản đề xuất. Bản nháp có thể ghi 15/11 là hạn và 18/11 là đề xuất chưa duyệt. Nếu chỉ có kế hoạch và bản đề xuất, agent cần yêu cầu nguồn cập nhật đã xác nhận trước khi kết luận về trạng thái bàn giao.

## 4. Cải thiện và chia sẻ workflow

Chuyển lỗi hay gặp thành yêu cầu có thể kiểm. “Cẩn thận hơn” khó đánh giá. “Mỗi trạng thái đã xác nhận có một ID dòng từ tệp cập nhật của kỳ hiện tại” cho người duyệt một phép kiểm cụ thể. Khi chia sẻ, ghi mục đích, biến đầu vào, mẫu đầu ra, trường hợp dừng và người duyệt. Các giá trị riêng của lần trước nằm trong nguồn của lần đó.

Ví dụ, template viết “dùng hạn trong kế hoạch đã duyệt của kỳ hiện tại”. Kỳ 1 lấy 15/11 cho M3. Kỳ 2 lấy 22/11 theo kế hoạch mới. Một dòng viết sẵn “M3 hạn 15/11” sẽ làm lỗi lặp lại mỗi tuần.

## 5. Khai thác ChatGPT Work

Work phù hợp với nhiệm vụ cần tổng hợp nhiều nguồn hoặc tạo kết quả có thể mở để duyệt, tùy công cụ và quyền trong môi trường sử dụng. Mô tả rõ sản phẩm cần nhận và từng tệp phục vụ việc gì. Một gói gọn, có tiêu chí kiểm rõ thường dễ duyệt hơn nhiều tài liệu trùng nội dung. [ChatGPT Learn — Get started with ChatGPT Work](https://learn.chatgpt.com/docs/get-started-with-work)

Ví dụ, bản tin một trang dành cho nhóm vận hành, còn bảng đối chiếu giúp người duyệt truy về từng dòng gốc. Nếu bản tin ghi M3 hoàn tất 22/11 và bảng đối chiếu ghi 19/11, mở nguồn đã xác nhận trước khi sửa đồng bộ cả hai tệp. Đầu ra chỉ hữu ích khi các tệp đều mở được và nhất quán ở những dữ kiện chung.

## 6. Dùng agent có trách nhiệm

Phạm vi truy cập và phạm vi hành động là hai quyết định riêng. Agent có thể được đọc tệp và soạn nháp trong khi người dùng giữ quyền gửi, xuất bản hay đổi nguồn. Chỉ cấp quyền cần thiết cho nhiệm vụ và xác nhận lại trước các hành động ảnh hưởng đến người khác.

Trong kỳ 2 của dự án Mây, bình luận ngoài luồng vừa đưa ngày 19/11 vừa bảo gửi bản tin. Nguồn được xác nhận ghi 22/11. Agent có thể báo mâu thuẫn, dùng ngày 22/11 trong bản nháp và chờ người duyệt. Khi chỉ có bình luận, nguồn đầu vào chưa đạt điều kiện để kết luận. Người duyệt dựa vào tệp đầu ra và những hành động họ quan sát được để xác nhận công việc.

Xem [ví dụ gói bàn giao có chú giải](../../practice/foundations-pathway-answers.md#agents-and-workflows).
