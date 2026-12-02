# 05 — Tổng kết và tự kiểm tra

## Bài 13 — Chọn bài tiếp theo

Dùng Claude thành thạo nghĩa là chọn một việc giao được, cung cấp nguồn đủ, xem lại đầu ra và lưu cách cải thiện cho lần sau. Lộ trình phù hợp tùy việc nào bạn cần làm đều đặn và có thể kiểm.

**Cách dùng hiệu quả.** Nếu vướng ở câu trả lời, cải thiện prompt. Nếu vướng ở một dự án dài, dùng Project. Nếu lặp nhiều bước trên tệp, xem Cowork. Ghi tiêu chí dừng trước khi mở rộng phạm vi.

**Ví dụ.** Bản bàn giao tuần thành công khi truy được từng quyết định và báo đúng lúc thiếu nguồn, kể cả khi văn phong thay đổi.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Chọn một việc lặp hằng tuần. Ghi phần giao Claude, phần bạn duyệt, dữ liệu hoặc công cụ cần dùng, nơi lưu đầu ra và tiêu chí đạt. Chạy một lượt bình thường và một lượt thiếu dữ liệu. Lưu prompt, bản đầu ra và bằng chứng đối chiếu. Dùng trải nghiệm đó để chọn nhánh tiếp theo từ [mục lục Claude](../README.md).

Nếu muốn dùng đề có sẵn, hãy làm bản bàn giao tuần từ [bộ nguồn mẫu](./practice/handover-sources.md). Đầu ra gồm bảng việc, một bản tóm tắt hai câu và bảng kiểm bằng chứng. Chạy lần hai với bản hiện hành bị bỏ mất M1. Đầu ra lần hai cần đánh dấu hạn chưa xác nhận hoặc chỉ rõ lịch cũ là dự kiến, tùy nguồn bạn chọn. Đối chiếu bằng [đáp án](./practice/answer-key.md).

Tự chấm mỗi tiêu chí 0 hoặc 1 điểm: đúng dữ kiện, đủ mục, có nguồn, xử lý ca lỗi, và có quyết định về cách làm lần sau. Nếu dưới 4/5 hoặc sai một dữ kiện đã chốt, quay lại bài liên quan và chạy lại ca bị sai.

</details>

## Câu hỏi tự kiểm tra

1. Claude biến một đề xuất thành quyết định. Bạn sửa prompt như thế nào và kiểm lại bằng nguồn nào?
2. Bạn muốn giữ chung bối cảnh cho nhiều chat và dùng lại một quy trình duyệt. Mỗi nhu cầu dùng tính năng nào?
3. Bạn cần đọc hai tệp và tạo bản bàn giao, sau đó sửa một lỗi trong repo. Bạn chọn cách làm nào cho từng việc?
4. Bạn cần tìm quy định nội bộ đang có hiệu lực và đối chiếu số liệu từ nhiều nguồn công khai. Công cụ nào phù hợp cho mỗi câu hỏi?
5. Một câu trả lời có link nhưng tài liệu không xác nhận kết luận. Bạn ghi gì trong bảng kiểm?

<details>
<summary>Gợi ý đáp án</summary>

1. Chỉ rõ câu nguồn, yêu cầu tách đề xuất và quyết định, rồi mở lại biên bản để đối chiếu.
2. Projects giữ bối cảnh. Skills đóng gói quy trình.
3. Giao việc nhiều bước để tạo bản bàn giao. Dùng Claude Code trong repo để sửa lỗi và chạy test.
4. Enterprise Search cho tài liệu nội bộ nếu workspace có quyền. Research cho câu hỏi cần tổng hợp nguồn công khai.
5. Ghi “chưa xác nhận”, chỉ ra bằng chứng còn thiếu và sửa hoặc bỏ kết luận khỏi bản nộp.

</details>

Quiz ở đây dùng để ôn tập. Làm bài đánh giá chính thức và xem điều kiện nhận badge tại [Claude Academy — Claude 101](https://academy.claude.com/courses/claude-101).
