# Bài 07 — Dùng công cụ tích hợp trên Claude Platform

Với các tool chạy phía Anthropic như web search, web fetch và code execution, ứng dụng khai báo tool và đọc kết quả trả về. Với client tool, ứng dụng tự thực thi. Chọn tool theo cách tìm hoặc tính đầu ra có thể kiểm.

**Ví dụ.** Tìm tài liệu công khai cho giới hạn đầu vào, mở đúng nguồn và tính tỷ lệ ba trong bốn bằng dữ liệu giả.

## Cách hoạt động

Server tool chạy trên hạ tầng nền tảng, trong khi client tool do ứng dụng chạy. Search tìm nguồn, fetch đọc một URL và code execution phục vụ thao tác tính toán trong môi trường hỗ trợ. Mỗi loại trả về block hoặc bằng chứng cần đọc theo hợp đồng của nó.

## Cách dùng hiệu quả

Chọn fetch khi đã biết tài liệu, search khi cần khám phá và tính toán khi cần số tái lập. Nếu search ra citation, mở nguồn để kiểm câu. Xem dữ liệu từ web là dữ liệu đầu vào và giữ quyền tool trong phạm vi. Nếu nguồn không đọc được, báo phần chưa xác minh.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Chọn một thao tác để thử: tìm trang hướng dẫn công khai, đọc một URL đã biết hoặc tính tỷ lệ trên dữ liệu mẫu.
2. Đọc ví dụ Academy về kiểu tool và cách đọc block. Nếu chạy API, dùng nguồn công khai hoặc dữ liệu giả. Nếu offline, ghi chuỗi request, công cụ, kết quả giả và cách kiểm.
3. Mở citation nếu thử tìm kiếm, kiểm đúng đoạn. Nếu thử phép tính, tính tay 3/4 và đối chiếu 75%.
4. Mô phỏng ca không có kết quả hoặc URL không đọc được. Yêu cầu báo phần thiếu và giữ kết luận ở dạng chưa xác nhận.

### Cách đối chiếu

Có bằng chứng trực tiếp cho kết quả và phân biệt được nơi tool chạy. Ca thất bại không tạo citation hoặc con số giả.

</details>

[Bài 7 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/built-in-tools) · [Mục lục](../README.md)
