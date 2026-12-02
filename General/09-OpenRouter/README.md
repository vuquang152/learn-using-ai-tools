# 09 — OpenRouter

OpenRouter là dịch vụ gọi các mô hình AI qua một API. Bạn chọn model để xử lý dữ liệu và OpenRouter định tuyến yêu cầu đến provider đang phục vụ model đó. Một model có thể được nhiều provider triển khai với giá, độ trễ và chính sách dữ liệu khác nhau. [OpenRouter Quickstart](https://openrouter.ai/docs/quickstart) · [Cách OpenRouter định tuyến](https://learn.openrouter.ai/courses/what-is-openrouter/how-routing-works)

Đọc [OpenRouter dùng để làm gì và có thể làm gì?](./00-use-cases.md) để thấy OpenRouter nằm ở đâu trong một ứng dụng, mỗi loại model xử lý được đầu vào nào và cách kiểm kết quả trước khi đưa vào quy trình.

## Bắt đầu từ công việc cần làm

| Việc cần làm | Nơi thao tác | Đầu ra |
| --- | --- | --- |
| So sánh chất lượng tóm tắt, phân loại hoặc trích xuất | Chọn hai model trong Chat và thử cùng dữ liệu mẫu | Hai kết quả được chấm theo cùng tiêu chí. [OpenRouter Chat](https://openrouter.ai/chat) |
| Chọn model cho ứng dụng | Đọc model ID, loại input/output, cửa sổ ngữ cảnh, giá và provider trên trang model | Model ID cùng lý do chọn. [Danh mục model](https://openrouter.ai/models) |
| Tích hợp một bước AI vào script | Tạo API key cho bài tập, gửi yêu cầu và đọc JSON trả về | Request, kết quả và bằng chứng xử lý lỗi. [Bài thực hành gọi API](./01-first-api-request.md) |
| Đưa kết quả AI vào quy trình có nhiều bước | Gọi OpenRouter từ n8n rồi kiểm tra kết quả trước khi phân nhánh | Workflow phân loại yêu cầu hỗ trợ. [Bài n8n với OpenRouter](../04-n8n/04-ai-with-openrouter.md) |
| Theo dõi mức dùng | Tổng hợp mức dùng trong Activity, mở Logs để xem từng yêu cầu | Số lượt gọi và chi phí đối chiếu được với lần chạy. [Activity](https://openrouter.ai/docs/guides/features/activity) · [Logs](https://openrouter.ai/docs/guides/features/logs) |

## Chọn model và kiểm soát lượt gọi

1. **Chốt tiêu chí trước khi thử.** Ví dụ khi phân loại ticket, nhãn phải thuộc danh sách cho phép. So sánh trên cùng bộ ticket đã gán nhãn và ghi lại model ID thực tế từ phản hồi.
2. **Chọn cách định tuyến.** Dùng model ID cụ thể để so sánh. Bạn có thể thêm `models` để chọn các model dự phòng theo thứ tự. Dùng cấu hình `provider` khi cần kiểm soát endpoint phục vụ cùng một model, chẳng hạn chỉ chọn các provider đã được duyệt. [Model fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) · [Provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)
3. **Đặt giới hạn trước khi tự động hóa.** Dùng key riêng có mức chi phù hợp, giới hạn token đầu ra và kiểm tra giá của từng model trong danh sách, kể cả model dự phòng. Kiểm tra `usage.cost` và Activity sau khi chạy mẫu. Router `openrouter/free` phục vụ bài tập dùng model miễn phí, model thực tế và khả năng phục vụ có thể thay đổi theo lượt gọi. [Free Models Router](https://openrouter.ai/openrouter/free) · [Spend controls](https://openrouter.ai/docs/guides/best-practices/spend-controls)
4. **Kiểm tra dữ liệu gửi ra ngoài.** Dùng dữ liệu giả khi học. Khi triển khai, xem chính sách lưu dữ liệu của OpenRouter và từng provider được phép xử lý dữ liệu trước khi gửi nội dung nội bộ. [Provider logging](https://openrouter.ai/docs/guides/privacy/provider-logging) · [Chính sách thu thập dữ liệu](https://openrouter.ai/docs/guides/privacy/data-collection)

Sau khi chọn bài toán, chuyển sang [bài gọi Chat Completions](./01-first-api-request.md). Bài có sẵn phản hồi mẫu để đọc bằng `jq`. Phần gọi API cần tài khoản, khóa API và kết nối mạng.

Đối chiếu nguồn ngày 02/12/2026.
