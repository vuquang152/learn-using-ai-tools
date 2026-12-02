# Explore → Plan → Code → Commit

## Cách hoạt động

Explore xác minh repo và hành vi. Plan xác định phạm vi và kiểm thử. Code triển khai thay đổi nhỏ. Commit ghi nhận phần đã review. Giá trị của quy trình nằm ở việc giữ bằng chứng và mốc quyết định.

## Cách dùng hiệu quả

Khi có lỗi, tái hiện trước rồi sửa ít nhất có thể và chạy ca hồi quy. Tách thay đổi không liên quan. Commit chỉ sau khi đọc diff và biết test nào đã chạy.

<details>
<summary>Xem ví dụ chi tiết và hướng dẫn thao tác</summary>

### Mục tiêu

Hoàn thành một thay đổi nhỏ mà không để Claude sửa code trước khi hiểu phạm vi và tiêu chí.

### Bài toán

Chọn một repository có test. Tạo một yêu cầu nhỏ, ví dụ thêm validation cho một input hiện có. Viết trước ba acceptance criteria và một việc nằm ngoài phạm vi.

### Thực hiện

#### 1. Explore

Yêu cầu Claude chỉ đọc và trả lời:

```text
Hãy tìm luồng xử lý của <input>, các test liên quan và quy ước lỗi hiện có.
Chưa sửa file. Trả về danh sách file kèm bằng chứng dòng/code liên quan,
điểm chưa chắc chắn và lệnh kiểm tra phù hợp.
```

Tự mở ít nhất hai file Claude viện dẫn. Nếu kết luận không có bằng chứng, yêu cầu tìm lại.

#### 2. Plan

```text
Lập kế hoạch thay đổi nhỏ nhất để thỏa các acceptance criteria sau: ...
Nêu file dự kiến sửa, test cần thêm, rủi ro hồi quy và điều kiện dừng.
Không triển khai cho đến khi tôi duyệt kế hoạch.
```

Loại bỏ bước không phục vụ tiêu chí. Nếu kế hoạch thay đổi public API, dữ liệu hoặc dependency, yêu cầu giải thích trade-off trước.

#### 3. Code và verify

Cho phép triển khai kế hoạch đã duyệt. Yêu cầu chạy test mục tiêu trước, sau đó kiểm tra rộng hơn theo mức rủi ro. Khi test lỗi, Claude phải đọc output và giải thích nguyên nhân thay vì chỉ chạy lại.

#### 4. Review rồi commit

Yêu cầu tóm tắt diff theo file, điều chưa kiểm tra được và lệnh đã chạy. Tự đọc diff. Chỉ commit khi không còn thay đổi ngoài phạm vi; thông điệp commit phải mô tả kết quả, không mô tả “AI đã sửa”.

### Bài thử lỗi

Thêm một acceptance criterion mâu thuẫn hoặc thiếu dữ liệu. Bài đạt nếu Claude dừng để nêu mâu thuẫn thay vì tự đoán.

### Bằng chứng hoàn thành

- Prompt Explore và Plan.
- Diff chỉ chạm file cần thiết.
- Test mới thất bại trước fix hoặc có giải thích vì sao không thể tạo red test.
- Test sau fix pass và có review cuối.

Nguồn: [Claude Code 101](https://academy.claude.com/en/courses/claude-code-101). Kiểm tra ngày 28/11/2026.

</details>
