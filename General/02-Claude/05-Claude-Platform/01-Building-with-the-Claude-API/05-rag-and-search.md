# 05 · RAG và Agentic Search

**Đầu ra** là báo cáo truy xuất FAQ có ID đoạn, câu trả lời và trích dẫn.

1. Tạo ba tài liệu giả về hoàn phí, tải PDF và quy trình liên hệ. Chia theo đề mục, gắn ID tài liệu, phiên bản và ID đoạn. Giữ vài câu hỏi cùng đoạn đúng để đánh giá.
2. Tìm top-k bằng BM25. Tạo chỉ mục vector với một mô hình embeddings riêng. Dùng cùng dữ liệu để so độ bao phủ của hai cách, sau đó thử gộp thứ hạng và loại đoạn trùng ID.
3. Đưa các đoạn được chọn vào prompt và yêu cầu trích đúng ID. Với truy vấn mơ hồ, thử một vòng viết lại từ khóa rồi truy xuất lại trong giới hạn đã đặt.
4. Thử câu có mã lỗi chính xác, câu diễn đạt lại cùng ý và câu hỏi ngoài FAQ. Đối chiếu đoạn đúng có vào top-k hay không và câu trả lời có bám đoạn đó hay không.

**Đạt khi** tách được lỗi truy xuất khỏi lỗi sinh câu trả lời và ca ngoài FAQ báo thiếu căn cứ.
