# Trigger và luồng dữ liệu

**Đầu ra** là workflow chạy tay để chuẩn hóa các yêu cầu hỗ trợ.

1. Nối Manual Trigger với Edit Fields. Trong Edit Fields, dùng chế độ JSON để tạo một trường `tickets` kiểu mảng với dữ liệu mẫu bên dưới.
2. Dùng Split Out trên `tickets`. Mở kết quả của node để xác nhận có hai item, mỗi item chứa một ID và priority.
3. Dùng Edit Fields để tạo output chỉ gồm `id` và `priority`. Ánh xạ ID từ item và chuẩn hóa priority bằng expression như `{{ ($json.priority ?? 'unknown').trim().toLowerCase() }}`. Chọn đường dẫn trường theo output thực tế của Split Out.
4. Chạy lại sau khi bỏ priority của A-2. Lưu workflow và ảnh hoặc JSON của execution.

```json
{
  "tickets": [
    {"id": "A-1", "priority": " HIGH "},
    {"id": "A-2", "priority": "low"}
  ]
}
```

**Đạt khi** lượt đầu cho hai priority `high` và `low`, lượt sau cho `high` và `unknown`. ID giữ nguyên ở cả hai lượt.

Nguồn: [n8n Academy — N8N101](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N101%2B2026H2/about).
