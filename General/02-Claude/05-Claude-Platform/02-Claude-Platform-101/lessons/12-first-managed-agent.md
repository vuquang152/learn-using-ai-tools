# Bài 12 — Xây Managed Agent đầu tiên và đọc event stream

Bốn khái niệm chính là agent, environment, session và event. Academy minh họa tạo agent, môi trường, phiên, mở stream rồi mới gửi đầu vào. Trạng thái idle còn cần đọc lý do dừng, chẳng hạn `end_turn` hoặc `requires_action`.

**Ví dụ.** Replay giả lập cho thấy Claude yêu cầu tra chính sách, trả “Cần mã giao dịch” rồi phiên chờ input.

## Cách hoạt động

Tách cấu hình lâu dài của agent, môi trường chạy, session cụ thể và dòng event. Khi nhận trạng thái idle, lý do dừng phân biệt lượt đã kết thúc với ca phải xử lý yêu cầu tiếp. Mất stream trước sự kiện cuối là trạng thái chưa xác nhận.

## Cách dùng hiệu quả

Mở stream theo trình tự Academy, lưu ID phiên, phân loại event và giữ dữ liệu cần thiết để nối lại. Đừng đánh dấu thành công chỉ vì đã thấy một câu trả lời. Kiểm stop reason, đầu ra và các hành động đang chờ. Khi thử lại, tránh áp dụng hai lần cùng thao tác có tác động.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Trong [lab](../practice/README.md), chạy `python3 lab.py events` và `python3 lab.py events --missing`. Ghi các dòng tool, text và trạng thái.
2. Thêm một fixture `session.status_idle` với `stop_reason.type` là `requires_action`. Chạy test để đối chiếu ứng dụng nhận ra đang chờ thao tác.
3. Nếu có Managed Agents và quyền tạo môi trường thử, dùng mẫu Python của Academy với tác vụ ghi và đếm dòng của một tệp giả trong vùng thử. Mở stream trước khi gửi kickoff và lưu ID phiên, thứ tự sự kiện cùng đầu ra.
4. Giả lập mất stream. Giữ ID phiên và ghi kế hoạch tải lại sự kiện đã bỏ lỡ, loại trùng khi nối stream.

### Cách đối chiếu

Ca bình thường in tool, nội dung và `idle: end_turn`. Ca mất stream báo `stream incomplete`. Ca `requires_action` chờ xử lý. Một lượt thật, nếu chạy, phải có log riêng với fixture.

</details>

[Bài 12 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent) · [Mục lục](../README.md)
