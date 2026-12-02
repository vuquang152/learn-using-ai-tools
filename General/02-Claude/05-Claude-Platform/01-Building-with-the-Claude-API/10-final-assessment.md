# 10 · Bài tổng hợp

## Cơ chế

Đánh giá hệ thống theo từng lớp: request và schema, truy xuất, nội dung có căn cứ, tool và điều kiện dừng. Một bản demo chỉ có ca thuận lợi chưa cho thấy ứng dụng đáp ứng thế nào khi dữ liệu thiếu.

## Cách dùng hiệu quả

Dùng fixture để tái lập, ghi log đủ truy nguồn và so từng ca. Xem lỗi nghiêm trọng riêng, đặc biệt sai nguồn, action ngoài phạm vi hoặc không dừng khi quá hạn.

**Ví dụ.** Ticket đủ dữ liệu có bản nháp và nguồn. Ca ngoài FAQ báo thiếu căn cứ, ca timeout có trạng thái và dừng.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

Ghép các phần trước thành trợ lý hỗ trợ khách hàng thử nghiệm. Đầu vào là ticket giả, đầu ra là bản nháp trả lời có nhãn, nguồn FAQ và trạng thái duyệt.

1. Lưu file hướng dẫn chạy, dữ liệu mẫu và cấu hình model ở dạng có thể tái sử dụng. Dùng phản hồi giả để chạy bộ test khi không có key.
2. Chạy bốn tình huống gồm ticket đủ dữ kiện, ticket thiếu thông tin, truy xuất không có nguồn và tool hết thời gian. Lưu đầu ra kỳ vọng và đầu ra thực tế.
3. Nộp workflow, báo cáo eval, log đã bỏ thông tin nhạy cảm và một đoạn giải thích lựa chọn giữa workflow và agent. Nếu thử caching, kèm số đo usage.

**Đạt khi** ca đủ có bản nháp và dẫn nguồn, ca thiếu đưa ra câu hỏi bổ sung, ca ngoài FAQ báo thiếu căn cứ, ca timeout có trạng thái và dừng được. Làm bài đánh giá chính thức tại [Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api).

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
