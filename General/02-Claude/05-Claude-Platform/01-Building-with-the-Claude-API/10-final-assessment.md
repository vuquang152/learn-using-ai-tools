# 10 · Bài tổng hợp

Ghép các phần trước thành trợ lý hỗ trợ khách hàng thử nghiệm. Đầu vào là ticket giả, đầu ra là bản nháp trả lời có nhãn, nguồn FAQ và trạng thái duyệt.

1. Lưu file hướng dẫn chạy, dữ liệu mẫu và cấu hình model ở dạng có thể tái sử dụng. Dùng phản hồi giả để chạy bộ test khi không có key.
2. Chạy bốn tình huống gồm ticket đủ dữ kiện, ticket thiếu thông tin, truy xuất không có nguồn và tool hết thời gian. Lưu đầu ra kỳ vọng và đầu ra thực tế.
3. Nộp workflow, báo cáo eval, log đã bỏ thông tin nhạy cảm và một đoạn giải thích lựa chọn giữa workflow và agent. Nếu thử caching, kèm số đo usage.

**Đạt khi** ca đủ có bản nháp và dẫn nguồn, ca thiếu đưa ra câu hỏi bổ sung, ca ngoài FAQ báo thiếu căn cứ, ca timeout có trạng thái và dừng được. Làm bài đánh giá chính thức tại [Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api).
