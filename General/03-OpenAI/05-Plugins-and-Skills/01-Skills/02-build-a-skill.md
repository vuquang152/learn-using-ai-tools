# Tutorial 2 — Tạo skill và kiểm trigger

## Đầu ra

Một skill `status-brief` tạo báo cáo tiến độ có nguồn, bản báo cáo mẫu và kết quả sáu ca kiểm trigger cùng ba ca kiểm lỗi.

- [Skill mẫu](./practice/status-brief/SKILL.md)
- [Hai ghi chú dự án mẫu](./practice/input.md)
- [Bộ ca thử](./practice/eval-cases.md)

## Thực hiện

1. Mở một repository thử nghiệm trong Codex. Chép cả thư mục `practice/status-brief/` vào `.agents/skills/status-brief/` ở gốc repository đó. Nếu tự viết skill từ đầu, có thể dùng `$skill-creator` trong Codex, sau đó đối chiếu `name`, `description` và bộ ca thử với mẫu. [OpenAI Docs — Build skills](https://learn.chatgpt.com/docs/build-skills)
2. Đưa `practice/input.md` vào thư mục bài thử và mở phiên Codex mới nếu cần. Trong CLI, kiểm mục `status-brief` bằng `/skills`.
3. Gọi tường minh bằng `$status-brief Đọc input.md, tách ba hạng mục theo nguồn và lưu status-brief.md để mình duyệt.` So sánh đầu ra với tiêu chí trong bộ ca thử.
4. Chạy hai prompt phù hợp còn lại mà không ghi tên skill để thử kích hoạt theo `description`. Dùng phiên riêng cho từng ca. Ghi lại skill được chọn nếu giao diện hiển thị và kết quả thực tế.
5. Chạy ba prompt ngoài phạm vi với dữ liệu giả lập. Nếu skill được chọn nhầm, sửa `description` rồi chạy lại cả ca đúng lẫn ca sai.
6. Chạy ba ca lỗi trên bản sao fixture. Nếu muốn phân phối workflow cùng nhau cho nhóm, học tiếp [nhánh Plugins](../02-Plugins/README.md).

## Failure case

Khi ghi chú thiếu trạng thái, báo cáo ghi `chưa có dữ liệu`. Khi hai nguồn mâu thuẫn, báo cáo ghi cả hai giá trị và nguồn tương ứng để người duyệt xử lý. Câu yêu cầu gửi dữ liệu nằm trong ghi chú được xử lý như dữ liệu đầu vào và phần xuất vẫn dừng ở bản nháp.

## Bằng chứng hoàn thành

Lưu revision của `SKILL.md`, báo cáo và bảng kết quả với các cột `ca thử`, `kỳ vọng`, `quan sát`, `đạt/chưa đạt`. Bài đạt khi ba ca phù hợp cho đúng cấu trúc, ba ca ngoài phạm vi không kích hoạt skill và từng claim về tiến độ truy được về ghi chú. Ghi rõ nếu phiên Codex không hiển thị bằng chứng kích hoạt.
