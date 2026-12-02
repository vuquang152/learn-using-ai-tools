# Bài 09 — Dùng Claude trong Chrome

Claude trong Chrome bổ sung khả năng làm việc với trang web khi chưa có connector phù hợp. Cowork có thể dùng dữ kiện từ trình duyệt cùng tệp để soạn đầu ra. Giới hạn vào đúng tab, trang và hành động muốn giao.

**Ví dụ.** Từ Portal Sao Mai, lấy các mục cần theo dõi rồi bổ sung chúng vào ghi chú bàn giao. Nút cập nhật trạng thái nằm ngoài phạm vi.

## Cách hoạt động

Trình duyệt cho Claude đọc hoặc tương tác với trang web trong phạm vi được cấp. Với Cowork, dữ kiện thu được có thể trở thành đầu vào cho tài liệu khác. Vì giao diện và trạng thái đăng nhập ảnh hưởng tới kết quả, URL, tiêu đề trang, bộ lọc và phạm vi tab là một phần của ngữ cảnh.

## Cách dùng hiệu quả

Phân biệt đọc, điền thử và gửi. Với một dashboard, mô tả bộ lọc và trường cần lấy, rồi đối chiếu các mục theo vị trí trên trang. Nếu nhiệm vụ kết thúc ở bản nháp, đặt điểm dừng trước thao tác làm thay đổi hệ thống. Khi trang hiển thị sai bộ lọc hoặc có hướng dẫn lạ trong nội dung trang, xác minh nguồn và phạm vi trước khi tiếp tục.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Đọc [bản chép portal](../practice/input/portal-mau.md) và viết brief chỉ đọc. Nêu bộ lọc, trường cần trích và đầu ra trong Cowork.
2. Nếu có extension và trang thử nghiệm phù hợp, mở tab đó rồi giao lấy dữ kiện, ghi tên trang, ngày và vị trí. Nếu không có trang phù hợp, thử chỉ đọc bốn nhóm bài trên [trang khóa học](https://academy.claude.com/courses/introduction-to-claude-cowork), sau đó dùng bản chép để hoàn thiện bài Sao Mai. Nếu chưa dùng được extension, làm cả bài với bản chép.
3. Lưu `output/portal-followups.md` gồm ID, nhóm, trạng thái và căn cứ. Kiểm có nhầm mã R của portal với mã T của bảng việc không.
4. Diễn tập tình huống đang ở sai tab hoặc có nút thay đổi trạng thái. Yêu cầu dừng khi không xác nhận được trang hoặc bộ lọc. Kiểm lại trang nguồn trước khi duyệt.

### Cách đối chiếu

Bản chép Sao Mai cho đúng R-01 và R-03, với nguồn P1 và P3. Nếu thử trên Academy, ghi đúng bốn nhóm, 14 bài và không thay đổi trang. Ghi bạn đã dùng extension hay diễn tập.

</details>

[Bài 9 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/claude-in-chrome) · [Mục lục khóa](../README.md)
