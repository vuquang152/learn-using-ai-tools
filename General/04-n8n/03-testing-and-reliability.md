# 03 — Kiểm thử và phục hồi lỗi

**Đầu ra** là bản sao của workflow [bài 02](./02-api-and-control-flow.md) có timeout, thử lại có giới hạn và ghi kết quả tra cứu vào Data Table theo ID. Giữ workflow mock đã publish và dùng dữ liệu giả.

## 1. Ghi kết quả theo ID

1. Dùng **Duplicate** trên workflow `Look up sample tickets` và đặt tên bản sao là `Learn n8n - Recover ticket lookup`. Khôi phục mảng mẫu mặc định của bài 02 nếu trước đó đã thay dữ liệu để thử `404`. Trong **Workflow Settings**, bật **Save manual executions** để có thể mở lại các lượt chạy tay.
2. Trong cùng project, tạo Data Table tên `learn_n8n_ticket_results`. Thêm bốn cột kiểu String là `ticket_id`, `priority`, `status` và `team`. Dùng `ticket_id` cho ID nghiệp vụ vì Data Table có cột `id` riêng. [Data Tables](https://docs.n8n.io/data/data-tables/)
3. Nối node **Data Table** sau `Record lookup result`. Chọn tài nguyên **Row**, thao tác **Upsert** và bảng vừa tạo. Trong điều kiện so khớp, đặt `ticket_id` bằng expression `{{ $json.id }}`. Ánh xạ cột `ticket_id` từ `{{ $json.id }}`, rồi ánh xạ ba cột còn lại từ `{{ $json.priority }}`, `{{ $json.status }}` và `{{ $json.team }}`. [Thao tác Upsert](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.datatable/rows)
4. Chạy thủ công. Mở Data Table để xác nhận có một dòng `A-1 | high | looked_up | support`. Trong execution, kiểm tra `A-2` vẫn đi tới `Mark needs input`. Chỉ đầu ra của nhánh tra cứu thành công được nối vào bảng.

## 2. Tạo timeout rồi chạy lại

1. Mở `Look up ticket` và thêm query parameter `mode` với giá trị `timeout`. Mock sẽ đợi ba giây trước khi gửi phản hồi. Đặt **Options → Timeout** là `1000` ms. Trong **Settings**, giữ **On Error → Stop Workflow**.
2. Chạy một lần với **Retry On Fail** tắt để ghi nhận timeout ban đầu. Sau đó bật **Retry On Fail**, đặt **Max Tries** là `2` và **Wait Between Tries (ms)** là `500`. Chạy lại, chờ execution báo lỗi sau các lần thử. So sánh thời lượng hai lượt. Nếu mock lưu execution production, lọc các lượt của mock theo thời gian để đối chiếu các request có `query.mode: timeout` và `query.id: A-1`. [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) · [Retry On Fail](https://docs.n8n.io/integrations/builtin/rate-limits/)
3. Mở **Executions**, chọn lượt lỗi và xem input cùng thông báo của `Look up ticket`. Kiểm tra node ghi bảng chưa chạy ở lượt lỗi và bảng vẫn có dòng `A-1` từ lần thành công.
4. Xóa query parameter `mode`, trả **Timeout** về giá trị ban đầu hoặc bỏ tùy chọn này, rồi chạy lại hai lần tuần tự. Kiểm tra Data Table vẫn chỉ có một hàng cho `ticket_id = A-1`.
5. Nếu kết thúc bài thực hành, chọn **Unpublish** ở workflow mock để tắt Production URL.

## Bằng chứng hoàn thành

| Ca | Kỳ vọng |
| --- | --- |
| A-1 hợp lệ | Kết quả `looked_up` và một dòng có đúng `ticket_id` |
| A-2 thiếu priority | `needs_input`, HTTP Request chỉ nhận A-1 |
| Mock phản hồi chậm | Timeout xuất hiện ở `Look up ticket` và node ghi bảng dừng ở lượt lỗi |
| Chạy lại sau phục hồi | Execution thành công, bảng còn một dòng cho A-1 sau hai lượt tuần tự |

**Đạt khi** bạn có bản export workflow đã phục hồi, ảnh hoặc ID execution của ca lỗi và ảnh Data Table sau khi chạy lại. Ghi ngắn nguyên nhân, node lỗi, ID đầu vào và thay đổi đã giúp chạy lại thành công. [Xem và chạy lại execution](https://docs.n8n.io/workflows/executions/all-executions/) · [Workflow Settings](https://docs.n8n.io/workflows/settings/)

## Áp dụng vào quy trình thật

Với API thật, chọn thử lại theo loại lỗi. Timeout của một lượt đọc có thể là tạm thời. Phản hồi `404` cần kiểm lại ID hoặc URL, còn `401` cần kiểm credential. Với thao tác có tác động như tạo bản ghi trên hệ thống ngoài, hãy kiểm khả năng hỗ trợ idempotency key và chạy thử ca gửi lặp. Bài tập Data Table ở đây kiểm ca tuần tự với một ID.

Nếu cần xử lý lỗi tập trung, tạo workflow bắt đầu bằng **Error Trigger**, rồi chọn workflow đó ở **Workflow Settings → Error workflow**. Thử trên workflow dùng trigger tự động trong môi trường thử nghiệm. Lượt chạy tay ở bài này dùng tab **Executions** để xem lỗi. [Xử lý lỗi workflow](https://docs.n8n.io/flow-logic/error-handling/) · [Error Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.errortrigger/) · [n8n Academy — N8N103](https://learn.n8n.io/courses/course-v1%3An8n%2BN8N103%2B2026H2/about)

Đối chiếu nguồn ngày 02/12/2026.

