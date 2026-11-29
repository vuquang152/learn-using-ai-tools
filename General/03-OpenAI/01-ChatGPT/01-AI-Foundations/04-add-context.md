# 4. Thêm ngữ cảnh

**Đầu ra:** Bản tin có nguồn cho hạn, trạng thái và thông tin còn thiếu.

Ngữ cảnh cần đủ để xử lý đúng việc. Với tài liệu có nhiều phiên bản, chỉ rõ kỳ báo cáo, tài liệu nào được dùng cho từng trường và cách xử lý xung đột.

1. Dùng [A, B và C](../../practice/weekly-update-sources.md). Gắn nhãn A là kế hoạch đã duyệt, B là cập nhật đã xác nhận, C là bản nháp cũ chỉ dùng để nhận diện xung đột.
2. Yêu cầu bản tin gồm bảng ba mốc, phần thiếu thông tin và ghi chú về đề xuất đổi hạn. Mỗi hạn và trạng thái đã xác nhận cần ID nguồn. Với dữ liệu thiếu, yêu cầu ghi đã kiểm nguồn nào.
3. Mở từng dòng được dẫn và kiểm xem dòng đó có hỗ trợ đúng trường. Đọc kỹ hạn của M3 và số mục đã kiểm của M2.

**Tình huống lỗi:** Đưa C lên đầu và chạy lại. Thứ tự dán nguồn không thay đổi thẩm quyền. Nếu bản tin ghi M3 hạn 18/11, bổ sung quy tắc ưu tiên nguồn vào prompt rồi kiểm lại.

**Bằng chứng:** Lưu bản tin đã sửa và bảng gồm nhận định, ID nguồn, kết quả đối chiếu. Tự hỏi vì sao B2 xác nhận hoàn tất nhưng A2 chỉ xác nhận hạn.
