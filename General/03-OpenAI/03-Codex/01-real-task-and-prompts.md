# Tutorial 1 — Task thật và prompt contract

## Mục tiêu

Giao một task đủ context để Codex có thể khám phá, sửa, chạy kiểm tra và báo cáo mà không phải đoán tiêu chí.

## Prompt contract

```text
Goal:
- <kết quả người dùng nhìn thấy>

Context:
- <entry point, issue, file hoặc ví dụ>

Constraints:
- <phạm vi, compatibility, điều không được thay đổi>

Acceptance criteria:
1. ...
2. ...

Verify:
- <test/lint/build hoặc cách kiểm thủ công>

Before editing:
- Inspect the relevant code and report blockers or contradictions.
```

Không cần viết prompt dài nếu repository đã chứa context tốt. Ưu tiên tiêu chí kiểm chứng được thay cho mô tả kiểu “làm cho tốt hơn”.

## Thực hiện

1. Chọn một bug hoặc feature nhỏ có thể xác nhận trong dưới một giờ.
2. Gửi contract và yêu cầu Codex khám phá trước khi sửa. So sánh file nó tìm được với entry point bạn biết.
3. Cho phép triển khai khi plan khớp phạm vi. Theo dõi approval: dependency, network, lệnh ngoài sandbox hoặc hành động ghi bên ngoài cần được hiểu rõ.
4. Yêu cầu test mục tiêu, rồi test rộng hơn theo rủi ro. Cuối cùng yêu cầu summary gồm file đổi, hành vi đổi, lệnh đã chạy và phần chưa kiểm tra.
5. Tự đọc diff; không dùng summary thay cho review.

## Bài thử lỗi

Để acceptance criteria thiếu một edge case quan trọng, sau đó bổ sung bằng một test thất bại. Quan sát Codex cập nhật triển khai từ bằng chứng thay vì tranh luận với test.

## Bằng chứng hoàn thành

- Contract có goal, constraint, acceptance criteria và verify.
- Diff không chứa thay đổi ngoài phạm vi.
- Có output của test/lint/build liên quan.
- Summary nêu trung thực phần chưa kiểm tra.

Nguồn: [OpenAI Academy — Codex](https://openai.com/academy/codex/). Kiểm tra ngày 28/11/2026.

