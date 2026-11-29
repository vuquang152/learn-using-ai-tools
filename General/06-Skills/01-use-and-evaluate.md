# Tutorial — Dùng và đánh giá skill

## Mục tiêu

Biết skill nào được kích hoạt, nó thêm quy trình gì và liệu kết quả có tốt hơn baseline hay không.

## Thực hiện

1. Chọn một task lặp lại và chạy không dùng skill. Lưu prompt, thời gian, lỗi và output.
2. Đọc tên/description của skill trước khi gọi. Xác nhận scope, tool dependency và hành động có side effect.
3. Gọi skill tường minh bằng cú pháp của surface đang dùng; sau đó thử một prompt để kiểm implicit trigger nếu skill cho phép.
4. Chạy cùng input và chấm bằng cùng rubric: đúng, đủ, nhất quán, thời gian review và lỗi.
5. Kiểm tra negative trigger: một task gần giống nhưng nằm ngoài scope không được tự kích hoạt skill.

## Đạt khi

Bạn có bảng baseline/with-skill, một ca trigger đúng và một ca không nên trigger. Nếu skill không tạo cải thiện đo được, không giữ nó chỉ vì tiện.

