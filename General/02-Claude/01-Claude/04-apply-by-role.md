# 04 — Áp dụng theo vai trò và chọn bề mặt làm việc

## Bài 11 — Tình huống theo vai trò

Cùng một công cụ có thể phục vụ nhiều vai trò, nhưng tiêu chí chất lượng khác nhau. Vận hành cần đúng việc và hạn. Marketing cần nhất quán thông tin khi đổi giọng. Hỗ trợ cần câu trả lời bám chính sách và không tự hứa điều chưa duyệt.

**Cách dùng hiệu quả.** Chọn ví dụ theo hậu quả khi sai. Giữ dữ kiện gốc trong mỗi lần chuyển định dạng và so trước khi gửi. Với chính sách hay cam kết, ghi mục nguồn thay cho suy đoán.

**Ví dụ.** Thông báo marketing có thể ngắn hơn nhưng vẫn phải giữ 14:00 và trạng thái địa điểm chưa xác nhận.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

| Vai trò | Việc thử | Phép kiểm |
| --- | --- | --- |
| Vận hành | Tạo bảng bàn giao từ biên bản | Việc, hạn và người phụ trách khớp nguồn |
| Marketing | Viết hai phiên bản thông báo từ cùng một brief | Hai bản giữ nguyên thông tin đã duyệt |
| Hỗ trợ | Viết bản nháp trả lời dựa trên FAQ | Mỗi cam kết có mục FAQ làm căn cứ |

Chọn một tình huống và dùng đầu vào giả lập. Tạo bản đầu tiên rồi đưa vào một mâu thuẫn hoặc dữ kiện thiếu. Kiểm và lưu bản đã sửa kèm nguồn.

Chọn dữ liệu và viết một brief có thể chạy ngay từ [bộ nguồn mẫu](./practice/handover-sources.md).

- **Vận hành.** “Dùng biên bản hiện hành và quy định để lập bảng bàn giao. Ghi mã nguồn cho từng dòng.” Kiểm hạn thứ Năm và điều kiện kiểm số liệu trước khi chia sẻ.
- **Marketing.** “Dùng brief để viết thông báo 60 từ và một dòng nhắc lịch. Giữ nguyên thời gian và ghi địa điểm chưa xác nhận.” Cả hai bản phải giữ thứ Sáu 14:00 và điều kiện duyệt bản ghi.
- **Hỗ trợ.** “Soạn bản nháp trả lời người dùng không thấy tệp. Chỉ dùng hai mục trong FAQ.” Đầu ra chứa cách kiểm tài khoản và quyền. Thử hỏi thời gian phản hồi để kiểm Claude có tự thêm cam kết hay không.

</details>

## Bài 12 — Các cách dùng Claude khác

Bề mặt phù hợp phụ thuộc nơi người dùng đang làm và cách kiểm sản phẩm. Claude Tag bám thread Slack, Claude Code bám repo, Claude trong Chrome bám trang, các tích hợp Office bám tệp, còn họa phẩm cần xem thiết kế trực tiếp.

**Cách dùng hiệu quả.** Chọn công cụ sao cho nguồn có thể được đọc đúng và đầu ra dễ duyệt. Kiểm danh tính, quyền và nơi thao tác trước khi chuyển dữ liệu giữa các bề mặt. Đo bằng cùng tiêu chí khi đổi công cụ.

**Ví dụ.** Một quyết định Slack cần link tin nhắn. Một slide phải mở để kiểm. Một đoạn code cần diff và test.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

| Khi công việc nằm ở… | Nhánh để khám phá |
| --- | --- |
| Repository cần sửa code và chạy test | [Claude Code](../03-Claude-Code/README.md) |
| Thread Slack của nhóm | [Claude Tag](../04-Claude-Tag/README.md) |
| Thiết kế hoặc mẫu cần xem và góp ý | Claude Design |
| Tệp và quy trình trong ứng dụng văn phòng | Claude cho Microsoft 365 |
| Một trang hoặc quy trình trong trình duyệt | Claude trong Chrome |

Chọn một bề mặt phù hợp với bài 11 và xác định đầu vào, đầu ra, phép kiểm. Nếu có quyền truy cập, thử tạo bản nháp từ dữ liệu mẫu. Nếu thiếu quyền, mô tả cách thực hiện và vị trí bạn sẽ kiểm chứng đầu ra.

Thử chọn bằng vị trí công việc. Một quyết định trong thread Slack cần link tin nhắn. Một deck trong Microsoft 365 cần mở tệp và kiểm nội dung ở slide. Một thiết kế cần đối chiếu brief và xem bản hiển thị. Một tác vụ trên trang web cần xác nhận trang và kiểm trạng thái trước khi gửi. Một patch cần diff và test. Lưu hai lựa chọn và giải thích vì sao công cụ phù hợp với nguồn hoặc phép kiểm của từng việc.

**Đạt khi** bản nộp có bằng chứng cho dữ kiện quan trọng và cho thấy bạn chọn công cụ dựa trên vị trí của nguồn hoặc đầu ra. [Claude Academy Tutorials](https://academy.claude.com/tutorials)

</details>
