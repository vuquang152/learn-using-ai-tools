# 02 — Workflow kết nối API

Bạn sẽ mở rộng [bài 01](./01-triggers-and-data.md) để tra nhóm phụ trách cho mỗi ticket có dữ liệu hợp lệ. Hai workflow chạy trên cùng một n8n instance và dùng dữ liệu giả.

| Mẫu workflow | Vai trò |
| --- | --- |
| [Mock ticket lookup](./practice/workflow-samples.md#02--mock-ticket-lookup) | API thử nghiệm nhận `GET` từ Webhook và trả JSON với HTTP `200` hoặc `404` |
| [Look up sample tickets](./practice/workflow-samples.md#02--look-up-sample-tickets) | Workflow gọi API từ nhánh hợp lệ và ghi trạng thái cho mỗi ticket |

## 1. Chạy API thử nghiệm

1. Sao chép JSON của mẫu **Mock ticket lookup** vào tệp `02-ticket-lookup-mock.workflow.json` trên máy. Tạo workflow mới, chọn `⋯` → **Import from File**, rồi chọn tệp vừa lưu.
2. Mở `Receive lookup` (Webhook). Node nhận `GET` ở path `learn-n8n-ticket-lookup`. **Respond** dùng **Respond to Webhook** để node `Reply to lookup` đặt body và mã HTTP.
3. Thử **Test URL** bằng cách chọn **Listen for test event**, rồi mở URL ấy kèm `?id=A-1` trong trình duyệt. Ví dụ local là `http://127.0.0.1:5678/webhook-test/learn-n8n-ticket-lookup?id=A-1`. Kiểm tra trường `query.id` trong output của `Receive lookup`. [Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/), [Respond to Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook/).
4. Chọn **Publish** trên bản mock để đăng ký **Production URL**. Phiên bản cũ có thể hiển thị công tắc **Active**. Mở lại `Receive lookup` và sao chép **Production URL**. Kiểm tra bằng trình duyệt hoặc terminal. Thay URL mẫu bên dưới bằng URL vừa sao chép nếu bạn dùng n8n Cloud, cổng hoặc hostname khác.

```bash
curl -i 'http://127.0.0.1:5678/webhook/learn-n8n-ticket-lookup?id=A-1'
curl -i 'http://127.0.0.1:5678/webhook/learn-n8n-ticket-lookup?id=A-2'
```

| Request | HTTP | JSON body |
| --- | --- | --- |
| `?id=A-1` | `200` | `{"id":"A-1","team":"support"}` |
| `?id=A-2` | `404` | `{"id":"A-2","error":"not_found"}` |

Tham số tùy chọn `mode=timeout` đi qua `Wait three seconds` trước khi trả cùng JSON. [Bài 03](./03-testing-and-reliability.md) dùng tham số này để tạo lỗi timeout có thể lặp lại.

## 2. Gọi API từ workflow

1. Sao chép JSON của mẫu **Look up sample tickets** vào tệp `02-look-up-tickets.workflow.json` trên máy, rồi dùng **Import from File** trong một workflow mới. Mở `Look up ticket` (HTTP Request) và kiểm tra **Method** là `GET`. **URL** trỏ tới Production URL của mock, với `id` đặt ở **Query Parameters** bằng biểu thức `{{ $json.id }}`. Với bản cài local thông thường, giữ URL có sẵn. Với n8n Cloud, dán Production URL của instance. Nếu Docker chỉ đổi cổng truy cập từ máy host, HTTP Request trên cùng container vẫn gọi cổng nội bộ `5678`. [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/).
2. Xem `Valid ticket?` (If). Điều kiện đúng khi `id` là chuỗi có nội dung và `priority` là `high` hoặc `low`. Item hợp lệ đi tới `Look up ticket`, item thiếu dữ liệu đi tới `Mark needs input`. [If](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/).
3. Chọn **Execute Workflow**. So sánh ba node `Valid ticket?`, `Look up ticket` và `Record lookup result`. HTTP Request trả dữ liệu mới từ API. `Record lookup result` lấy `team` từ response và lấy `id`, `priority` từ item được liên kết ở `Normalize tickets` bằng `$('Normalize tickets').item.json`. [Item linking](https://docs.n8n.io/data/data-mapping/data-item-linking/item-linking-concepts/).
4. Mở `Mark needs input`. Kiểm tra `A-2` vẫn có ID gốc và nằm ở nhánh `false` của `Valid ticket?`. Mở input của `Look up ticket` để xác nhận node này chỉ nhận `A-1`.

Nếu dùng API thật sau bài tập, đối chiếu phương thức, tham số và JSON response với tài liệu của dịch vụ. Khi API yêu cầu xác thực, cấu hình **Credentials** trong HTTP Request. [Credentials của HTTP Request](https://docs.n8n.io/integrations/builtin/credentials/httprequest/).

## 3. Kiểm thử lỗi và lưu bằng chứng

| Ca | Dữ liệu ở `Load sample tickets` | Kỳ vọng |
| --- | --- | --- |
| Tra cứu hợp lệ | `{"id":"A-1","priority":" HIGH "}` | `Record lookup result` có `id: A-1`, `priority: high`, `status: looked_up`, `team: support` |
| Thiếu dữ liệu | `{"id":"A-2"}` | `Mark needs input` có `id: A-2`, `priority: unknown`, `status: needs_input` |
| Lỗi HTTP có chủ đích | Chỉ giữ `{"id":"A-2","priority":"low"}` trong mảng | `Look up ticket` nhận `A-2` và execution báo HTTP `404` |

Ca mặc định chứa hai item đầu. Để thử `404`, thay mảng ở `Load sample tickets` bằng mảng chỉ gồm item của ca cuối, rồi chạy lại toàn workflow. Giữ lỗi hiển thị bằng cách để **Never Error** tắt. Nếu gặp `404` ngay với `A-1`, kiểm tra trạng thái publish, phương thức `GET` và Production URL của mock trước khi sửa dữ liệu. [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/), [Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/).

**Đạt khi** bạn lưu được bản workflow export cùng ảnh hoặc JSON đầu ra của hai nhánh và bằng chứng lỗi `404` gồm node lỗi và ID đầu vào. Khôi phục mảng mẫu ban đầu để dùng lại trong [bài 03 — Kiểm thử và phục hồi lỗi](./03-testing-and-reliability.md). Nếu dừng ở đây, có thể **Unpublish** workflow mock sau khi hoàn thành. [n8n Academy — N8N102](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N102%2B2026H2/about).
