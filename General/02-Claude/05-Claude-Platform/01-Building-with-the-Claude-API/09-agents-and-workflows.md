# 09 · Agents và workflows

## Cơ chế

Workflow giữ chuỗi bước rõ, có thể rẽ nhánh hoặc chạy song song. Agent có thể tự chọn bước khi dữ liệu giữa chừng thay đổi hướng xử lý, đổi lại thêm độ trễ, lượt và nhu cầu quan sát.

## Cách dùng hiệu quả

Dùng pipeline cố định làm baseline, thêm phần agent ở đoạn cần quyết định linh hoạt. Giới hạn thời gian, vòng lặp và quyền, ghi rõ trạng thái dừng.

**Ví dụ.** Hai truy xuất lexical và vector có thể chạy song song. Ca thiếu ID có thể route để hỏi lại bằng quy tắc cố định.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là sơ đồ luồng và execution log của pipeline hỗ trợ mẫu.

1. Xây chuỗi cố định gồm phân loại → truy xuất FAQ → soạn bản nháp → kiểm trích dẫn. Route ca thiếu dữ liệu sang yêu cầu bổ sung ngay từ đầu.
2. Chạy truy xuất lexical và vector song song khi hai bước độc lập. Ghi thời gian từng nhánh và kết quả hợp nhất.
3. So pipeline với một lượt agent được phép chọn giữa tool đọc ticket và tool tìm FAQ. Đặt giới hạn vòng, timeout và tiêu chí chuyển người duyệt.
4. Tiêm lỗi một nhánh, một kết quả thiếu nguồn và một lượt quá giới hạn. Kiểm log cho biết input, tool, lỗi và lý do dừng.

**Đạt khi** lặp lại được các nhánh và giải thích được khi nào chuỗi cố định đủ dùng, khi nào việc cho agent chọn bước tạo giá trị.

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
