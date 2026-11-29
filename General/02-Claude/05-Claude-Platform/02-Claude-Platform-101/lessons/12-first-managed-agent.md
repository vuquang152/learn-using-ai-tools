# Bài 12 — Xây Managed Agent đầu tiên và đọc event stream

Bốn khái niệm chính là agent, environment, session và event. Academy minh họa tạo agent, môi trường, phiên, mở stream rồi mới gửi đầu vào. Trạng thái idle còn cần đọc lý do dừng, chẳng hạn `end_turn` hoặc `requires_action`.

**Ví dụ.** Replay giả lập cho thấy Claude yêu cầu tra chính sách, trả “Cần mã giao dịch” rồi phiên chờ input.

## Bài thực hành

1. Trong [lab](../practice/README.md), chạy `python3 lab.py events` và `python3 lab.py events --missing`. Ghi các dòng tool, text và trạng thái.
2. Thêm một fixture `session.status_idle` với `stop_reason.type` là `requires_action`. Chạy test để đối chiếu ứng dụng nhận ra đang chờ thao tác.
3. Nếu có Managed Agents và quyền tạo môi trường thử, dùng mẫu Python của Academy với tác vụ ghi và đếm dòng của một tệp giả trong vùng thử. Mở stream trước khi gửi kickoff và lưu ID phiên, thứ tự sự kiện cùng đầu ra.
4. Giả lập mất stream. Giữ ID phiên và ghi kế hoạch tải lại sự kiện đã bỏ lỡ, loại trùng khi nối stream.

## Kết quả mong đợi

Ca bình thường in tool, nội dung và `idle: end_turn`. Ca mất stream báo `stream incomplete`. Ca `requires_action` chờ xử lý. Một lượt thật, nếu chạy, phải có log riêng với fixture.

[Bài 12 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent) · [Mục lục](../README.md)
