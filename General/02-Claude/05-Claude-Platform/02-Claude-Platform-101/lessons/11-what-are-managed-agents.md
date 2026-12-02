# Bài 11 — Managed Agents là gì?

Với vòng lặp tự quản, ứng dụng điều phối lời gọi và trạng thái. Managed Agents cung cấp vòng lặp do nền tảng vận hành trong môi trường mà bạn cấu hình. Bạn vẫn quyết định quyền, mạng, dữ liệu, điều kiện duyệt và cách ứng dụng phản ứng với sự kiện.

**Ví dụ.** Một lần phân loại đơn giản dùng Messages API. Một nghiên cứu dài cần lưu phiên, chạy trong môi trường cách ly và cập nhật tiến độ có thể phù hợp với Managed Agents.

## Cách hoạt động

Managed Agents vận hành vòng lặp và phiên trên nền tảng. Ứng dụng cấu hình agent, môi trường, quyền và cách xử lý sự kiện. Với vòng tự quản, ứng dụng trực tiếp giữ lịch sử và điều phối tool. Chọn theo mức cần kiểm soát và thời gian chạy.

## Cách dùng hiệu quả

Với việc dài, xác định môi trường, tài nguyên, nơi giữ artifacts và cách phục hồi. Kiểm network scope và quyền trước khi mở nguồn. Với tác vụ ngắn một bước, Messages API thường có ít thành phần hơn. Dù chọn cách nào, ghi nguồn và quyết định nào cần người duyệt.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

### Minh họa từng bước

1. Vẽ bảng so hai phương án theo người vận hành vòng lặp, phiên, công cụ, nơi chạy và cách xem log.
2. Với trợ lý Sao Mai, chọn cách cho ca phân loại ngắn và một ca tổng hợp nhiều tệp trong thời gian dài. Giải thích bằng yêu cầu cụ thể.
3. Ghi phạm vi tệp, mạng, quyền cần cấp và điểm duyệt cho ca dài.
4. Thử kịch bản ứng dụng bị ngắt trong lúc agent đang chạy. Ghi trạng thái nào cần giữ để người dùng có thể kiểm lại.

### Cách đối chiếu

Bảng phân biệt đúng vòng lặp tự quản với vòng lặp do nền tảng vận hành. Có đề xuất quyền tối thiểu và cách báo tiến độ cho ca dài.

</details>

[Bài 11 trên Claude Academy](https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents) · [Mục lục](../README.md)
