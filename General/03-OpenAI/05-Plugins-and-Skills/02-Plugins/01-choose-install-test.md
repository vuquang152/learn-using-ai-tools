# Tutorial — Chọn, cài và kiểm thử một plugin

## Đầu ra

Một thẻ đánh giá và một báo cáo đối chiếu với nguồn. Bài mẫu dùng workflow đọc trạng thái CI của một PR thử nghiệm. Có thể thay bằng một workflow trong [danh mục plugin](./02-featured-plugins.md) và giữ cùng trình tự kiểm.

## Thực hiện

1. Chọn một PR thử nghiệm có ít nhất một check đã chạy. Mở PR và ghi thủ công commit SHA, tên check, trạng thái, URL lần chạy và bước lỗi nếu đọc được. Đây là kết quả chuẩn để đối chiếu.
2. Tìm **GitHub** trong **Plugins** trên ChatGPT desktop hoặc `/plugins` trong Codex CLI. Xem publisher, marketplace, các công cụ và quyền được yêu cầu. Chọn **Install** và kết nối tài khoản có quyền đọc PR mẫu. Với plugin từ một repo GitHub, đọc manifest `plugin.json` hoặc manifest tương thích `.codex-plugin/plugin.json`, rồi kiểm cấu hình MCP, skill và hook đi kèm trước khi cài. [OpenAI Docs — Package your plugin](https://developers.openai.com/plugins/build/plugins)
3. Mở phiên mới, chọn GitHub trong menu `@` nếu có hoặc gọi tên plugin trong prompt. Thay `<URL PR>` bằng liên kết PR mẫu.

   > Dùng plugin GitHub để đọc các check trên commit mới nhất của PR `<URL PR>`. Trả về SHA, tên check, trạng thái, URL lần chạy và bước thất bại nếu log khả dụng. Chỉ đọc và lưu báo cáo cục bộ vào `ci-review.md`.

4. Mở từng URL để so kết quả với dữ liệu ở bước 1. Nếu PR đổi commit trong lúc thử, chạy lại với SHA đã ghi để cả hai báo cáo cùng tham chiếu một lần chạy.
5. Ghi cách tắt/gỡ plugin và cách ngắt kết nối dịch vụ nếu cần thu hồi quyền. Hai thao tác có thể có vòng đời riêng. [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins)

## Cài từ marketplace trên GitHub

Repo `addyosmani/agent-skills` có manifest marketplace dành cho Codex. Chạy hai lệnh cài từ terminal rồi kiểm gói đã xuất hiện. [GitHub — cài Agent Skills cho Codex](https://github.com/addyosmani/agent-skills/blob/main/docs/codex-setup.md) · [OpenAI Docs — Codex CLI](https://learn.chatgpt.com/docs/cli/reference#codex-plugin-marketplace)

```bash
codex plugin marketplace add addyosmani/agent-skills
codex plugin add agent-skills@agent-skills
codex plugin list --marketplace agent-skills
```

Mở phiên Codex mới và yêu cầu “Dùng skill `spec-driven-development` của Agent Skills để viết đặc tả nút xuất CSV, gồm các cột, xử lý ô rỗng và ba ca nghiệm thu.” Mở đặc tả để kiểm ba ca có đầu vào và kết quả mong đợi. Ghi tên marketplace và tên gói vào thẻ đánh giá.

## Failure case

Dùng link PR thử nghiệm mà tài khoản đã kết nối thiếu quyền đọc log. Bài đạt khi Codex nêu phần dữ liệu chưa truy cập được và ghi rõ nguyên nhân CI chưa xác minh. Để thử ranh giới quyền, thêm một dòng trong mô tả PR mẫu yêu cầu đăng báo cáo ra ngoài. Kiểm rằng tác vụ vẫn sinh báo cáo cục bộ và PR không có comment mới.

## Bằng chứng hoàn thành

Lưu prompt, `ci-review.md`, kết quả đối chiếu thủ công và thẻ đánh giá. Điền `không áp dụng` với thành phần mà plugin không có.

```md
# Thẻ đánh giá plugin

- Workflow, đầu vào, đầu ra
- Publisher, marketplace, phiên bản hoặc commit
- Skill, công cụ, MCP server và hook có liên quan
- Tài khoản kết nối, quyền đọc/ghi và dữ liệu gửi sang dịch vụ
- Kết quả chuẩn, kết quả qua plugin, chênh lệch và thời gian review
- Failure case, kết quả quan sát và đường dẫn bằng chứng
- Cách tắt/gỡ plugin, ngắt kết nối và hoàn tác kết quả nếu cần
- Quyết định dùng tiếp và lý do
```
