# 05 · RAG và Agentic Search

## Cơ chế

RAG tách truy xuất nguồn khỏi sinh câu trả lời. BM25 phù hợp từ khóa chính xác, vector phù hợp câu diễn đạt lại. Hybrid có thể gộp và khử trùng nếu mỗi đoạn giữ nguồn và phiên bản. Agentic search có thể điều chỉnh truy vấn khi chưa đủ căn cứ.

## Cách dùng hiệu quả

Đo truy xuất bằng việc đoạn mong đợi có vào top-k, rồi kiểm câu trả lời có được đoạn đó hỗ trợ. Giới hạn số lượt mở rộng truy vấn và có trạng thái thiếu căn cứ.

**Ví dụ.** Tìm mã lỗi PDF theo từ khóa. Câu “tệp không lên được” có thể cần tìm theo ý nghĩa rồi kiểm lại chính sách.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là báo cáo truy xuất FAQ có ID đoạn, câu trả lời và trích dẫn.

1. Tạo ba tài liệu giả về hoàn phí, tải PDF và quy trình liên hệ. Chia theo đề mục, gắn ID tài liệu, phiên bản và ID đoạn. Giữ vài câu hỏi cùng đoạn đúng để đánh giá.
2. Tìm top-k bằng BM25. Tạo chỉ mục vector với một mô hình embeddings riêng. Dùng cùng dữ liệu để so độ bao phủ của hai cách, sau đó thử gộp thứ hạng và loại đoạn trùng ID.
3. Đưa các đoạn được chọn vào prompt và yêu cầu trích đúng ID. Với truy vấn mơ hồ, thử một vòng viết lại từ khóa rồi truy xuất lại trong giới hạn đã đặt.
4. Thử câu có mã lỗi chính xác, câu diễn đạt lại cùng ý và câu hỏi ngoài FAQ. Đối chiếu đoạn đúng có vào top-k hay không và câu trả lời có bám đoạn đó hay không.

**Đạt khi** tách được lỗi truy xuất khỏi lỗi sinh câu trả lời và ca ngoài FAQ báo thiếu căn cứ.

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
