# Skills tiêu biểu cho Codex

Bắt đầu với **Understand Anything** nếu cần làm quen với codebase. Các mục còn lại hướng dẫn một việc cụ thể, từ rà công thức Excel đến chỉnh ảnh hàng loạt và dựng clip có phụ đề.

Trong Codex CLI, mở `/skills` hoặc gõ `$` rồi chọn mục xuất hiện. Với skill đi kèm plugin, cài plugin trong **Plugins** trên desktop hoặc `/plugins` trong CLI nếu có, thiết lập kết nối được yêu cầu rồi mở phiên mới. Chọn theo tên hiển thị nếu giao diện thêm tiền tố của plugin. [OpenAI Docs — Build skills](https://learn.chatgpt.com/docs/build-skills) · [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins)

Chạy lệnh `npx skills add` trong terminal ở gốc repo muốn dùng skill. Máy cần Node.js, npm và Git. Mặc định công cụ cài theo dự án. Có thể kiểm danh sách nguồn bằng `npx skills add anthropics/skills --list` trước khi chọn. Sau khi cài, mở phiên Codex mới trong cùng repo. Với bản chép thủ công, kiểm đường dẫn `.agents/skills/<tên-skill>/SKILL.md` và giữ kèm các thư mục tài nguyên của skill. [CLI của Skills](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

## Khám phá và làm việc với code

### Understand Anything · `understand`, `understand-chat` và `understand-diff`

- **Cài và gọi** — Trên macOS/Linux, dùng installer của repo như dưới đây. Trên Windows, dùng PowerShell installer trong README. Installer đăng ký các skill theo phạm vi người dùng trong `~/.agents/skills/`. Mở lại Codex tại repo cần đọc và xác nhận `understand` trong `/skills`. [Hướng dẫn cài cho Codex](https://github.com/Egonex-AI/Understand-Anything#-multi-platform-installation)

  ```bash
  curl -fsSLo install-understand-anything.sh https://raw.githubusercontent.com/Egonex-AI/Understand-Anything/main/install.sh
  # Đọc script tải về trước khi chạy dòng sau.
  bash install-understand-anything.sh codex
  ```

  Hoặc trong PowerShell trên Windows. [Installer PowerShell](https://github.com/Egonex-AI/Understand-Anything/blob/main/install.ps1)

  ```powershell
  Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/Egonex-AI/Understand-Anything/main/install.ps1' -OutFile '.\install-understand-anything.ps1'
  # Đọc script tải về trước khi chạy dòng sau.
  .\install-understand-anything.ps1 codex
  ```

- **Prompt** — Gửi `$understand src/orders`, thay bằng đường dẫn module thật. Sau đó gửi `$understand-chat Lần luồng tạo đơn hàng từ HTTP handler đến chỗ ghi database. Với mỗi bước ghi file, tên hàm và lời gọi dẫn sang bước tiếp theo.` Với một diff sẵn có, dùng `$understand-diff` để hỏi module chịu ảnh hưởng. Dùng `$understand-dashboard` khi muốn đọc đồ thị tương tác.
- **Kiểm kết quả** — Mở `.ua/knowledge-graph.json` hoặc file tương ứng trong thư mục dữ liệu cũ `.understand-anything/`. Đối chiếu ba điểm nối handler → service → lớp dữ liệu với code thật. Đổi tên một hàm trên nhánh thử nghiệm rồi hỏi lại trước và sau khi chạy lại `$understand` cùng phạm vi. Lưu bảng đối chiếu cùng thời điểm tạo đồ thị để phát hiện câu trả lời dùng tên cũ.

### Agent Skills · `spec-driven-development`

- **Cài và gọi** — Từ tag `0.6.18`, chép cả thư mục `skills/spec-driven-development/` vào `.agents/skills/` của repo rồi gọi `$spec-driven-development`. [Thư mục skill](https://github.com/addyosmani/agent-skills/tree/0.6.18/skills/spec-driven-development)

  ```bash
  npx skills add addyosmani/agent-skills@0.6.18 -a codex --skill spec-driven-development
  ```
- **Prompt** — `$spec-driven-development Soạn đặc tả xuất CSV từ bảng đơn hàng. Chốt phạm vi bộ lọc, thứ tự cột, cách xử lý bảng rỗng và tiêu chí nghiệm thu. Dừng ở bản đặc tả để mình duyệt.`
- **Kiểm kết quả** — Bản đặc tả cho biết CSV dùng tất cả dữ liệu hay chỉ các dòng đang lọc. Kiểm tiêu chí nghiệm thu cho dấu phân cách, ký tự đặc biệt và bảng rỗng.

### Agent Skills · `test-driven-development`

- **Cài và gọi** — Từ cùng tag, chép cả thư mục `skills/test-driven-development/` vào `.agents/skills/` của repo rồi gọi `$test-driven-development`. [Thư mục skill](https://github.com/addyosmani/agent-skills/tree/0.6.18/skills/test-driven-development)

  ```bash
  npx skills add addyosmani/agent-skills@0.6.18 -a codex --skill test-driven-development
  ```
- **Prompt** — `$test-driven-development Sửa lỗi giỏ hàng rỗng vẫn bị tính phí vận chuyển. Chạy test tái hiện trước khi sửa rồi chạy lại nhóm test giỏ hàng.`
- **Kiểm kết quả** — Lưu log test thất bại vì sai phí, log chạy lại thành công và diff của bản sửa.

### Agent Skills · `code-review-and-quality`

- **Cài và gọi** — Cài bản `0.6.18` từ gốc repo bằng lệnh dưới đây, rồi gọi `$code-review-and-quality`. [Hướng dẫn Agent Skills](https://github.com/addyosmani/agent-skills)

  ```bash
  npx skills add addyosmani/agent-skills@0.6.18 -a codex --skill code-review-and-quality
  ```
- **Prompt** — `$code-review-and-quality Rà diff đổi cấu trúc response của API đơn hàng so với main. Tìm thay đổi phá tương thích và test hồi quy còn thiếu. Mỗi finding cần file, dòng và điều kiện xảy ra.`
- **Kiểm kết quả** — Mở vị trí được dẫn, kiểm caller sử dụng trường đã đổi và đối chiếu bộ test hiện có trước khi chấp nhận finding.

### Vercel · `vercel-react-best-practices`

- **Cài và gọi** — Cài bằng lệnh dưới đây, rồi gọi `$vercel-react-best-practices`. [Thư mục skill](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)

  ```bash
  npx skills add vercel-labs/agent-skills -a codex --skill vercel-react-best-practices
  ```
- **Prompt** — `$vercel-react-best-practices Rà trang /orders để tìm request độc lập đang chạy tuần tự và import nặng đi vào client bundle. Dẫn vị trí và đưa cách đo trước và sau.`
- **Kiểm kết quả** — Xác minh dependency của request bằng code và Network timeline. Đối chiếu import với báo cáo bundle. Giữ nhãn giả thuyết cho phần chưa đo.

## Excel, Word và PDF

Repo `anthropics/skills` công bố các skill dưới đây theo định dạng Agent Skills. Đọc `SKILL.md` để chuẩn bị dependency cho ca thử. Nếu có skill trùng tên, chọn theo đường dẫn tại selector hoặc dùng một phiên chỉ nạp bản cần thử. [Giấy phép Apache 2.0 của XLSX](https://github.com/anthropics/skills/blob/main/skills/xlsx/LICENSE.txt) · [DOCX](https://github.com/anthropics/skills/blob/main/skills/docx/LICENSE.txt) · [PDF](https://github.com/anthropics/skills/blob/main/skills/pdf/LICENSE.txt)

### `xlsx` · Đối soát doanh thu trong Excel

- **Cài và gọi** — Chép cả thư mục `skills/xlsx/` từ GitHub vào `.agents/skills/` của repo mẫu rồi chọn `xlsx` trong `/skills`. [Mã nguồn XLSX](https://github.com/anthropics/skills/tree/main/skills/xlsx)

  ```bash
  npx skills add anthropics/skills -a codex --skill xlsx
  ```

  Ca dùng công thức cần môi trường có `openpyxl` và LibreOffice để tính lại. Kiểm với `python3 -c 'import openpyxl'` và `soffice --version` trong môi trường Codex sẽ chạy.
- **Prompt** — `$xlsx Từ orders.csv, tạo Sales.xlsx có sheet dữ liệu và sheet đối soát tổng doanh thu theo tháng dùng công thức.`
- **Kiểm kết quả** — Tính tay một tháng, mở workbook để kiểm ô công thức và thêm dòng mẫu để kiểm việc tính lại.

### `docx` · Sửa Word có theo dõi thay đổi

- **Cài và gọi** — Chép cả thư mục `skills/docx/` vào `.agents/skills/` của repo mẫu rồi chọn `docx` trong `/skills`. [Mã nguồn DOCX](https://github.com/anthropics/skills/tree/main/skills/docx)

  ```bash
  npx skills add anthropics/skills -a codex --skill docx
  ```

  Bài sửa và render dùng công cụ của workflow. Kiểm `pandoc --version`, `soffice --version` và `pdftoppm -v` nếu cần xuất ảnh preview.
- **Prompt** — `$docx Sửa phần SLA trong policy.docx theo ba góp ý. Dùng tracked changes, giữ heading và bảng. Xuất policy-reviewed.docx để duyệt.`
- **Kiểm kết quả** — Mở **Review → All Markup** trong Word để đối chiếu ba góp ý. Kiểm ngắt trang, bullet lồng nhau và hàng cuối của bảng.

### `pdf` · Trích trang PDF và đối chiếu bảng số liệu

- **Cài và gọi** — Chép cả thư mục `skills/pdf/` vào `.agents/skills/` của repo mẫu rồi chọn `pdf` trong `/skills`. [Mã nguồn PDF](https://github.com/anthropics/skills/tree/main/skills/pdf)

  ```bash
  npx skills add anthropics/skills -a codex --skill pdf
  ```

  Ví dụ tách trang và trích bảng dùng `pypdf` và `pdfplumber`. Nếu thiếu, cài trong môi trường Python của dự án bằng `python -m pip install pypdf pdfplumber`. PDF scan cần nhánh OCR riêng trong tài liệu nguồn.
- **Prompt** — `$pdf Tách trang 2–4 từ report.pdf sang excerpt.pdf. Trích bảng KPI của trang đầu bản trích sang kpi.csv.`
- **Kiểm kết quả** — Kiểm số trang, thứ tự và ba ô KPI so với trang gốc. Với trang scan, ghi những ký tự chưa đọc chắc.

Để thao tác trên workbook **đang mở** bằng `excel-live-control` hoặc dùng workflow của OpenAI để tạo và rà tệp, xem [các add-on Excel, Word và PDF](../02-Plugins/02-featured-plugins.md#excel-word-và-pdf).

## Giao diện và ảnh

Để dựng component từ frame Figma hoặc chỉnh đồng loạt ảnh qua Adobe, xem [các add-on thiết kế và ảnh](../02-Plugins/02-featured-plugins.md#figma-tạo-ảnh-và-chỉnh-ảnh).

### Impeccable · `impeccable` để rà giao diện

- **Cài và gọi** — Chạy lệnh dưới đây, chọn Codex và phạm vi project. Mở lại Codex và gọi `$impeccable init` trong chat. Hook là lựa chọn thêm khi cài. [Hướng dẫn Impeccable](https://github.com/pbakaus/impeccable#installation)

  ```bash
  npx impeccable install
  ```
- **Prompt** — `$impeccable audit /checkout ở 390px và 1440px. Kiểm tràn ngang, tương phản và thứ tự focus. Trả báo cáo và cách kiểm lại từng lỗi.`
- **Kiểm kết quả** — Mở trang tại hai kích thước, thử Tab qua các phần tử và đối chiếu vị trí lỗi với ảnh hoặc phép đo.

### OpenAI · `imagegen` để tạo và sửa ảnh raster

- **Cài và gọi** — Nếu phiên Codex có ImageGen, chọn `imagegen` có sẵn hoặc gọi `$imagegen`. Đính kèm ảnh gốc khi sửa. Nếu selector có skill mà phiên thiếu công cụ tạo ảnh, dùng môi trường hỗ trợ ImageGen. [OpenAI Docs — Image generation](https://learn.chatgpt.com/docs/image-generation) · [Skill mẫu trên GitHub](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/imagegen/SKILL.md)

  ```bash
  codex -i ./product.png
  ```

  Skill có sẵn trong môi trường hỗ trợ ImageGen. Lệnh này mở Codex với ảnh đầu vào khi chỉnh ảnh. Gõ `$imagegen` trong ô chat sau khi phiên mở.
- **Prompt** — Tạo mới với `$imagegen Tạo ảnh ngang cho banner cửa hàng gốm, sản phẩm bên phải, chừa khoảng trống bên trái cho chữ UI. Lưu hero.png.` Chỉnh sửa với `$imagegen Dùng ảnh đính kèm làm ảnh gốc. Chỉ đổi nền sang xanh nhạt, giữ nguyên màu, hình dáng và viền chiếc cốc. Lưu ảnh riêng.`
- **Kiểm kết quả** — Đối chiếu bố cục ở kích thước dùng thật. Với bản sửa, mở cạnh ảnh gốc để so màu sản phẩm, vùng viền và chi tiết cần giữ.

## Dựng và chỉnh sửa video

### HyperFrames · `hyperframes` để dựng và sửa clip từ tư liệu có sẵn

- **Cài và gọi** — Cài từ thư mục dự án bằng lệnh dưới đây. Mở phiên Codex mới và gọi `$hyperframes`. [Hướng dẫn với Codex trên GitHub](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/with-codex.mdx)

  ```bash
  npx skills add heygen-com/hyperframes
  ```

  Sau khi chạy lệnh, chọn **Core Skills** và **Codex**. Kiểm Node.js 22+ với `node --version`, FFmpeg với `ffmpeg -version` và chạy `npx hyperframes doctor` trước khi render.
- **Prompt** — `$hyperframes Dựng MP4 ngang 15 giây từ screen-recording.mp4 mình cung cấp. Cắt phần chờ tải, giữ hai bước thao tác chính, thêm tiêu đề và phụ đề từ captions.srt. Lưu project HTML để chỉnh lại và tạo preview để duyệt trước khi render.`
- **Kiểm kết quả** — Dùng `npx hyperframes preview` để xem và chỉnh timeline, rồi `npx hyperframes render --output final.mp4`. Xem khung đầu, giữa, cuối. So thời lượng, vị trí cắt và đồng bộ phụ đề với cả file gốc lẫn MP4. [Hướng dẫn chỉnh timeline trên GitHub](https://github.com/heygen-com/hyperframes/blob/main/docs/prompting/editing-existing-videos.mdx)

Xem thêm [các add-on video](../02-Plugins/02-featured-plugins.md#tạo-video-cắt-video-và-thêm-phụ-đề) để thử chỉnh phụ đề trong Remotion hoặc cắt footage thành clip điểm nhấn qua Adobe.

## Kho GitHub và tín hiệu duy trì

Sao được làm tròn ở cấp repo. Ngày ghi là ngày lấy số liệu, khác với ngày release.

| Repo | Sao và ngày ghi | Dùng để học hoặc thử |
| --- | --- | --- |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | ~94.900, 29/11/2026 | Phân tích codebase. [v2.9.8, 15/11](https://github.com/Egonex-AI/Understand-Anything/releases/tag/v2.9.8) |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | ~121.200, 29/11/2026 | Đặc tả, review và test. [0.6.18, 24/11](https://github.com/addyosmani/agent-skills/releases/tag/0.6.18) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | ~35.100, 29/11/2026 | React và Next.js. [Bản phát hành 20/11](https://github.com/vercel-labs/agent-skills/releases/tag/agent-skills-5a37a6329fbad3666c3207392a6a7c0110e92efb) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | ~118.800, 29/11/2026 | Rà giao diện. [Skill 4.12.0, 28/11](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.12.0) |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | ~94.500, 02/12/2026 | Dựng và cắt video từ tư liệu. [v0.9.99, 26/11](https://github.com/heygen-com/hyperframes/releases/tag/v0.9.99) |
| [anthropics/skills](https://github.com/anthropics/skills) | ~203.500, 02/12/2026 | Các skill XLSX, DOCX và PDF. [Lịch sử thay đổi](https://github.com/anthropics/skills/commits/main/) |

Xem [đặc tả Agent Skills](https://github.com/agentskills/agentskills) khi cần kiểm frontmatter và cấu trúc thư mục. [Awesome Copilot](https://github.com/github/awesome-copilot) có nhiều workflow để tham khảo, cần đối chiếu đường dẫn và tool của host trước khi áp dụng. [OpenAI Skills](https://github.com/openai/skills) là catalog cũ đã được đánh dấu deprecated. Xem các ví dụ đang dùng ở [OpenAI Plugins](https://github.com/openai/plugins) và [OpenAI Codex](https://github.com/openai/codex).
