# 09 · Agents và workflows

**Đầu ra** là sơ đồ luồng và execution log của pipeline hỗ trợ mẫu.

1. Xây chuỗi cố định gồm phân loại → truy xuất FAQ → soạn bản nháp → kiểm trích dẫn. Route ca thiếu dữ liệu sang yêu cầu bổ sung ngay từ đầu.
2. Chạy truy xuất lexical và vector song song khi hai bước độc lập. Ghi thời gian từng nhánh và kết quả hợp nhất.
3. So pipeline với một lượt agent được phép chọn giữa tool đọc ticket và tool tìm FAQ. Đặt giới hạn vòng, timeout và tiêu chí chuyển người duyệt.
4. Tiêm lỗi một nhánh, một kết quả thiếu nguồn và một lượt quá giới hạn. Kiểm log cho biết input, tool, lỗi và lý do dừng.

**Đạt khi** lặp lại được các nhánh và giải thích được khi nào chuỗi cố định đủ dùng, khi nào việc cho agent chọn bước tạo giá trị.
