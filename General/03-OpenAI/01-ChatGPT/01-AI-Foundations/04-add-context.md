# 4. Cung cấp ngữ cảnh

Ngữ cảnh gồm thông tin giúp ChatGPT hiểu việc cụ thể như đối tượng đọc, kỳ báo cáo, tài liệu tham chiếu và định nghĩa nội bộ. Dữ liệu quan trọng nên đi kèm nhãn dễ nhận biết. Nếu có nhiều phiên bản, nêu rõ tài liệu nào có thẩm quyền với từng trường.

## Chọn lượng thông tin vừa đủ

Để tóm tắt một đoạn, dán đoạn liên quan và nói mục đích. Khi hỏi từ nhiều tài liệu, thêm tên, ngày, trạng thái phê duyệt và phạm vi cần đọc. Với báo cáo định kỳ, xác định ngày chốt và kỳ báo cáo. Một ví dụ ngắn về định dạng có thể giúp khi cấu trúc đầu ra khó tả, miễn là phân biệt rõ dữ kiện ví dụ với dữ kiện của lần hiện tại. [ChatGPT Learn — Prompting](https://learn.chatgpt.com/docs/prompting)

## Ví dụ về xung đột nguồn

Trong dự án Mây, kế hoạch đã duyệt ghi M3 hạn 15/11. Bản nháp cũ đề xuất 18/11. Bản tin giữ 15/11, ghi 18/11 là đề xuất chưa duyệt và ghi trạng thái M3 là chưa xác nhận nếu cập nhật không đề cập. Thứ tự đưa tệp vào không quyết định thẩm quyền. Nếu hai bản đều ghi đã duyệt và chưa rõ bản có hiệu lực, hỏi người quản lý trước khi dùng hạn.
