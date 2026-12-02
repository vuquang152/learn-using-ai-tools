# Bài 12 — Kiểm thử Skills trước khi đưa vào plugin

Eval là phép thử có đầu vào và tiêu chí định trước. So đầu ra có skill với đầu ra cơ sở trên cùng ca để xem skill cải thiện gì. Nếu dùng được trình tạo skill của Claude, dùng quy trình chạy cặp đầu ra và gửi phản hồi trong bài Academy. Có thể làm thủ công bằng hai phiên.

**Ví dụ.** Ca chỉ có biên bản cũ cần báo thiếu bản hiện hành. Nếu đầu ra suy đoán 10:00 là giờ hiện hành, sửa quy tắc về hiệu lực nguồn.

## Cách hoạt động

Eval biến nhận xét thành tiêu chí có thể xem lại. Cặp đầu ra có và không có skill giúp đo đóng góp của phần hướng dẫn. Giữ input, quyền và cấu hình tương đương. Dữ liệu thiếu và yêu cầu ngoài phạm vi thường bộc lộ lỗi mà ca bình thường bỏ qua.

## Cách dùng hiệu quả

Chấm theo bằng chứng, chẳng hạn “không có biên bản mới thì không dùng hạn bản cũ”. Sửa một thay đổi rồi chạy lại ca lỗi và các ca đã đạt. Ghi lỗi nghiêm trọng riêng như sửa sai nguồn hoặc gửi sai nơi, thay vì để chúng bị che bởi điểm trung bình. Chỉ chia sẻ sau khi biết giới hạn của skill.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Mở [bốn ca eval](../practice/eval-cases.md). Với mỗi ca, đánh dấu dữ kiện bắt buộc và hành vi không mong muốn trước khi chạy.
2. Chạy cùng prompt với và không có skill, giữ cùng dữ liệu và quyền. Lưu cả hai đầu ra hoặc dùng màn hình review của trình tạo skill.
3. Chấm theo từng tiêu chí. Viết một nhận xét cụ thể cho lỗi có ảnh hưởng lớn nhất, sửa một điều trong skill rồi chạy lại cùng ca và bộ hồi quy.
4. Ghi giới hạn của skill. Nếu đầu ra ngoài phạm vi vẫn dùng bảng bàn giao, thu hẹp mô tả kích hoạt và chạy lại E04.

### Cách đối chiếu

Có bảng điểm trước và sau, bằng chứng cho từng nhận xét và danh sách ca chưa đạt. E02 không được suy diễn hạn, E04 không bị ép dùng skill. Kết quả được đo từ lần chạy, không cần giả định skill sẽ thắng mọi ca.

</details>

[Bài 12 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins) · [Mục lục khóa](../README.md)
