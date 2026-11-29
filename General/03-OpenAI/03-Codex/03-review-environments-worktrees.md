# Tutorial 3 — Review, môi trường và worktree

## Mục tiêu

Tách công việc song song, giữ workspace sạch và review thay đổi bằng bằng chứng.

## Chọn môi trường

| Nhu cầu | Lựa chọn |
| --- | --- |
| Cần file và tool local hiện có | Local environment |
| Cần task độc lập, tái lập hoặc chạy nền | Cloud/isolated environment nếu khả dụng |
| Hai thay đổi cùng repository nhưng cần tách diff | Git worktree |
| Chỉ cần đọc/review | Chế độ read-only hoặc quyền tối thiểu |

## Thực hiện

1. Ghi lại branch hiện tại và trạng thái working tree. Không để agent ghi đè thay đổi chưa commit của bạn.
2. Tạo một worktree/branch riêng cho task thử nghiệm. Giao Codex một phạm vi rõ và không chia sẻ cùng file với task khác nếu có thể.
3. Khi hoàn tất, review theo thứ tự: file list → diff → test output → hành vi chạy thật. Đừng bắt đầu từ summary.
4. Yêu cầu một lượt review độc lập tập trung vào correctness, regression, security và thiếu test. Finding phải chỉ ra file/dòng hoặc ca tái hiện.
5. Chỉ hợp nhất khi diff sạch và cách verify có thể chạy lại.

## Bài thử lỗi

Tạo một thay đổi uncommitted ở workspace chính, rồi bắt đầu task trong worktree. Bài đạt khi thay đổi chính vẫn nguyên vẹn và diff của task không trộn lẫn.

## Bằng chứng hoàn thành

- Có branch/worktree tách biệt.
- Review xác nhận file list và diff trước summary.
- Mọi finding được xác minh hoặc bác bỏ bằng bằng chứng.
- Workspace ban đầu không bị thay đổi ngoài ý muốn.

Nguồn: [ChatGPT Learn — Developers](https://learn.chatgpt.com/docs/developers). Kiểm tra ngày 28/11/2026.

