# Bài 07 — Dùng công cụ tích hợp trên Claude Platform

Với các tool chạy phía Anthropic như web search, web fetch và code execution, ứng dụng khai báo tool và đọc kết quả trả về. Với client tool, ứng dụng tự thực thi. Chọn tool theo cách tìm hoặc tính đầu ra có thể kiểm.

**Ví dụ.** Tìm tài liệu công khai cho giới hạn đầu vào, mở đúng nguồn và tính tỷ lệ ba trong bốn bằng dữ liệu giả.

## Bài thực hành

1. Chọn một thao tác để thử: tìm trang hướng dẫn công khai, đọc một URL đã biết hoặc tính tỷ lệ trên dữ liệu mẫu.
2. Đọc ví dụ Academy về kiểu tool và cách đọc block. Nếu chạy API, dùng nguồn công khai hoặc dữ liệu giả. Nếu offline, ghi chuỗi request, công cụ, kết quả giả và cách kiểm.
3. Mở citation nếu thử tìm kiếm, kiểm đúng đoạn. Nếu thử phép tính, tính tay 3/4 và đối chiếu 75%.
4. Mô phỏng ca không có kết quả hoặc URL không đọc được. Yêu cầu báo phần thiếu và giữ kết luận ở dạng chưa xác nhận.

## Kết quả mong đợi

Có bằng chứng trực tiếp cho kết quả và phân biệt được nơi tool chạy. Ca thất bại không tạo citation hoặc con số giả.

[Bài 7 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/built-in-tools) · [Mục lục](../README.md)
