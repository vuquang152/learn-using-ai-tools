# 04 — n8n

n8n là nền tảng tự động hóa workflow. Bạn dùng trình soạn thảo trực quan để nối ứng dụng, API và cơ sở dữ liệu, rồi định nghĩa từng bước xử lý. Ví dụ, khi nhận ticket, n8n có thể chuẩn hóa dữ liệu, tra nhóm phụ trách qua API và lưu kết quả. Nếu nội dung cần đọc hiểu, bạn có thể thêm bước AI để đề xuất nhãn trước khi người phụ trách duyệt. [Trang chủ n8n](https://n8n.io/) · [Hướng dẫn nhập môn của Vietnix](https://vietnix.vn/n8n-la-gi/)

## n8n dùng để làm gì?

n8n hữu ích khi công việc lặp lại qua nhiều ứng dụng và bạn xác định được lúc bắt đầu, dữ liệu cần dùng và kết quả mong đợi. Ví dụ, mỗi lần khách điền form, một người đang phải kiểm tra trường bắt buộc, tra CRM, cập nhật hồ sơ và báo nhóm phụ trách. Workflow có thể tiếp nhận sự kiện, làm các bước đó theo quy tắc và lưu trạng thái để người phụ trách chỉ cần xem các ca ngoại lệ. Cùng cách đó có thể tự động hóa đồng bộ dữ liệu, lập báo cáo theo lịch hoặc chuyển yêu cầu đến người duyệt. [Ví dụ trên trang n8n](https://n8n.io/) · [Thư viện workflow](https://n8n.io/workflows/)

## n8n có thể làm gì?

Workflow có thể bắt đầu từ lịch, webhook hoặc sự kiện ứng dụng, rồi gọi API, đổi cấu trúc dữ liệu, ghép bản ghi theo ID, phân nhánh, lưu trạng thái và chờ phê duyệt. Khi bước xử lý cần đọc văn bản tự do hoặc trích xuất nội dung, n8n có thể gọi model để nhận đề xuất và kiểm tra đề xuất đó trước khi ghi dữ liệu. Với execution đã lưu, bạn có thể xem các node đã chạy, dữ liệu đi qua chúng và vị trí lỗi. [Điều khiển luồng](https://docs.n8n.io/build/flow-logic) · [Xem execution](https://docs.n8n.io/workflows/executions/all-executions/)

Xem [n8n trong công việc thực tế](./use-cases.md) để theo dõi sáu tình huống từ dữ liệu đầu vào đến kết quả, gồm cả lúc nhận sự kiện trùng, API lỗi giữa chừng hoặc người duyệt không phản hồi.

## Phiên bản triển khai và sản phẩm

| Lựa chọn | Phù hợp khi | Cần biết |
| --- | --- | --- |
| **n8n Cloud** | Muốn mở editor ngay và để n8n vận hành hạ tầng | Có bản dùng thử. Các gói Cloud gồm Starter, Pro và Enterprise. Xem giới hạn lượt chạy và tính năng theo gói. |
| **Self-hosted Community** | Học trên máy cá nhân hoặc tự vận hành trên hạ tầng của mình | Community chạy miễn phí theo Sustainable Use License. Registered Community mở thêm một số tính năng khi đăng ký. Bạn quản lý cập nhật, dữ liệu, sao lưu và truy cập. |
| **Self-hosted Business / Enterprise** | Đội ngũ cần vận hành trên hạ tầng riêng với khả năng quản trị và mở rộng theo gói | Dùng giấy phép trả phí. Business là lựa chọn self-hosted, còn Enterprise cũng có lựa chọn Cloud. |
| **n8n OEM** | Muốn nhúng trình soạn thảo workflow vào sản phẩm để khách hàng tự tạo hoặc chỉnh quy trình | Đây là gói thương mại riêng. Xem điều khoản trước khi tích hợp cho người dùng bên ngoài. |

[Chọn cách dùng n8n](https://docs.n8n.io/choose-how-to-use-n8n.md) · [So sánh gói và giá](https://n8n.io/pricing/) · [Giấy phép theo trường hợp sử dụng](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) · [n8n OEM](https://n8n.io/oem/)

Trong editor, dùng node tích hợp cho các thao tác có sẵn, **HTTP Request** cho API, **Edit Fields** và expressions để ánh xạ dữ liệu, và **Code** khi cần biến đổi bằng mã. Thư viện template cho phép xem cách người khác xây workflow. Kiểm tra trigger, credentials và các bước ghi dữ liệu trước khi chạy template. [Danh mục tích hợp](https://n8n.io/integrations/) · [Thư viện workflow](https://n8n.io/workflows/)

Ngoài trình soạn thảo workflow, n8n còn có các tính năng sau. Khả năng sử dụng tùy phiên bản, gói và cấu hình instance.

- **AI trong workflow** gồm node gọi model, AI Agent, MCP, đánh giá và phê duyệt. Dùng khi model cần tham gia một phần của quy trình có trigger và các bước xử lý rõ ràng. [Tài liệu AI trong workflow](https://docs.n8n.io/advanced-ai/)
- **Agents (Preview)** là nơi tạo agent có cấu hình model, chỉ dẫn và công cụ riêng trong project. **Chat Hub** là giao diện để trò chuyện với các model và agent được cấp quyền. [Agents](https://docs.n8n.io/build/build-and-manage-agents) · [Chat Hub](https://docs.n8n.io/build/ways-of-building-workflows/chat-hub)
- **n8n Assistant** hỗ trợ tạo, sửa và kiểm thử workflow từ cuộc trò chuyện trong editor. **Self-hosted AI Starter Kit** là mẫu Compose để thử môi trường AI cục bộ với Ollama, Qdrant và PostgreSQL. Các bài dưới đây dùng editor workflow cơ bản. [n8n Assistant](https://docs.n8n.io/build/ways-of-building-workflows/n8n-assistant) · [AI Starter Kit](https://docs.n8n.io/deploy/host-n8n/deploy-with-the-ai-starter-kit.md)

## Năm khái niệm để đọc workflow

| Khái niệm | Xem ở đâu trong ví dụ ticket |
| --- | --- |
| **Workflow** | Toàn bộ sơ đồ nhận, chuẩn hóa, tra cứu và lưu ticket. |
| **Trigger** | Bước khởi đầu. Manual Trigger để chạy tay, Schedule Trigger để chạy theo lịch, Webhook để nhận yêu cầu HTTP. |
| **Node** | Một bước như tách danh sách, gọi API hoặc chọn nhánh bằng If. |
| **Item và expression** | Ticket A-1 là một item. Expression `{{ $json.id }}` lấy ID của item đang được xử lý. Mở Input và Output để xem cấu trúc trước khi viết expression. |
| **Credentials và execution** | Credential giữ thông tin xác thực của dịch vụ. Execution ghi nhận một lượt chạy để bạn kiểm tra node, dữ liệu và lỗi. |

[Cấu trúc dữ liệu](https://docs.n8n.io/data/data-structure/) · [Ánh xạ dữ liệu trong editor](https://docs.n8n.io/data/data-mapping/data-mapping-ui/) · [Xem execution](https://docs.n8n.io/workflows/executions/all-executions/)

## Lộ trình thực hành

Mỗi bài có một đầu ra, một ca lỗi và bằng chứng cần lưu. Bạn có thể nhập workflow mẫu hoặc dựng lại từng node để hiểu cách cấu hình.

| Bước | Bài học | Đầu ra |
| --- | --- | --- |
| 00 | [Chọn cách cài và mở n8n](./00-install-and-run.md) | Editor hoạt động và kết quả từ workflow chạy tay |
| 01 | [Trigger và luồng dữ liệu](./01-triggers-and-data.md) | Hai ticket được tách thành item và chuẩn hóa priority |
| 02 | [Webhook, kết nối API và phân nhánh](./02-api-and-control-flow.md) | Webhook mock và execution cho ca thành công, thiếu dữ liệu và HTTP 404 |
| 03 | [Kiểm thử và phục hồi lỗi](./03-testing-and-reliability.md) | Execution timeout, thử lại có giới hạn và bằng chứng upsert |
| 04 | [Phân loại ticket bằng AI với OpenRouter](./04-ai-with-openrouter.md) | Workflow chạy với dữ liệu giả lập và có nhánh duyệt khi đầu ra không hợp lệ |

Các bài 01–03 nối tiếp chủ đề Essentials, Integrations và In Practice của [n8n Academy](https://learn.n8n.io/). Nếu muốn hiểu model ID, định tuyến và cách đọc phản hồi trước khi kết nối n8n, xem [lộ trình OpenRouter](../09-OpenRouter/README.md).

Đối chiếu nguồn ngày 02/12/2026.
