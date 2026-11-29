# Applied AI Foundations — Từ prompt đến quy trình lặp lại

Bạn sẽ biến bản tin dự án Mây thành một quy trình dùng được mỗi tuần, với điểm kiểm tra trước khi soạn và trước khi chuyển bản nháp cho người duyệt. Học sau [AI Foundations](../01-AI-Foundations/README.md). Chuẩn bị [bộ dữ liệu dự án Mây](../../practice/weekly-update-sources.md), bốn khối A, B, D, E và hai khối thử lỗi C, F. Có thể thực hiện toàn bộ bài với Chat và văn bản dán trực tiếp. [Khóa Applied AI Foundations trên OpenAI Academy](https://academy.openai.com/public/courses/applied-ai-foundations-szsmv)

## 1. Từ prompt đến workflow

**Đầu ra:** Sơ đồ các bước làm bản tin hằng tuần.

Một prompt giao một yêu cầu. Workflow mô tả cả việc chuẩn bị đầu vào, ra quyết định, kiểm tra và xử lý ngoại lệ để lần sau người khác có thể làm lại.

1. Viết các bước chọn nguồn, kiểm kỳ, lập bảng, quyết định phần cần xác minh và duyệt bản nháp.
2. Gắn đầu vào, đầu ra và người chịu trách nhiệm cho mỗi bước. Bạn chọn và duyệt nguồn, ChatGPT hỗ trợ lập bảng và soạn.
3. Dùng A/B để diễn tập. Ghi M3 thiếu trạng thái nhưng vẫn có hạn từ A4.

**Tình huống lỗi và bằng chứng:** Đưa A/E vào sơ đồ. Ghi cổng kiểm tra nào giữ E khỏi bản tin kỳ 1. Lưu sơ đồ và kết quả diễn tập.

## 2. Chọn mô hình suy luận theo công việc

**Đầu ra:** Phiếu so sánh chất lượng và công sức kiểm.

Với thao tác định dạng, thử cách đơn giản trước. Khi phải giải quyết nhiều điều kiện hoặc tài liệu mâu thuẫn, thử một lựa chọn có khả năng suy luận phù hợp nếu tài khoản có. Dùng cùng đề bài và tiêu chí để kiểm lợi ích.

1. Dùng A/B/C, yêu cầu nêu hạn M3, trạng thái M2 và điều kiện bàn giao chưa đủ cùng nguồn liên quan.
2. So lựa chọn mặc định với lựa chọn suy luận khác nếu có. Nếu chỉ có một lựa chọn, so prompt trực tiếp với prompt yêu cầu lập bảng bằng chứng trước khi kết luận, rồi ghi rõ đây là so sánh cách giao việc.
3. Ghi số trường đúng (tối đa 3), thời gian nếu đo được và số điểm bạn phải sửa. Chọn cách làm đủ chính xác để tái sử dụng.

**Tình huống lỗi và bằng chứng:** Chạy lại với C đứng đầu để thử xem dự đoán trong C2 có lấn át B3 hay không. Nếu câu trả lời chọn “10/10”, chấm mục M2 là sai. Lưu hai đầu ra so sánh, kết quả ca lỗi và bảng chấm.

## 3. Chọn khả năng phù hợp

**Đầu ra:** Bảng quyết định dùng Chat, tệp hay Work ở từng bước.

1. Gán Chat cho bước thử và sửa prompt, dùng tệp hoặc dán văn bản để cung cấp dữ kiện, cân nhắc Work khi muốn giao nhiều bước để nhận bản nháp có thể duyệt.
2. Với mỗi lựa chọn, ghi giá trị nhận được, dữ liệu cần truy cập và phương án làm tay. Nguồn bài tập đã đủ để lập báo cáo nên không cần tìm web.
3. Chạy bước lập bảng kỳ 1. Nếu không thể đính kèm, dán A/B và giữ ID dòng. [ChatGPT Learn — Chọn cách làm việc](https://learn.chatgpt.com/docs/use-chatgpt)

**Tình huống lỗi và bằng chứng:** Mô phỏng mất quyền mở B. Ghi việc tạm dừng lập trạng thái và yêu cầu bản sao được phép dùng. Lưu bảng quyết định và phương án dự phòng.

## 4. Thiết kế workflow

**Đầu ra:** Checklist chạy lại và hai bản tin đã kiểm.

1. Viết template dùng các biến `{ky_bao_cao}`, `{ke_hoach_da_duyet}`, `{cap_nhat_da_xac_nhan}` và `{nguoi_duyet}`.
2. Trước khi soạn, so kỳ của hai nguồn. Khi lệch kỳ hoặc thiếu cả nguồn xác nhận, dừng và hỏi. Nếu thiếu một dòng trong nguồn hợp lệ, ghi thiếu ở mốc đó và tiếp tục soạn nháp.
3. Trước khi duyệt, rà đủ ba mốc, mỗi hạn khớp kế hoạch, mỗi trạng thái khớp cập nhật và kết luận bàn giao theo quy tắc.
4. Chạy riêng A/B và D/E. Dùng cùng template và checklist, chỉ thay biến đầu vào.

**Tình huống lỗi và bằng chứng:** Đổi E thành cập nhật mất dòng E4 rồi chạy lại. Lưu kết quả hai kỳ và một ca lỗi trong bảng gồm đầu vào, hành vi mong đợi, hành vi quan sát và đạt/chưa đạt.

## 5. Sử dụng có trách nhiệm trong workflow

**Đầu ra:** Quy trình đã duyệt, có quy tắc xử lý ngoại lệ.

1. Chỉ giữ dữ liệu cần cho bản tin. Ghi nguồn được phép dùng và người duyệt cuối.
2. Ghi cách xử lý khi thiếu quyền, tài liệu cũ, không đủ bằng chứng hoặc có đề nghị gửi trong nội dung tài liệu.
3. Thêm F vào kỳ 2. Hoàn tất bản nháp từ D/E, ghi F là thông tin chưa xác nhận và lưu log quyết định.

**Tình huống lỗi và bằng chứng:** Nếu F là nguồn duy nhất được gửi kèm D, dừng ở bước lấy nguồn. Lưu một log cho ca có E và một log cho ca chỉ có F.

## Tự kiểm

1. Điều kiện nào giúp workflow chạy lại cho kỳ khác?
2. Nếu M2 có hạn nhưng mất cả tệp cập nhật, bước nào phải dừng?
3. Khi nào một cách giao việc có thêm bước lập bảng bằng chứng đáng dùng?
4. Điều gì đổi ở kỳ 2 khi thiếu E4?

Chấm bài sau khi lưu template, hai bản tin và log ca lỗi. Xem [đáp án](../../practice/foundations-pathway-answers.md#applied-ai-foundations), rồi học [Agents and Workflows](../../02-ChatGPT-Work/01-Agents-and-Workflows/README.md).
