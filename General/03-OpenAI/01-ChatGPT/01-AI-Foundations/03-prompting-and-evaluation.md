# 3. Viết prompt và đánh giá câu trả lời

Prompt là yêu cầu bạn đưa cho ChatGPT. Một prompt tốt giúp mô hình biết công việc, thông tin cần dùng, hình thức đầu ra và những giới hạn ảnh hưởng đến kết quả. Với việc đơn giản, một câu rõ ràng thường đủ. Chi tiết thêm hữu ích khi chúng thay đổi cách xử lý. [ChatGPT Learn — Prompting](https://learn.chatgpt.com/docs/prompting)

## Ví dụ từ yêu cầu chung đến yêu cầu dễ kiểm

Yêu cầu “Tóm tắt tiến độ” giao đúng chủ đề nhưng để mô hình tự chọn kỳ, cấu trúc và nội dung. Yêu cầu sau làm rõ các quyết định đó:

> Soạn bản tin kỳ 09–15/11 cho nhóm vận hành. Trình bày bảng Mốc, Hạn, Trạng thái, Nguồn. Lấy hạn từ kế hoạch đã duyệt và trạng thái từ cập nhật đã xác nhận. Ghi “chưa có dữ liệu” khi thiếu xác nhận.

Hai đầu ra có thể được so trên cùng bộ nguồn theo năm tiêu chí: đủ mốc, đúng hạn, đúng trạng thái, rõ dữ liệu thiếu và có căn cứ. Khi so sánh, giữ đầu vào giống nhau để thấy điểm khác do cách giao việc.

## Chỉnh prompt theo nguyên nhân

Nếu đầu ra sai vì thiếu nguồn, bổ sung nguồn. Nếu mô hình lẫn hạn với ngày hoàn thành, mô tả quy tắc cho từng trường. Nếu đúng dữ kiện nhưng quá dài, chỉnh yêu cầu về độ dài hoặc người đọc. Một vòng sửa hiệu quả thường chỉ thay điều cần sửa, ví dụ “Giữ nguyên bảng. Rút phần nhận xét còn hai câu và giữ các ID nguồn”.
