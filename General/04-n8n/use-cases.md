# n8n dùng để làm gì và có thể làm gì?

n8n đảm nhiệm các bước điều phối của một quy trình. Chẳng hạn, một form chỉ biết đã có lần gửi mới, CRM giữ hồ sơ khách và hệ thống thông báo chuyển tin tới nhóm phụ trách. n8n có thể nhận lần gửi, tra hồ sơ, chọn người xử lý theo quy tắc, cập nhật CRM và ghi lại kết quả. Khi có lỗi, bạn mở execution để biết bước nào nhận dữ liệu gì và bước nào cần làm lại. [Giới thiệu n8n](https://n8n.io/) · [Hiểu execution](https://docs.n8n.io/build/understand-workflows/understand-executions)

## n8n có thể làm gì trong một workflow?

| Việc workflow cần làm | Cơ chế trong n8n | Quyết định bạn cần đưa ra |
| --- | --- | --- |
| Bắt đầu đúng lúc | Schedule Trigger chạy theo lịch. Webhook nhận HTTP. Trigger của ứng dụng lắng nghe sự kiện được hỗ trợ. | Chạy khi sự kiện đến hay gom theo đợt? Thời gian và múi giờ nào tính vào một kỳ báo cáo? |
| Đọc và ghi ở nhiều ứng dụng | Node tích hợp dùng các thao tác có sẵn. HTTP Request đọc hoặc ghi qua API và có thể cấu hình phân trang. | Hệ thống nào giữ bản ghi gốc? Credential được phép đọc hoặc ghi trường nào? |
| Chuẩn hóa và ghép dữ liệu | Edit Fields đổi tên hoặc ánh xạ trường. Split Out tách danh sách thành item. Merge ghép các luồng dữ liệu theo khóa phù hợp. | Trường nào bắt buộc? Dùng ID nào để ghép cùng một khách, đơn hàng hoặc ticket? |
| Quyết định và chờ | If hoặc Switch chọn nhánh. Wait tạm dừng execution và tiếp tục khi đến thời điểm hoặc nhận tín hiệu phù hợp. | Điều kiện nào tự động được? Ai duyệt và quy trình làm gì khi quá hạn? |
| Lưu và dùng lại | Data Tables hoặc hệ thống lưu trữ đích giữ trạng thái. Sub-workflow dùng lại các bước giữa nhiều workflow. | Trạng thái nào cần giữ qua các lần chạy? Cần khóa hoặc ràng buộc nào khi nhiều sự kiện đến cùng lúc? |
| Theo dõi và phục hồi | Executions cho thấy trạng thái từng lượt. Error workflow có thể nhận lỗi và thực hiện bước xử lý đã cấu hình. | Lỗi nào nên thử lại? Làm sao biết một lần chạy lại có ghi hoặc gửi trùng? |

[Điều khiển luồng](https://docs.n8n.io/build/flow-logic) · [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest) · [Wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait) · [Data Tables](https://docs.n8n.io/build/work-with-data/data-tables) · [Sub-workflow](https://docs.n8n.io/build/flow-logic/break-workflows-into-smaller-parts)

## n8n dùng để làm gì trong công việc thực tế?

### 1. Tự động tiếp nhận khách hàng tiềm năng

Đầu vào là sự kiện từ form, có `submission_id`, email và khu vực. Webhook nhận dữ liệu, Edit Fields chuẩn hóa trường và If kiểm tra dữ liệu tối thiểu. Với lượt hợp lệ, workflow tra hoặc cập nhật hồ sơ trong CRM, rồi tạo việc cho nhóm phụ trách khu vực. `submission_id` dùng để nhận diện lượt gửi lại, còn ID hồ sơ CRM dùng để cập nhật đúng khách qua nhiều lượt gửi.

Nếu form gửi lại cùng sự kiện do không nhận được phản hồi, workflow cần giữ một việc cho lần gửi ấy. Khi thiếu email, lưu lý do `missing_email` để người phụ trách xử lý. Kiểm bằng dữ liệu giả gồm một lượt hợp lệ, một lượt gửi lại và một lượt thiếu email. Bằng chứng là hồ sơ đích, số việc tạo ra và kết quả của từng `submission_id`. [Webhook và kết nối API](./02-api-and-control-flow.md)

### 2. Đồng bộ CRM sang cơ sở dữ liệu báo cáo

Đầu vào là danh sách khách vừa thay đổi trong CRM. Workflow chạy theo lịch, gọi từng trang API, sửa kiểu và tên trường, rồi upsert vào bảng đích theo ID gốc. Sau khi lấy và ghi thành công cả đợt, lưu mốc đồng bộ cho lần sau. Nếu API dùng thời gian cập nhật và có bản ghi cùng thời điểm, dùng thứ tự ổn định có thêm ID nếu API hỗ trợ, hoặc đọc chồng một khoảng rồi hợp nhất lại theo ID.

Giả sử trang đầu đã ghi được một số dòng nhưng trang thứ hai trả lỗi. Workflow giữ mốc cũ để lượt sau có thể đọc lại phần chưa xong. Upsert giúp cập nhật các dòng từ trang đầu theo cùng ID. Ca thử cần lưu mốc trước và sau lỗi, đối chiếu số ID nguồn và đích, rồi kiểm tra bản ghi chỉ có ở trang hai sau khi phục hồi. Với lượt chạy song song, kiểm tra thêm cơ chế ràng buộc ID và cách lưu mốc để hai lượt không ghi đè tiến độ của nhau. [Phân trang HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest#pagination) · [Thực hành phục hồi lỗi](./03-testing-and-reliability.md)

### 3. Lập báo cáo định kỳ từ nhiều nguồn

Vào buổi sáng, Schedule Trigger lấy đơn hàng phát sinh và lượt hoàn tiền đã xử lý trong ngày hôm trước theo múi giờ báo cáo. Workflow chuẩn hóa đơn vị tiền, tính tổng riêng cho từng nguồn và tạo bản nháp cho người phụ trách. Ví dụ ngày hôm trước có hai đơn trị giá 300.000 và 200.000 VND cùng một lượt hoàn 50.000 VND cho đơn cũ. Bản nháp cần hiện tổng giá trị đơn phát sinh 500.000, tiền hoàn đã xử lý 50.000 và chênh lệch 450.000 VND. Nếu cần bảng chi tiết theo đơn, cộng các lượt hoàn theo mã đơn trước khi ghép và giữ các lượt hoàn của đơn cũ trong báo cáo.

API hoàn tiền trả danh sách rỗng thành công là một tín hiệu có thể dùng để tính 0. API hết thời gian chờ là dấu hiệu thiếu dữ liệu. Trong ca lỗi, workflow gắn trạng thái `incomplete` và giữ nháp để kiểm tra. Bằng chứng gồm khoảng ngày đã truy vấn, số liệu từng nguồn và lý do bản nháp thiếu số liệu. [Schedule Trigger và múi giờ](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger)

### 4. Điều phối một yêu cầu mua sắm qua phê duyệt

Form gửi yêu cầu có mã `PR-17`, nhóm ngân sách và số tiền. Workflow dùng quy tắc nội bộ để xác định người duyệt, lưu `pending` rồi chờ tín hiệu phê duyệt. Wait có thể nhận callback từ hệ thống phê duyệt và có giới hạn chờ. Khi tiếp tục, workflow kiểm tra quyền người duyệt, thời hạn và trạng thái hiện tại. Nhánh duyệt cập nhật `approved` rồi tạo bản nháp đề nghị mua. Nhánh từ chối hoặc hết hạn ghi trạng thái và lý do để nhóm tiếp nhận xem lại.

Thử ba lượt giả lập được duyệt, bị từ chối và hết hạn. Lưu mã yêu cầu, kết quả phê duyệt và số bản nháp tạo ra ở mỗi lượt. Với một quyết định gửi hai lần, đối chiếu rằng chỉ có một bản nháp cho cùng mã yêu cầu. Wait giúp duy trì trạng thái của một lượt đang chờ. Quyền phê duyệt và quy tắc tạo bản nháp là phần bạn cấu hình theo hệ thống của mình. [Wait và các điều kiện tiếp tục](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait)

### 5. Phân loại ticket có nội dung tự do bằng AI

Đầu vào là nội dung như “Mã vận đơn đã có nhưng đơn chưa đến”. n8n nhận ticket, giữ ID, lọc trường cần gửi, rồi gọi model để đề xuất nhãn và tóm tắt. OpenRouter có thể định tuyến yêu cầu tới model. Khi nhận JSON, n8n kiểm tra cấu trúc và nhãn cho phép trước khi đặt kết quả ở trạng thái đề xuất. Ticket chưa rõ nhóm hoặc có phản hồi model lỗi đi tới người duyệt. [Vai trò và khả năng của OpenRouter](../09-OpenRouter/00-use-cases.md)

Kiểm tra hai điều riêng. Phản hồi đúng JSON cho biết workflow đọc được dữ liệu. So sánh với mẫu do người gán nhãn cho biết model có hiểu đúng nội dung không. Dùng một ticket giao hàng, một ticket hóa đơn, một ticket mơ hồ và một phản hồi JSON lỗi để kiểm nhãn, nhánh đi qua và ID còn giữ. Với workflow có bước tác động như gửi thư hoặc sửa hồ sơ, bạn có thể đặt phê duyệt trước hành động tương ứng. [Bài mô phỏng n8n với OpenRouter](./04-ai-with-openrouter.md) · [Phê duyệt thao tác của AI Agent](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/)

### 6. Phát hiện lỗi lặp và theo dõi khi đã phục hồi

Một workflow tra dữ liệu bị timeout nhiều lần có thể tạo nhiều thông báo về cùng một sự cố. Error workflow có thể nhận thông tin lượt chạy thất bại, lưu trạng thái sự cố theo khóa như `workflow + node + dịch vụ + loại lỗi` và gửi thông báo nội bộ khi mở sự cố mới. Lượt lỗi tiếp theo bổ sung số lần và thời điểm. Một workflow theo lịch có thể kiểm tra lại dịch vụ và cập nhật trạng thái `recovered` khi thấy dịch vụ hoạt động.

Mô phỏng hai lỗi liên tiếp rồi một lượt thành công. Bằng chứng là một thông báo mở sự cố, số lần lỗi bằng hai và mốc phục hồi. Với một thao tác ghi có thể đã thành công trước khi mất kết nối, đối chiếu trạng thái ở hệ thống đích hoặc dùng idempotency key nếu API hỗ trợ trước khi thử lại. [Error workflow](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully) · [Xem và chạy lại execution](https://docs.n8n.io/workflows/executions/all-executions/)

## Bài tập thiết kế quy trình tiếp nhận

**Đầu ra** là sơ đồ workflow và bảng kết quả dự kiến cho bốn lượt gửi form. Dùng dữ liệu giả, lưu kết quả trong một trang Markdown.

```mermaid
flowchart TD
    receive["Webhook nhận lượt gửi"] --> validate{"Có email?"}
    validate -->|Không| review["Ghi lý do thiếu dữ liệu"]
    validate -->|Có| seen{"Lượt gửi đã hoàn tất?"}
    seen -->|Có| duplicate["Ghi lượt gửi lại"]
    seen -->|Chưa| update["Cập nhật CRM và tạo việc"]
    update -->|Thành công| done["Ghi đã hoàn tất"]
    update -->|Lỗi| retry["Ghi bước lỗi để phục hồi"]
```

1. Chọn `submission_id` để theo dõi lượt gửi và xác định ID dùng để tìm hồ sơ CRM. Ghi trường mà mỗi bước cần đọc hoặc ghi. Với bước tạo việc, xác định cách tra cứu việc theo `submission_id` nếu phải tiếp tục sau lỗi.
2. Đi theo sơ đồ với bảng dưới đây. Ghi node cuối và trạng thái của mỗi lượt. Với lỗi CRM, chỉ định bước sẽ thử lại và dữ liệu cần giữ để làm được việc đó.
3. Đối chiếu kết quả cuối. Có một việc cho `F-1` và một việc cho `F-3` sau phục hồi. Lượt `F-2` có lý do cần bổ sung. Bảng kết quả cho phép truy từng quyết định theo ID.

| Lượt | Dữ liệu giả | Trạng thái dự kiến |
| --- | --- | --- |
| 1 | `F-1`, `lan@example.com`, khu vực miền Nam | Hoàn tất và có một việc cho nhóm phụ trách |
| 2 | Gửi lại đúng dữ liệu của `F-1` | Ghi nhận gửi lại, số việc của `F-1` vẫn là một |
| 3 | `F-2`, thiếu email | Cần bổ sung, lý do `missing_email` |
| 4 | `F-3`, `minh@example.com`, CRM báo timeout khi cập nhật | Ghi bước lỗi, sau phục hồi đối chiếu đúng một việc cho `F-3` |

Khi muốn dựng và xem execution thật trên dữ liệu giả, bắt đầu từ [bài 01 về item](./01-triggers-and-data.md) và [bài 02 về Webhook và HTTP Request](./02-api-and-control-flow.md). Quay lại [lộ trình n8n](./README.md) để chọn bài tiếp theo.

Đối chiếu nguồn ngày 02/12/2026.
