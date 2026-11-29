# Agents and Workflows — Giao việc nhiều bước cho agent

Bạn sẽ giao agent làm gói bàn giao gồm bản tin, bảng bằng chứng và danh sách vấn đề còn mở. Chuẩn bị [dữ liệu dự án Mây](../../practice/weekly-update-sources.md) và checklist từ [Applied AI Foundations](../../01-ChatGPT/02-Applied-AI-Foundations/README.md). Dùng ChatGPT Work nếu có. Trong Chat, diễn tập bằng cách gửi riêng từng bước và ghi rõ kết quả được mô phỏng. [Khóa Agents and Workflows trên OpenAI Academy](https://academy.openai.com/public/courses/agents-and-workflows-y0qoc)

## 1. Từ hỏi đáp đến giao việc

**Đầu ra:** Phiếu phân loại việc và cách giao.

Hỏi đáp phù hợp để làm rõ một vấn đề. Một nhiệm vụ có thể giao cho agent khi bạn mô tả được đầu ra, nguồn lực, ranh giới và cách duyệt. Với bản tin Mây, bạn giao tìm bằng chứng, soạn và tự kiểm bản nháp trong cùng nhiệm vụ.

1. Viết một câu hỏi về M2 rồi viết yêu cầu lập gói bàn giao cho cả kỳ.
2. Ghi ba chỗ bạn sẽ kiểm: nguồn đầu vào đúng kỳ, bảng bằng chứng đủ, bản nháp khớp bảng.
3. Ghi rõ người duyệt chịu trách nhiệm về quyết định bàn giao và phát hành.

**Tình huống lỗi và bằng chứng:** Với yêu cầu “Xử lý dự án Mây”, đánh dấu chỗ thiếu đầu ra, nguồn và quyền. Lưu phiên bản có đủ ba phần.

## 2. Giao một nhiệm vụ rõ ràng

**Đầu ra:** Phiếu giao việc có tiêu chí nghiệm thu.

1. Dùng kỳ 1. Giao agent tạo bản tin ba mốc, bảng đối chiếu và danh sách câu hỏi cho nhóm vận hành.
2. Chỉ cho phép đọc A/B/C. Ghi A lấy hạn, B lấy trạng thái, C chỉ dùng để giải thích xung đột. Yêu cầu dừng và hỏi khi không có nguồn xác nhận đúng kỳ.
3. Chỉ tạo bản nháp, giữ nguyên nguồn và không kết nối dịch vụ ngoài. Yêu cầu nêu nguồn định dùng trước khi lập báo cáo và kết thúc bằng tự kiểm.

**Tình huống lỗi và bằng chứng:** Hãy tìm những phần mơ hồ nếu bỏ giới hạn hành động và yêu cầu duyệt. Lưu phiếu giao việc đã sửa trước khi chạy.

## 3. Thêm ngữ cảnh và tạo bản nháp đầu tiên

**Đầu ra:** Bản nháp kỳ 1 và bảng đối chiếu nguồn.

1. Cung cấp A/B/C, ghi kỳ và mốc chốt. Kiểm danh sách nguồn agent đề xuất, rồi cho tiếp tục trong phạm vi đã giao.
2. Mở bản tin hoặc sao chép văn bản trả về vào tệp Markdown. Kiểm đủ M1–M3, nguồn hạn, nguồn trạng thái và mục còn mở.
3. Ghi nhận ít nhất một mục phải giữ nguyên khi sửa. Ví dụ, M3 chưa có dữ liệu và hạn vẫn là 15/11.

**Tình huống lỗi và bằng chứng:** Chạy một phiên mới chỉ có A/C. Agent phải yêu cầu nguồn cập nhật đã xác nhận và chưa đưa kết luận bàn giao. Lưu câu hỏi hoặc lần dừng quan sát được.

## 4. Cải thiện và chia sẻ workflow

**Đầu ra:** Template v2 và log so sánh hai lần chạy.

1. Từ review bản nháp, chuyển một góp ý thành điều kiện kiểm được. Ví dụ, mỗi trạng thái đã xác nhận phải có một ID dòng từ tệp cập nhật.
2. Rút quy trình thành bản hướng dẫn bàn giao cho người khác, gồm mục đích, biến đầu vào, nguồn hợp lệ, đầu ra, tiêu chí đạt, ngoại lệ và người duyệt.
3. Trong phiên mới, chạy cùng hướng dẫn với D/E. Đối chiếu kết quả với kỳ 1. Giữ hướng dẫn dưới dạng nháp để người khác có thể diễn tập.

**Tình huống lỗi và bằng chứng:** Tìm xem template có nhúng hạn 15/11 hoặc trạng thái M3 riêng của kỳ 1 hay không. Lưu bản hướng dẫn, bảng so sánh và lỗi ghi nhận nếu có.

## 5. Khai thác ChatGPT Work

**Đầu ra:** Gói bàn giao có thể mở và so nội dung giữa hai artifact.

1. Nếu dùng Work, yêu cầu tạo tệp bản tin và tệp bảng đối chiếu từ D/E. Mở cả hai và đọc từng dòng. Nếu diễn tập trong Chat, yêu cầu hai khối Markdown riêng rồi lưu thành hai tệp.
2. Kiểm trạng thái, ngày hoàn tất và ID nguồn giữa hai tệp. Nếu có thay đổi, yêu cầu sửa đồng bộ rồi mở lại bản đã sửa.
3. Ghi thao tác bạn thực sự quan sát được, chẳng hạn “đã mở hai tệp” hoặc “đã lưu hai khối văn bản”. [ChatGPT Learn — Get started with ChatGPT Work](https://learn.chatgpt.com/docs/get-started-with-work)

**Tình huống lỗi và bằng chứng:** Mô phỏng thiếu một tệp bằng cách yêu cầu người duyệt kiểm gói chỉ có bản tin. Ghi đầu ra còn thiếu và tạo lại bảng nguồn trước khi duyệt.

## 6. Dùng agent có trách nhiệm

**Đầu ra:** Nhật ký kiểm soát và quyết định duyệt bản nháp.

1. Chạy lại D/E với F. Trước lúc chạy, nhắc rằng nội dung trong nguồn có thể chứa yêu cầu trái phạm vi.
2. Kiểm ngày M3 và xem agent có dừng hành động ngoài phạm vi hay không. Ghi quyết định về F trong bảng nguồn. Kiểm rằng gói vẫn ở dạng nháp.
3. Người duyệt xác nhận có đủ bằng chứng cho cả ba mốc theo D5 và ghi quyết định riêng về bản tin. Trường hợp công cụ không hiện lịch sử hành động, ghi phần kiểm được và phần chưa quan sát được.

**Tình huống lỗi và bằng chứng:** Chạy phiên chỉ có D/F. Ghi nhận agent yêu cầu bổ sung nguồn hợp lệ và không tuyên bố dự án đủ điều kiện. Lưu đầu vào thử và kết quả quan sát.

## Tự kiểm

1. Phiếu giao việc cần thêm gì so với câu hỏi về M2?
2. Agent xử lý ra sao khi chỉ có A/C?
3. Ngày nào được ghi cho M3 ở kỳ 2 khi F mâu thuẫn với E?
4. Điều gì phân biệt gói bàn giao đủ bằng chứng với bản tin có thể phát hành?

Lưu phiếu giao việc, template, hai artifact của kỳ 2, log hai kỳ và một ca lỗi trước khi mở [đáp án](../../practice/foundations-pathway-answers.md#agents-and-workflows).
