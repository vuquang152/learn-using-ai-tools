# Skill đi kèm plugin và nguồn GitHub

Tên từng mục là skill hoặc thao tác cụ thể. Tên in đậm ở bước cài là gói cần tìm trong **Plugins** trên desktop hoặc `/plugins` trong Codex CLI. Mở phiên mới sau khi cài. Chọn skill đã hiện trong danh sách của Codex hoặc nêu tên skill và plugin ngay trong prompt nếu selector dùng tên khác. Khả dụng tùy môi trường, tài khoản và marketplace. [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins) · [OpenAI Docs — Build skills](https://learn.chatgpt.com/docs/build-skills)

## Cài từ terminal hoặc từ bộ chọn

Các lệnh bên dưới dùng terminal ngoài phiên chat. Kiểm plugin thực sự khả dụng với tài khoản bằng catalog của Codex, rồi chọn đúng `name` và `marketplaceName` trong kết quả. Các ví dụ `@openai-curated` dùng ID trong manifest công khai. Office/PDF dùng `@openai-primary-runtime` khi marketplace runtime hiển thị mục tương ứng. Nếu mục đã cài, kiểm nó đang bật trong **Installed**. [OpenAI Docs — Codex CLI](https://learn.chatgpt.com/docs/cli/reference#codex-plugin) · [Manifest OpenAI](https://github.com/openai/plugins/blob/main/.agents/plugins/marketplace.json)

```bash
codex plugin list --available --json
codex plugin list --json
```

Trong desktop hoặc `/plugins`, mở mục tương ứng và chọn **Install** nếu có. Sau khi cài, hoàn tất **Connect** khi được yêu cầu, mở phiên Codex mới rồi kiểm lại skill bằng `/skills` hoặc chọn plugin từ ô nhập. Khi ID chỉ xuất hiện dưới marketplace khác, dùng ID và marketplace mà phiên của bạn trả về. [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins)

Nếu không thấy plugin, kiểm marketplace, kiểu đăng nhập và chính sách workspace. Với plugin phát hành ở marketplace riêng, thêm nguồn trước theo [bài cài marketplace từ GitHub](./01-choose-install-test.md#cài-từ-marketplace-trên-github). Sau khi thấy plugin trong danh sách đã cài, vẫn cần hoàn tất kết nối riêng của dịch vụ nếu prompt yêu cầu truy cập tài khoản.

## Excel, Word và PDF

Các skill trong nhóm này thuộc runtime của OpenAI. Tìm gói theo tên hoặc kiểm mục **Installed** nếu runtime đã cung cấp sẵn. Với tệp cục bộ, mở đầu ra bằng viewer trên desktop hoặc ứng dụng tương thích để rà. [OpenAI Docs — Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [OpenAI Docs — Work with files](https://learn.chatgpt.com/docs/artifacts-viewer)

### `Spreadsheets` — Công thức và biểu đồ trong workbook Excel

- **Cài và gọi** — Mở **Spreadsheets**. Chọn skill `Spreadsheets` nếu hiện trong selector, hoặc yêu cầu dùng skill Spreadsheets để xuất `.xlsx`.
- **Lệnh CLI** — Nếu thấy mục tương ứng trong runtime và gói chưa cài, chạy `codex plugin add spreadsheets@openai-primary-runtime`.
- **Prompt** — “Dùng skill Spreadsheets đọc `sales.csv`, tạo `sales-review.xlsx` có sheet dữ liệu gốc, sheet tổng doanh thu theo tháng dùng công thức và biểu đồ. Giữ số tiền ở dạng số và ghi rõ dòng nào thiếu ngày.”
- **Kiểm kết quả** — Mở file trong Excel. Tính tay tổng một tháng, xem formula bar và sửa một giá trị nguồn trên bản sao để kiểm công thức và biểu đồ cập nhật. Đối chiếu số dòng bị loại.

### `excel-live-control` — Kiểm đúng ô trong workbook đang mở

- **Cài và gọi** — Skill thuộc **Spreadsheets**. Trong Excel, mở **Home → Add-ins**, tìm và thêm **ChatGPT**. Đăng nhập cùng tài khoản và workspace với Codex. Giữ workbook và ngăn add-in mở, sau đó chuyển sang Codex trong ChatGPT desktop và gọi `@Microsoft Excel`. [Hướng dẫn kết nối Excel với Codex](https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets)
- **Lệnh CLI** — Nếu cần cài gói Spreadsheets trước khi kết nối Excel và mục khả dụng trong runtime, chạy `codex plugin add spreadsheets@openai-primary-runtime`. Sau đó hoàn thành bước add-in trong Excel ở trên.
- **Prompt** — “Trong workbook Excel đang mở, kiểm `Summary!D2:D12` và liệt kê ô nào dùng công thức khác mẫu của cột. Chỉ đọc. Ghi tên sheet, địa chỉ ô và công thức gốc.”
- **Kiểm kết quả** — Xác nhận đúng workbook, rồi so từng địa chỉ với formula bar. Nếu Codex không thấy workbook, kiểm mục **Allow Codex control** trong menu `•••` của add-in hoặc lấy bản sao `.xlsx` để dùng skill Spreadsheets.

### `documents` — Sửa DOCX có theo dõi thay đổi và kiểm bố cục

- **Cài và gọi** — Mở **Documents**. Chọn `documents` nếu hiện trong selector hoặc yêu cầu dùng skill documents với file Word nguồn.
- **Lệnh CLI** — Nếu thấy mục tương ứng trong runtime và gói chưa cài, chạy `codex plugin add documents@openai-primary-runtime`.
- **Prompt** — “Dùng skill documents để cập nhật ba deadline trong `handover.docx` theo ghi chú đã duyệt. Ghi các chỉnh sửa dưới dạng tracked changes, giữ style heading và xuất `handover-review.docx`. Render bản mới để kiểm ngắt trang.”
- **Kiểm kết quả** — Mở **Review → All Markup** trong Word để kiểm ba chỉnh sửa. Xem bản render để phát hiện hàng bị ngắt, tiêu đề nằm lẻ hoặc bảng tràn lề. Đối chiếu từng deadline với ghi chú nguồn.

### `pdf` — Đọc theo trang và kiểm bản PDF đã chỉnh

- **Cài và gọi** — Mở **PDF** nếu có trong runtime. Chọn `pdf` hoặc gọi skill PDF bằng tên, chỉ định trang và vùng cần sửa.
- **Lệnh CLI** — Nếu thấy mục tương ứng trong runtime và gói chưa cài, chạy `codex plugin add pdf@openai-primary-runtime`.
- **Prompt** — “Dùng skill PDF lấy tổng tiền ở trang 2 của `invoice-sample.pdf`, ghi lại nguồn theo trang rồi tạo `invoice-notes.pdf` chứa bảng đối chiếu. Render để kiểm dấu tiếng Việt và phần mép trang.”
- **Kiểm kết quả** — So số tiền, đơn vị và trang nguồn bằng mắt. Mở PDF đầu ra để kiểm font, cắt mép và khả năng chọn chữ. Với PDF scan, đánh dấu giá trị OCR chưa chắc để người đọc kiểm tay.

## Figma, tạo ảnh và chỉnh ảnh

### `figma-implement-design` — Từ frame sang component

- **Cài và gọi** — Mở **Figma**, kết nối tài khoản có quyền xem frame rồi gọi `figma-implement-design` trong repo frontend. [GitHub — skill Figma](https://github.com/openai/plugins/tree/main/plugins/figma/skills/figma-implement-design)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add figma@openai-curated`.
- **Prompt** — “Dùng `figma-implement-design` triển khai frame `<link Figma>` thành component EmptyState. Dùng Button và design tokens hiện có. Chụp kết quả ở đúng viewport của frame.”
- **Kiểm kết quả** — So ảnh chụp với frame về khoảng cách, font, trạng thái và token. Đối chiếu diff để thấy component dùng lại đúng thành phần. Nếu thiếu quyền, ghi rõ frame chưa đọc được.

### `figma-code-connect` — Ánh xạ component thiết kế với mã nguồn

- **Cài và gọi** — Mở **Figma** và kết nối Figma MCP. Bài này cần component đã publish trong team library, URL có `node-id` và quyền dùng Code Connect theo gói Figma. Chọn hoặc nêu tên `figma-code-connect` trong Codex. [GitHub — skill Code Connect](https://github.com/openai/plugins/blob/main/plugins/figma/skills/figma-code-connect/SKILL.md)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add figma@openai-curated`.
- **Prompt** — “Dùng `figma-code-connect` tạo `Button.figma.ts` để nối component tại `<URL Figma có node-id>` với Button trong repo. Map kích thước, trạng thái disabled và label. Dừng ở diff để mình duyệt.”
- **Kiểm kết quả** — So node đích, import, variant và giá trị prop với component thật. Kiểm một cấu hình mẫu cho từng trạng thái. Nếu component chưa publish, ghi lại điều kiện còn thiếu để chuẩn bị lần thử sau.

### `adobe-create-mockups` — Tạo ảnh mockup từ asset

- **Cài và gọi** — Mở **Adobe**, đăng nhập khi được yêu cầu và gọi `adobe-create-mockups`. Workflow này dùng Adobe Firefly. [GitHub — skill tạo mockup](https://github.com/openai/plugins/blob/main/plugins/adobe/skills/adobe-create-mockups/SKILL.md)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add adobe@openai-curated`.
- **Prompt** — “Dùng `adobe-create-mockups` ghép ảnh chai mẫu vào một cảnh bàn gỗ có ánh sáng cửa sổ. Tạo hai phương án ảnh sản phẩm vuông và giữ nhãn chai dễ đọc.”
- **Kiểm kết quả** — So nhãn, tỉ lệ và màu sản phẩm với asset gốc. Mở ảnh đầu ra ở 100% để xem chữ, mép vật thể và bóng đổ. Với workflow dùng ImageGen của OpenAI, xem nhánh [Skills](../01-Skills/README.md).

### `adobe-batch-edit-photos` — Chỉnh đồng nhất cả bộ ảnh

- **Cài và gọi** — Mở **Adobe**, đăng nhập Creative Cloud và gọi `adobe-batch-edit-photos` với các ảnh mẫu. [GitHub — skill chỉnh ảnh hàng loạt](https://github.com/openai/plugins/tree/main/plugins/adobe/skills/adobe-batch-edit-photos)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add adobe@openai-curated`.
- **Prompt** — “Dùng `adobe-batch-edit-photos` chuẩn hóa ba ảnh sản phẩm mẫu sang tỉ lệ 1:1, cân ánh sáng tương đồng và trả các bản sao để review. Giữ màu nhận diện của từng sản phẩm.”
- **Kiểm kết quả** — Kiểm đủ ba ảnh, đúng tỉ lệ, crop không cắt vật thể và các bản gốc vẫn mở được. So màu nhận diện và mức chi tiết vùng sáng trước/sau.

### `canva-edit-design` — Cập nhật thiết kế còn chỉnh được

- **Cài và gọi** — Mở **Canva**, kết nối tài khoản có quyền sửa bản sao thiết kế. Chọn `@Canva` nếu có và yêu cầu workflow `canva-edit-design`. [GitHub — skill sửa thiết kế](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-edit-design)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add canva@openai-curated`.
- **Prompt** — “Dùng `canva-edit-design` trên bản sao poster `<URL>`. Đổi nội dung headline và chữ trên nút đăng ký hiện có. Hiện bản xem trước để mình duyệt trước khi lưu.”
- **Kiểm kết quả** — So bản xem trước với nội dung mẫu và kiểm chữ Việt không tràn bố cục. Sau khi duyệt lưu, mở link mà skill trả về, thử chọn layer chữ trong Canva và xác nhận đúng bản sao đã được sửa.

## Tạo video, cắt video và thêm phụ đề

### `hyperframes` — Tạo MP4 từ composition HTML

- **Cài và gọi** — Tìm **HyperFrames by HeyGen**, rồi dùng `$hyperframes` trong thư mục thử nghiệm. Kiểm Node.js và FFmpeg bằng `npx hyperframes doctor` theo tài liệu dự án. [GitHub — gói Codex](https://github.com/openai/plugins/tree/main/plugins/hyperframes) · [GitHub — hướng dẫn Codex upstream](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/with-codex.mdx)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add hyperframes@openai-curated`.
- **Prompt** — “Dùng `$hyperframes` dựng intro 12 giây, 16:9, từ logo và ba ảnh chụp màn hình đính kèm. Tạo source HTML/CSS có thể sửa, preview và xuất `intro.mp4`.”
- **Kiểm kết quả** — Chạy lint/preview theo CLI, mở MP4 kiểm tỉ lệ và thời lượng, xem đủ ba cảnh, kiểm frame đầu/cuối và chữ Việt. Lưu source cùng bản render.

### `remotion-captions` — Chỉnh phụ đề theo timestamp trong video React

- **Cài và gọi** — Mở **Remotion** rồi yêu cầu skill `remotion-captions` trong một project Remotion có sẵn. Với dự án doanh nghiệp, kiểm điều khoản của runtime Remotion. [GitHub — skill phụ đề](https://github.com/openai/plugins/tree/main/plugins/remotion/skills/remotion-captions) · [GitHub — Remotion](https://github.com/remotion-dev/remotion#license)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add remotion@openai-curated`.
- **Prompt** — “Dùng `remotion-captions` thêm phụ đề tiếng Việt từ `demo.srt` vào composition đang có. Giữ bố cục trong safe area 9:16 và render một đoạn 15 giây để duyệt.”
- **Kiểm kết quả** — So câu đầu, một câu giữa và câu cuối với timestamp nguồn. Kiểm chữ không chồng nhau và cửa sổ preview khớp đoạn đã render.

### `adobe-edit-quick-cut` — Rút gọn footage thành clip điểm nhấn

- **Cài và gọi** — Mở **Adobe** rồi gọi `adobe-edit-quick-cut` với một video mẫu có thể tải lên Creative Cloud. [GitHub — skill cắt nhanh](https://github.com/openai/plugins/tree/main/plugins/adobe/skills/adobe-edit-quick-cut)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add adobe@openai-curated`.
- **Prompt** — “Dùng `adobe-edit-quick-cut` rút demo 90 giây thành các bản highlights khoảng 30 giây. Giữ phần giới thiệu sản phẩm và cảnh thao tác chính. Cho mình xem các phương án để chọn.”
- **Kiểm kết quả** — Phát toàn bộ phương án được chọn và kiểm thời lượng thực tế, mạch nội dung, tiếng ở điểm cắt và cảnh quan trọng còn xuất hiện. Phát lại video nguồn để đối chiếu những đoạn bị lược.

## Software engineering

### `systematic-debugging` — Tìm nguyên nhân lỗi có bằng chứng

- **Cài và gọi** — Tìm **Superpowers** trong **Plugins** hoặc `/plugins`, cài, mở phiên mới và chọn `systematic-debugging`. [GitHub — cài Superpowers cho Codex](https://github.com/obra/superpowers#codex-cli) · [GitHub — skill debugging](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add superpowers@openai-curated`.
- **Prompt** — “Dùng Superpowers với `systematic-debugging` để tìm vì sao nút Lưu gửi hai request sau một lần bấm. Tái hiện, chỉ nguồn phát sinh request lặp và đưa bằng chứng trước khi đề xuất sửa.”
- **Kiểm kết quả** — Kiểm log/network trace đúng hai request cho cùng thao tác và đối chiếu event handler được dẫn. Lưu bước tái hiện cùng báo cáo nguyên nhân.

### Triage check và log CI — Thao tác của plugin GitHub

- **Cài và gọi** — Mở **GitHub**, kết nối tài khoản được phép đọc repo rồi chọn GitHub qua `@` nếu có. Đây là thao tác đọc thông tin qua connector. [GitHub — gói plugin](https://github.com/openai/plugins/tree/main/plugins/github)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add github@openai-curated`.
- **Prompt** — “Dùng plugin GitHub kiểm PR `<URL>`. Ghi SHA mới nhất, check fail, dòng lỗi liên quan nếu đọc được và link tới run CI. Chỉ trả báo cáo.”
- **Kiểm kết quả** — So tên check, SHA, trạng thái và bước báo lỗi trên trang run. Ghi rõ log chưa truy cập được nếu quyền kết nối chỉ cho thấy trạng thái.

### `upgrading-expo` — Lên kế hoạch nâng Expo SDK

- **Cài và gọi** — Mở **Expo**, bắt đầu phiên mới trong một repo Expo thử nghiệm rồi gọi `upgrading-expo`. [GitHub — skill nâng Expo](https://github.com/openai/plugins/tree/main/plugins/expo/skills/upgrading-expo)
- **Lệnh CLI** — Nếu catalog của bạn có mục này trong OpenAI Curated, chạy `codex plugin add expo@openai-curated`.
- **Prompt** — “Dùng `upgrading-expo` đọc `package.json` và lockfile rồi lập kế hoạch nâng Expo SDK lên bản kế tiếp. Liệt kê package cần đổi và bước kiểm trên thiết bị hoặc simulator. Dừng ở kế hoạch để mình duyệt.”
- **Kiểm kết quả** — Đối chiếu phiên bản hiện tại, phiên bản đích và dependency trong lockfile. Thử thiếu lockfile để kiểm rằng báo cáo ghi riêng phiên bản khai báo và phiên bản thực tế chưa xác minh.

## Nguồn GitHub để theo dõi

Số sao làm tròn ở cấp repository tại ngày 02/12/2026. Danh mục chọn theo khả năng áp dụng trong Codex và có nguồn để kiểm lại cách cài.

| Repository | Sao | Nội dung nên xem |
| --- | ---: | --- |
| [openai/plugins](https://github.com/openai/plugins) | ~8.500 | [Marketplace manifest](https://github.com/openai/plugins/blob/main/.agents/plugins/marketplace.json) và thư mục plugin để đọc cấu hình, skill đi kèm và nguồn kết nối |
| [obra/superpowers](https://github.com/obra/superpowers) | ~331.000 | [Bản phát hành](https://github.com/obra/superpowers/releases) và workflow debug, lên kế hoạch, kiểm kết quả |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | ~94.500 | [Bản phát hành](https://github.com/heygen-com/hyperframes/releases) và nguồn skill dựng video HTML |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | ~77.200 | [Bản phát hành](https://github.com/remotion-dev/remotion/releases), trình render và ví dụ composition React |

Thực hành theo [tutorial cài và kiểm thử](./01-choose-install-test.md) với một workflow. Lưu đầu vào, prompt, phiên bản gói, artifact, kết quả đối chiếu và một ca dữ liệu thiếu hoặc quyền đọc bị giới hạn.
