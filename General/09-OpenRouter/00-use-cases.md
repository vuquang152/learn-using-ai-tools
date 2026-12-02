# OpenRouter dùng để làm gì và có thể làm gì?

Giả sử bạn muốn đọc email của khách hàng rồi đưa mỗi yêu cầu về đúng nhóm hỗ trợ. OpenRouter giúp bạn thử nhiều model trên cùng bộ email và cung cấp một API để đưa model đã chọn vào ứng dụng. Model phân tích nội dung. Ứng dụng chủ động lấy email, xác thực dữ liệu, kiểm kết quả, lưu trạng thái và quyết định cách phân công. [OpenRouter Quickstart](https://openrouter.ai/docs/quickstart)

## OpenRouter dùng để làm gì?

1. **Thử và chọn model cho một công việc cụ thể.** Ví dụ, dùng cùng một đoạn biên bản để xem model nào trích đúng người phụ trách và hạn chót. Thử nhanh trong Chat. Khi cần đo nhiều mẫu, giữ nguyên dữ liệu, chỉ dẫn và cách chấm rồi ghi lại model ID của từng lượt gọi. [OpenRouter Chat](https://openrouter.ai/chat) · [Danh mục model](https://openrouter.ai/models)
2. **Đưa một bước AI vào ứng dụng hoặc workflow.** Backend hoặc n8n gửi prompt và dữ liệu đã chuẩn bị qua API. Phần còn lại của hệ thống dùng kết quả để tạo bản nháp, đề xuất nhãn hoặc đưa item sang bước duyệt. Với dữ liệu sẽ đi vào phần mềm, chọn model hỗ trợ Structured Outputs và xác định JSON Schema để quy định trường, kiểu và giá trị cho phép. [Structured Outputs](https://openrouter.ai/docs/guides/features/structured-outputs) · [Bài n8n với OpenRouter](../04-n8n/04-ai-with-openrouter.md)
3. **Duy trì cùng một tích hợp khi cần đổi model hoặc provider.** Model là mô hình xử lý dữ liệu. Provider vận hành endpoint phục vụ model. Một model có thể có nhiều endpoint. Nhóm vận hành có thể giới hạn provider phù hợp với yêu cầu dữ liệu, ưu tiên giá hoặc độ trễ và chuẩn bị model dự phòng cho những lỗi định tuyến có hỗ trợ. [Provider Routing](https://openrouter.ai/docs/guides/routing/provider-selection) · [Model Fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks)
4. **Đo mức dùng trước khi mở rộng.** Dùng kết quả và chi phí từng lượt để đánh giá một bước AI. Giả sử cùng chạy 100 mẫu, model A tốn 0,05 USD và 50 kết quả được chấp nhận, còn model B tốn 0,08 USD và 90 kết quả được chấp nhận. Chi phí API trên mỗi kết quả được chấp nhận lần lượt là 0,001 và khoảng 0,00089 USD. Ghi thêm tỷ lệ phải duyệt để ước lượng khối lượng công việc còn lại. Xem Activity để tổng hợp và dùng Logs để truy lại từng lượt. [Activity](https://openrouter.ai/docs/guides/features/activity) · [Logs](https://openrouter.ai/docs/guides/features/logs)

## OpenRouter có thể làm gì?

Khả năng phụ thuộc model và endpoint phục vụ. Trên trang model, kiểm tra loại dữ liệu vào và ra, cửa sổ ngữ cảnh, tham số cần dùng và giá trước khi thử. [Danh mục model](https://openrouter.ai/models) · [Dữ liệu đa phương thức](https://openrouter.ai/docs/guides/overview/multimodal/overview)

| Nhu cầu | Đầu vào và việc model làm | Đầu ra và cách kiểm |
| --- | --- | --- |
| Tóm tắt hoặc soạn bản nháp | Biên bản họp và yêu cầu trích quyết định, việc cần làm, người phụ trách | Bản tóm tắt hoặc email nháp. Đối chiếu với nguồn, nhất là tên, ngày và cam kết. |
| Phân loại văn bản | Nội dung ticket và danh sách nhãn `shipping`, `billing`, `other` | Nhãn, tóm tắt và bằng chứng trích từ nội dung. Ticket mơ hồ vào hàng đợi duyệt. |
| Trích xuất dữ liệu có cấu trúc | Văn bản hợp đồng mẫu hoặc ảnh chứng từ với model hỗ trợ ảnh | JSON có số chứng từ, ngày, tổng tiền. Kiểm kiểu dữ liệu, đối chiếu số với trang gốc và đánh dấu trường thiếu. |
| Hỏi đáp theo tài liệu nội bộ | Câu hỏi cùng đoạn tài liệu được hệ thống truy xuất | Câu trả lời và ID đoạn nguồn. Kiểm câu trả lời dựa trên nguồn truy xuất và báo thiếu căn cứ khi không tìm thấy tài liệu liên quan. |
| Tìm tài liệu theo ý nghĩa | Câu hỏi và các đoạn tài liệu đưa qua endpoint embeddings để tạo vector | Ứng dụng tìm trong chỉ mục vector. Kiểm đoạn chứa câu trả lời có xuất hiện trong các kết quả đầu hay không. |
| Tra cứu dữ liệu mới qua công cụ của ứng dụng | Yêu cầu “Đơn DH-104 đã giao chưa?” và mô tả công cụ tra đơn | Model đề xuất tên công cụ và đối số. Code xác minh quyền, tra hệ thống đơn hàng, gửi kết quả cho model để diễn giải. |
| Chuyển lời nói thành văn bản | Tệp ghi âm cuộc họp và model hỗ trợ phiên âm | Bản chép lời làm đầu vào cho bước tóm tắt. Nghe lại các đoạn có tên riêng, con số hoặc chất lượng âm thanh kém. |
| Tạo hoặc chỉnh hình ảnh | Mô tả hình minh họa hoặc ảnh mẫu với model hỗ trợ đầu ra ảnh | Ảnh để duyệt. Kiểm bố cục, chữ, màu và yêu cầu thương hiệu. |

[PDF và cách phân tích](https://openrouter.ai/docs/guides/overview/multimodal/pdfs) · [Embeddings API](https://openrouter.ai/docs/api/api-reference/embeddings/submit-an-embedding-request) · [Hỏi đáp kết hợp truy xuất](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/rag) · [Client Tools](https://openrouter.ai/docs/guides/features/tool-calling) · [Phiên âm](https://openrouter.ai/docs/guides/overview/multimodal/stt) · [Tạo ảnh](https://openrouter.ai/docs/guides/overview/multimodal/image-generation)

Ví dụ với trợ lý hỏi đáp, ứng dụng chia sổ tay thành đoạn, giữ ID nguồn, tạo embeddings rồi lưu vector vào chỉ mục. Khi người dùng hỏi, ứng dụng tìm các đoạn liên quan rồi gửi chúng cùng câu hỏi cho model trả lời. Bạn có thể đánh giá hai bước riêng bằng một câu hỏi có đáp án biết trước. Kiểm đoạn chứa đáp án có được tìm thấy rồi mới kiểm model diễn giải đoạn đó có đúng không. [Hướng dẫn truy xuất và xếp hạng tài liệu](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/rag)

## Chọn model, định tuyến và cách xử lý lỗi

| Quyết định | Cách áp dụng | Điều cần đối chiếu |
| --- | --- | --- |
| Chọn model theo đầu ra | Cố định model ID khi so sánh. Dùng schema nếu bước tiếp theo đọc JSON. Nếu schema bắt buộc, kiểm hỗ trợ của endpoint và cân nhắc `provider.require_parameters: true`. | JSON đọc được và đúng cấu trúc. Dữ liệu trong JSON khớp với nguồn và quy tắc nghiệp vụ. |
| Chọn provider cho cùng một model | Giới hạn provider bằng `provider.only` khi có danh sách đã duyệt. Khi ưu tiên tốc độ, `provider.sort: "latency"` ưu tiên thời gian đến token đầu. | Danh sách càng hẹp thì càng ít endpoint có thể phục vụ. Đo thêm thời gian đến kết quả hoàn chỉnh đối với tác vụ cần đọc hết JSON. |
| Chuẩn bị model dự phòng | Dùng `models` để thử model khác theo thứ tự trong các ca lỗi được hỗ trợ. Đánh giá từng model dự phòng với cùng bộ mẫu, đầu vào và schema. | Chất lượng, chi phí và thời gian có thể thay đổi theo model thực tế. Ứng dụng vẫn cần nhánh xử lý khi model trả thành công về HTTP nhưng kết quả sai. |
| Kiểm dữ liệu được phép gửi | Chỉ đưa trường cần thiết vào request. Với dữ liệu nội bộ, đối chiếu chính sách OpenRouter, chính sách endpoint và các tùy chọn lưu dữ liệu với yêu cầu của tổ chức. | Nếu bỏ dữ liệu nhạy cảm thì vẫn phải giữ đủ thông tin để làm bài toán. Nếu ràng buộc định tuyến khiến không còn endpoint phù hợp, chuyển ca đó sang xử lý thủ công. |

[Provider Routing](https://openrouter.ai/docs/guides/routing/provider-selection) · [Model Fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) · [Chính sách lưu dữ liệu của provider](https://openrouter.ai/docs/guides/privacy/provider-logging) · [Kiểm soát chi tiêu](https://openrouter.ai/docs/guides/best-practices/spend-controls)

## Thực hành chọn đầu ra cho bài toán phân luồng ticket

**Đầu ra** là bảng chấm model có input, nhãn mong đợi, lý do, quyết định xử lý và một ca lỗi. Bạn có thể làm lượt đầu bằng cách đối chiếu phản hồi mô phỏng dưới đây.

| ID | Ticket giả | Nhãn mong đợi | Quyết định |
| --- | --- | --- | --- |
| T-01 | “Đã trả tiền nhưng hóa đơn xuất hiện hai lần.” | `billing` | Đề xuất nhóm thanh toán. |
| T-02 | “Mã vận đơn có rồi nhưng ba ngày chưa thấy giao.” | `shipping` | Đề xuất nhóm vận chuyển. |
| T-03 | “Nhờ hỗ trợ giúp mình việc hôm qua.” | `other` | Chuyển duyệt để hỏi lại. |
| T-04 | “Giao trễ và thẻ bị trừ hai lần.” | `other` | Chuyển duyệt vì có hai vấn đề thuộc hai nhóm. |

1. Viết chỉ dẫn có ba nhãn và quy tắc cho ticket mơ hồ hoặc có nhiều vấn đề. Yêu cầu model trả `category` và một đoạn `evidence` chép từ nội dung. Giữ ID ticket trong ứng dụng để nối kết quả với dữ liệu gốc.
2. Đối chiếu một phản hồi hợp lệ mô phỏng cho T-01, `{"category":"billing","evidence":"hóa đơn xuất hiện hai lần"}`. Kiểm nhãn đúng, đoạn bằng chứng có trong đầu vào và quyết định là đề xuất nhóm thanh toán.
3. Đối chiếu một phản hồi sai nghiệp vụ mô phỏng cho T-04, `{"category":"billing","evidence":"thẻ bị trừ hai lần"}`. Phản hồi đúng cấu trúc và có bằng chứng, nhưng chỉ bao quát một vấn đề. Đánh dấu ca này sai so với đáp án và ghi quyết định mong đợi là chuyển duyệt. Thử thêm JSON thiếu `category` để kiểm tra lỗi cấu trúc ở bước xác thực.
4. Nếu muốn so hai model thật, dùng cùng bảng, prompt và schema. Ghi nhãn, bằng chứng, model ID thực tế, provider, thời gian và chi phí nếu có. Tính số ca đúng trên tổng số ca, số ca đáng lẽ phải duyệt nhưng bị phân nhóm sai, và chi phí trên mỗi kết quả được chấp nhận nếu có đủ dữ liệu. Bốn mẫu này dùng để thử cách chấm. Mở rộng bộ mẫu theo nhóm vấn đề trước khi so chất lượng để chọn model.

**Đạt khi** bạn lưu bảng chấm, phân biệt được lỗi cấu trúc với lỗi nghiệp vụ và xác định được phản hồi nào cần người duyệt. Tiếp tục với [bài gọi API và đọc phản hồi](./01-first-api-request.md) hoặc [workflow phân loại ticket bằng n8n](../04-n8n/04-ai-with-openrouter.md).

Đối chiếu nguồn ngày 02/12/2026.
