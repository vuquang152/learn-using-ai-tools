# Tutorial 4 — Automation và integrations

## Mục tiêu

Chuyển một prompt đã ổn định thành workflow lặp lại mà vẫn kiểm soát identity, quyền và đầu ra.

## Thực hiện

1. Chọn việc lặp lại có đầu vào/đầu ra rõ, ví dụ cập nhật dependency report hoặc kiểm tra tài liệu lệch với code. Chạy thủ công vài lần trước khi tự động hóa.
2. Xác định surface phù hợp: scheduled task trong app, non-interactive mode, SDK/App Server hoặc integration như GitHub. Chỉ chọn phần cần cho bài toán.
3. Pin input (revision, thư mục, nguồn), giới hạn tool/network, đặt timeout và định nghĩa status thành công. Output phải gồm artifact, bằng chứng verify và lỗi có cấu trúc.
4. Với integration bên ngoài, kiểm tra identity đang dùng, scope đọc/ghi và approval cho hành động có hậu quả.
5. Chạy dry run, một ca thành công và một ca lỗi. Workflow không được gửi/deploy/merge chỉ vì agent tự đánh giá là xong.

## Bài thử lỗi

Cho input thiếu hoặc test command lỗi. Automation phải trả failed/needs-attention và giữ lại log đủ để tái hiện.

## Bằng chứng hoàn thành

- Có mô tả trigger, input, output, permission và stop condition.
- Có log pass/fail.
- Có đường quay lại thao tác thủ công khi integration không khả dụng.

Nguồn: [OpenAI Academy — Codex](https://openai.com/academy/codex/), [ChatGPT Learn — Developers](https://learn.chatgpt.com/docs/developers). Kiểm tra ngày 28/11/2026.
