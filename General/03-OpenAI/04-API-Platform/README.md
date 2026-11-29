# OpenAI API Platform

Nhánh builder trên Academy có năm khóa OpenAI API. Học theo thứ tự để tránh bắt đầu bằng code trước khi rõ bài toán và tiêu chí chất lượng:

1. [Scope AI Solutions](https://academy.openai.com/public/courses/scope-ai-solutions-kjplw)
2. [Evaluate AI Applications](https://academy.openai.com/public/courses/evaluate-ai-applications-pxds7)
3. [Design and Build Agentic Systems](https://academy.openai.com/public/courses/design-and-build-agentic-systems-k5uke)
4. [Build with Retrieval-Augmented Generation](https://academy.openai.com/public/courses/build-with-retrieval-augmented-generation-2v6xg)
5. [Optimize AI Application Performance](https://academy.openai.com/public/courses/optimize-ai-application-performance-1k50h)

Tutorial hiện có là một lab nhập môn cho khóa Evaluate AI Applications, chưa bao phủ trọn khóa.

## Đầu ra

Một bảng kết quả kiểm thử khi dùng Responses API để rút trích dữ kiện từ ghi chú mẫu.

## Thực hiện

1. Theo Developer quickstart, cấu hình API key qua biến môi trường và chọn model bạn có quyền dùng. Dùng SDK hoặc ví dụ request trong tài liệu.
2. Tạo request yêu cầu trả về việc, hạn và trạng thái từ câu “Mai gửi báo cáo thứ Năm”. Lưu prompt và nội dung trả về. Kiểm tra ba trường với ghi chú gốc.
3. Tạo bảng eval gồm đầu vào, kết quả mong đợi, kết quả thực tế, pass/fail và loại lỗi.

## Failure case

Chạy ca “Mai sẽ gửi báo cáo” và yêu cầu để hạn trống. Tự thêm một mẫu response sai định dạng để thử bộ kiểm đầu ra hoặc checklist. Ghi riêng lỗi API, lỗi schema và lỗi nội dung.

## Bằng chứng hoàn thành

Lưu prompt, mã hoặc request đã bỏ secret, mô tả lỗi đã loại thông tin nhạy cảm và bảng kết quả ba ca. Bài đạt khi ca đủ dữ kiện có đúng hạn, ca thiếu dữ kiện giữ hạn trống và ca sai định dạng bị phát hiện.

Nguồn thao tác API: [OpenAI API — Developer quickstart](https://developers.openai.com/api/docs/quickstart) và [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering). Trạng thái bao phủ khóa xem tại [Roadmap OpenAI](../ROADMAP.md#openai-api).
