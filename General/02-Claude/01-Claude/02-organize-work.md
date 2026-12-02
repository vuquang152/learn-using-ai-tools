# 02 — Tổ chức công việc với Projects, Artifacts và Skills

## Bài 5 — Projects

Project gom tài liệu và chỉ dẫn cho một luồng công việc qua nhiều chat. Chỉ dẫn chung giúp thống nhất cách trả lời trong Project, còn tài liệu cung cấp dữ kiện. Khi nhiều bản cùng tồn tại, cần quy tắc chỉ rõ bản nào có hiệu lực.

**Cách dùng hiệu quả.** Tách từng khách hàng, kỳ báo cáo hoặc chủ đề có nguồn riêng. Dùng tên có ngày và trạng thái, đưa nguồn cũ ra khỏi phạm vi mặc định khi có thể. Kiểm một chat mới để xác nhận quy ước thực sự được áp dụng.

**Ví dụ.** Trong Project bàn giao, giữ biên bản mới cho kết luận và chỉ dùng bản cũ khi người đọc hỏi phần thay đổi.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Tạo Project “Bàn giao nội bộ” và thêm ghi chú từ [bài trước](./01-meet-claude.md). Trong chỉ dẫn Project, yêu cầu mỗi kết luận ghi tên nguồn và các trường thiếu ghi “chưa xác nhận”. Mở chat mới và yêu cầu lập bảng bàn giao. Kiểm xem chỉ dẫn có được áp dụng trong chat mới.

Thêm một bản cũ có hạn thứ Tư. Đặt tên, ngày hoặc trạng thái sao cho nhận ra bản hiện hành, rồi kiểm Claude dùng đúng bản. Luyện thêm với [bài so sánh phiên bản](./01-document-comparison.md).

**Thiết lập.** Tải hai biên bản trong [bộ nguồn mẫu](./practice/handover-sources.md) vào Project. Trong chỉ dẫn chung, ghi “Dùng bản ghi hiện hành cho kết luận. Chỉ dùng bản cũ khi được hỏi sự khác biệt. Ghi mã M1–M4 cho mỗi kết luận.” Trong hai chat khác nhau, hỏi hạn của Mai rồi hỏi hạng mục nào chưa có chủ sở hữu. Kỳ vọng là thứ Năm ở M1 và “chưa xác nhận” ở M3. Nếu kết quả mâu thuẫn, mở danh sách nguồn, kiểm phiên bản và chạy lại trong chat mới.

</details>

## Bài 6 — Artifacts

Artifacts là sản phẩm làm việc có thể xem riêng, như checklist, tài liệu hoặc thiết kế phù hợp với tính năng đang có. Điều quan trọng là nội dung trong sản phẩm, vì xem bản tóm tắt chat không cho thấy toàn bộ định dạng hay lỗi dữ kiện của nó.

**Cách dùng hiệu quả.** Chỉ rõ loại sản phẩm, người đọc, nội dung cần giữ khi cập nhật và điều kiện chia sẻ. Mở chính artifact để kiểm định dạng, chữ tiếng Việt, số liệu và quyền xem. Duyệt lại phần có thể bị ảnh hưởng sau mỗi lần cập nhật.

**Ví dụ.** Checklist bàn giao cần tách đề xuất và nhiệm vụ đã chốt. Khi đổi một người phụ trách, xác minh các hàng khác vẫn giữ nguyên.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Chuyển bảng đã duyệt thành checklist dùng trong cuộc họp. Tùy tính năng có sẵn, thử tài liệu, slide ngắn hoặc checklist tương tác. Yêu cầu phần hiển thị “đề xuất” riêng. Thử gửi đầu ra cho người duyệt được phép hoặc giữ bản nháp và mô tả quyền chia sẻ cần thiết.

Thay một người phụ trách trong nguồn rồi cập nhật artifact. Mở đầu ra thực tế và đối chiếu từng dòng. Xem [bài Project đến artifact](./02-projects-and-artifacts.md) để luyện bản tương tác.

**Prompt mẫu.** “Tạo checklist bàn giao từ bảng đã duyệt. Giữ nguyên tên người, hạn và mã nguồn. Tách mục đề xuất ra khỏi mục thực thi. Tạo bản dễ xem trong cuộc họp.” Mở artifact, kiểm bố cục, chữ tiếng Việt và mục còn mở. Đổi người phụ trách trong một bản nguồn mới và yêu cầu chỉ cập nhật hàng tương ứng. So trước và sau. Nếu thử tính năng chia sẻ, kiểm người nhận và quyền xem trước. [Bài Artifacts của Academy](https://academy.claude.com/courses/claude-101/creating-with-artifacts)

</details>

## Bài 7 — Skills

Skill giữ phương pháp thực hiện có thể dùng lại, gồm điều kiện áp dụng, bước xử lý và tiêu chí kiểm. Project giữ thông tin về một công việc cụ thể. Một skill có thể dùng trong Project, còn dữ kiện của Project không nhất thiết phù hợp lưu trong skill.

**Cách dùng hiệu quả.** Chọn quy trình có ít nhất hai đầu vào tương tự và đầu ra ổn định. Viết khi nào dùng, khi nào bỏ qua và cách báo thiếu. So kết quả có và không có skill trên cùng ca, rồi thu hẹp mô tả nếu áp dụng nhầm.

**Ví dụ.** Skill kiểm biên bản có thể yêu cầu dẫn dòng nguồn cho mỗi nhận xét, nhưng phải bỏ qua một yêu cầu sửa giọng văn độc lập.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Viết quy trình “kiểm bản bàn giao” gồm ba bước: đọc nguồn, kiểm người và hạn, gắn cờ kết luận thiếu bằng chứng. Dùng [bài tạo và thử skill](../../06-Skills/02-create-and-test.md) để đóng gói quy trình nếu có quyền dùng Skills. Nếu chưa có, lưu dưới dạng mẫu chỉ dẫn và thử trong hai chat.

Thử hai ghi chú khác nhau và một yêu cầu ngoài phạm vi như “đổi giọng văn cho tiêu đề”. Lưu kết quả để xem quy trình có lặp lại đúng và có áp dụng khi cần hay không.

**Nội dung để đóng gói.** “Khi người dùng cần kiểm bản bàn giao, đối chiếu từng dòng với biên bản hiện hành. Xuất bảng kết luận, mã nguồn, trạng thái và đề xuất sửa. Để ‘chưa xác nhận’ nếu thiếu dữ liệu.” Thử với bản bàn giao chính và một bản ghi ngắn chỉ có một đề xuất. Kết quả cần cùng cấu trúc nhưng chỉ chứa dữ kiện của từng đầu vào. Project giữ ngữ cảnh của công việc, còn skill mang quy trình sang các lần làm tương tự. [Bài Skills của Academy](https://academy.claude.com/courses/claude-101/working-with-skills)

**Đạt khi** chat mới dùng đúng nguồn, artifact phản ánh phiên bản hiện hành và skill giữ được định dạng kiểm tra trên hai đầu vào khác nhau.

</details>
