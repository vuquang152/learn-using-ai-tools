# Bài 10 — Làm việc trong Microsoft 365

Cowork có thể chuẩn bị báo cáo từ nhiều nguồn. Trong Microsoft 365, dùng Claude để làm việc ngay trên tệp hoặc email đang mở, tùy ứng dụng, add-in và quyền của workspace.

**Ví dụ.** Phân tích chênh lệch trong Excel, chuyển dữ kiện đã kiểm sang memo Word hoặc slide PowerPoint, rồi tạo bản nháp Outlook. Người duyệt mở từng tệp để kiểm.

| Ứng dụng | Nhiệm vụ thử | Điểm kiểm |
| --- | --- | --- |
| Excel | Tính chênh lệch thực tế trừ kế hoạch | Công thức tham chiếu ô đúng và tổng khớp |
| Word | Viết đoạn tóm tắt từ bảng đã kiểm | Nêu đúng số liệu và người phụ trách chưa xác nhận |
| PowerPoint | Làm một slide từ đoạn tóm tắt | Giữ số liệu, nhãn và đơn vị |
| Outlook | Soạn bản nháp gửi người duyệt giả lập | Tóm đúng nội dung và dừng ở bản nháp |

## Cách hoạt động

Cowork hữu ích khi hợp nhất nhiều nguồn thành bản nháp. Trong ứng dụng Office, bạn có thể làm việc với đối tượng cụ thể như bảng dữ liệu, slide hoặc đoạn văn đang mở. Khi chuyển kết quả giữa ứng dụng, dữ kiện và quan hệ với nguồn cần được mang theo.

## Cách dùng hiệu quả

Trong Excel, kiểm công thức và ô tham chiếu. Trong Word và PowerPoint, kiểm thông điệp, số liệu và phiên bản nguồn. Trong Outlook, kiểm người nhận và đích gửi, giữ bản nháp nếu chưa duyệt. Khi số Excel thay đổi, cập nhật đầu ra sau đó từ phiên bản mới và đối chiếu cả tiêu đề, đơn vị và tổng.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Nhập bảng [chỉ số](../practice/input/chi-so.md) vào bản sao Excel hoặc trình bảng tính bạn có. Dùng hàng 1 làm tiêu đề, hàng 2–3 làm dữ liệu, B là kế hoạch, C là thực tế và D là chênh lệch.
2. Tính D2 và D3 bằng C trừ B. Ở hàng 4 tính tổng kế hoạch, thực tế và chênh lệch. So công thức với phép tính tay.
3. Dùng một add-in bạn có quyền để hoàn thiện một đầu ra trong bảng trên. Viết kế hoạch chuyển đầu ra đó sang một ứng dụng khác. Có thể diễn tập bằng tệp văn bản nếu chưa có add-in hoặc quyền truy cập.
4. Thử đổi thực tế Vận hành từ 9 thành 10. Đối chiếu báo cáo, slide hoặc email sau khi làm mới số liệu.

### Cách đối chiếu

Trước thay đổi, B4 = 20, C4 = 18, D4 = −2. Sau thay đổi, C4 = 19 và D4 = −1. Sản phẩm tiếp theo giữ cùng số liệu với phiên bản bảng đang dùng, và không có email được gửi.

</details>

[Bài 10 trên Claude Academy](https://academy.claude.com/courses/introduction-to-claude-cowork/claude-for-microsoft-365) · [Mục lục khóa](../README.md)
