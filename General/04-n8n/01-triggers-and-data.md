# 01 — Trigger và luồng dữ liệu

Bạn sẽ tạo một workflow chạy tay để chuẩn hóa danh sách yêu cầu hỗ trợ. Đây là bài làm quen với canvas, cấu trúc của item và cách đọc dữ liệu vào/ra của từng node.

Sao chép JSON của mẫu **Normalize sample tickets** vào tệp `01-normalize-tickets.workflow.json` trên máy. Mở một workflow mới, chọn `⋯` → **Import from File** rồi chọn tệp vừa lưu. Bạn cũng có thể dựng bốn node theo bảng bên dưới. [Mẫu Normalize sample tickets](./practice/workflow-samples.md#01--normalize-sample-tickets), [hướng dẫn import và export của n8n](https://docs.n8n.io/workflows/export-import/).

| Node trong mẫu | Loại | Thiết lập chính |
| --- | --- | --- |
| `Start manually` | Manual Trigger | Khởi động khi bạn chọn **Execute Workflow** |
| `Load sample tickets` | Edit Fields | Chọn **Mode** → **JSON Output**, rồi dán dữ liệu mẫu |
| `Split tickets` | Split Out | **Fields To Split Out** là `tickets`, **Include** là **No Other Fields**, để trống **Destination Field Name** |
| `Normalize tickets` | Edit Fields | Chọn **Mode** → **JSON Output**, chuyển ô JSON sang **Expression**, rồi nhập biểu thức chuẩn hóa |

Nối các node theo thứ tự trong bảng. Dữ liệu mẫu nhập ở `Load sample tickets` là một item chứa mảng `tickets`.

```json
{
  "tickets": [
    {"id": "A-1", "priority": " HIGH "},
    {"id": "A-2", "priority": "low"}
  ]
}
```

Biểu thức tại `Normalize tickets` đọc `$json` của từng item. Nó giữ nguyên ID, chuẩn hóa chuỗi priority và dùng `unknown` khi giá trị thiếu, rỗng hoặc sai kiểu.

```javascript
{{ {
  id: $json.id ?? '',
  priority: typeof $json.priority === 'string'
    ? ($json.priority.trim().toLowerCase() || 'unknown')
    : 'unknown'
} }}
```

## Chạy và kiểm tra

1. Chọn **Execute Workflow**. Mở `Split tickets` và so sánh **Input** với **Output**. Bạn sẽ thấy một item chứa mảng ở đầu vào và hai item có trường `id`, `priority` ở đầu ra.
2. Mở `Normalize tickets` → **Output** → **JSON**. Đối chiếu `A-1` có `high`, `A-2` có `low`.
3. Tạo ca thiếu dữ liệu bằng cách sửa phần tử thứ hai ở `Load sample tickets` thành `{ "id": "A-2" }`. Chạy lại toàn workflow và xác nhận `A-2` có `unknown`.
4. Lưu bản export bằng `⋯` → **Download** cùng JSON hoặc ảnh của `Normalize tickets` ở cả hai lượt. Nếu cần mở lại từ **Executions**, bật **Save manual executions** trong **Settings** trước khi chạy. [Thiết lập workflow](https://docs.n8n.io/workflows/settings/).

**Đạt khi** bạn có hai bằng chứng đầu ra, mỗi lượt vẫn giữ `A-1` và `A-2`, và giải thích được vì sao `Split Out` khiến bước chuẩn hóa nhận lần lượt từng ticket.

Ứng dụng cùng mẫu cho danh sách dòng đơn hàng, phản hồi khảo sát hoặc bản ghi từ API. Tiếp tục với [bài 02 — Workflow kết nối API](./02-api-and-control-flow.md) để phân nhánh theo dữ liệu đã chuẩn hóa.

Đọc thêm về các node và khóa học tương ứng. [Edit Fields](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.set/), [Split Out](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.splitout/), [n8n Academy — N8N101](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N101%2B2026H2/about).
