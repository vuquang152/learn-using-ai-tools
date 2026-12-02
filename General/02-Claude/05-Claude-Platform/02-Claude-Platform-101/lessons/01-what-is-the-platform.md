# Bài 01 — Claude Platform là gì?

Claude Platform cung cấp các khối để tích hợp Claude vào sản phẩm. Có thể nhìn theo ba lớp: khối xây dựng như Messages API và tool use, hạ tầng để vận hành, và lớp kiểm soát như eval, log cùng giới hạn sử dụng. Ứng dụng của bạn quyết định đưa dữ liệu nào vào và đánh giá đầu ra ra sao.

**Ví dụ.** Nút “gợi ý nhãn” lấy nội dung ticket, gọi Messages API rồi đưa kết quả cho điều phối viên xem. Hệ thống không cần cho model tự chọn công cụ chỉ để trả một nhãn.

## Cách hoạt động

Messages API phù hợp khi ứng dụng thực hiện một phép biến đổi có đầu vào và kết quả rõ. Workflow điều phối các bước do người phát triển thiết kế. Agent phù hợp khi cần chọn bước dựa trên quan sát, nhưng mỗi lượt gọi, tool và phép kiểm đều ảnh hưởng chi phí và độ trễ.

## Cách dùng hiệu quả

Bắt đầu bằng một request và bộ kiểm đầu ra. Nếu nhiệm vụ có vài bước cố định, tách chúng để dễ quan sát lỗi. Chỉ đưa quyền chọn tool cho model khi quy tắc cố định không đủ. Đặt eval, log và giới hạn tài nguyên cạnh luồng chính thay vì thêm sau.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Đọc [ba ticket mẫu](../practice/README.md). Vẽ chuỗi input → request → kiểm kết quả → bản nháp.
2. Đặt Messages API, hàng chờ và bộ eval vào ba lớp tương ứng. Viết một tiêu chí cho dữ liệu thiếu và một trường chỉ dùng để ghi log, chẳng hạn ID ticket.
3. So ba thiết kế: một request, workflow cố định, agent chọn công cụ. Chọn cách phù hợp với bài phân loại hiện tại và nêu khi nào cần đổi.

### Cách đối chiếu

Có sơ đồ trong đó một request đủ cho ticket đơn giản, và ứng dụng kiểm enum trước khi nhận kết quả. Ca T-03 cần làm rõ.

</details>

[Bài 1 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/what-is-the-claude-platform) · [Mục lục](../README.md)
