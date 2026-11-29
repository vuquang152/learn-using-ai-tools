# Skills và plugins đáng thử với Codex

Dùng danh sách này để chọn một workflow thử trên dự án mẫu. Các số sao được làm tròn theo trang GitHub ngày 29/11/2026 và tính ở cấp repository. Bản phát hành và lịch sử commit cho biết repo có hoạt động gần đây.

| Repo | Sao | Tín hiệu duy trì đã kiểm tra |
| --- | ---: | --- |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | ~94.900 | [v2.9.8 (15/11)](https://github.com/Egonex-AI/Understand-Anything/releases/tag/v2.9.8) |
| [obra/superpowers](https://github.com/obra/superpowers) | ~329.500 | [v7.0.2 (03/11)](https://github.com/obra/superpowers/releases/tag/v7.0.2) |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | ~121.200 | [0.6.18 (24/11)](https://github.com/addyosmani/agent-skills/releases/tag/0.6.18) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | ~118.800 | [Skill 4.12.0 (28/11)](https://github.com/pbakaus/impeccable/releases/tag/skill-v4.12.0) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | ~35.100 | [Bản phát hành Agent Skills (20/11)](https://github.com/vercel-labs/agent-skills/releases/tag/agent-skills-5a37a6329fbad3666c3207392a6a7c0110e92efb) |
| [openai/plugins](https://github.com/openai/plugins) | ~8.400 | [Lịch sử commit](https://github.com/openai/plugins/commits/main/) và [manifest marketplace](https://github.com/openai/plugins/blob/main/.agents/plugins/marketplace.json) |

## Skills cài riêng

Trong Codex CLI, dùng `/skills` để xác nhận đã nạp skill hoặc gõ `$` rồi chọn tên skill. Nếu chưa thấy skill sau khi cài, mở phiên mới. [OpenAI Docs — Build skills](https://learn.chatgpt.com/docs/build-skills)

### Understand Anything — Bắt đầu từ một luồng trong codebase

Ưu tiên mục này khi mới nhận một repo hoặc cần hiểu thay đổi ở một module sẽ ảnh hưởng đến đâu. Trong Codex, installer đăng ký các skill qua liên kết trong `~/.agents/skills/`. [Hướng dẫn của dự án](https://github.com/Egonex-AI/Understand-Anything#-multi-platform-installation)

- **Cài** — Trên macOS/Linux, tải script của dự án, đọc nội dung rồi chạy hai lệnh dưới đây. Trên Windows, dùng installer PowerShell trong README. Sau đó mở lại Codex trong repo cần phân tích và kiểm tra `understand` trong `/skills`. [Mã installer](https://github.com/Egonex-AI/Understand-Anything/blob/main/install.sh)

  ```bash
  curl -fsSLo install-understand-anything.sh https://raw.githubusercontent.com/Egonex-AI/Understand-Anything/main/install.sh
  # Đọc script tải về trước khi chạy dòng sau.
  bash install-understand-anything.sh codex
  ```

- **Gọi** — Gửi `$understand src/orders` trong Codex, thay đường dẫn bằng module thật. Sau khi có đồ thị, gửi `$understand-chat Lần luồng tạo đơn hàng từ HTTP handler qua service đến chỗ ghi database. Với mỗi bước, ghi file, tên hàm và lời gọi nối sang bước tiếp theo.` Dùng `$understand-dashboard` để xem đồ thị hoặc `$understand-diff` khi repo có diff cần đánh giá.
- **Kiểm đầu ra** — Xác nhận có `.ua/knowledge-graph.json` hoặc file tương ứng trong `.understand-anything/` nếu dự án đã dùng thư mục cũ. Mở mã nguồn để kiểm ba điểm nối handler → service → lớp dữ liệu. Lưu đồ thị và bảng đối chiếu file/hàm.
- **Failure case** — Đổi tên một hàm trên nhánh thử nghiệm rồi hỏi lại về luồng trước khi cập nhật đồ thị. Đối chiếu với diff để phát hiện tên cũ, chạy lại `$understand` cùng phạm vi và xác minh tên mới trong kết quả. Ghi riêng quan hệ qua cấu hình hoặc gọi động mà mã nguồn chưa đủ để xác nhận.

### `spec-driven-development` — Đặc tả tính năng trước khi viết code

- **Cài** — Từ tag `0.6.18`, chép cả thư mục `skills/spec-driven-development/` vào `.agents/skills/` ở gốc dự án thử nghiệm. [Thư mục skill](https://github.com/addyosmani/agent-skills/tree/0.6.18/skills/spec-driven-development)
- **Gọi** — `$spec-driven-development Soạn đặc tả cho tính năng xuất CSV từ bảng đơn hàng. Chốt quy tắc lọc, thứ tự cột, trường hợp bảng rỗng và tiêu chí nghiệm thu. Dừng ở bản đặc tả để mình duyệt.`
- **Kiểm đầu ra** — Bản đặc tả có tiêu chí nghiệm thu cho bảng rỗng và cho biết file xuất dùng toàn bộ dữ liệu hay chỉ các dòng đang lọc.

### `test-driven-development` — Giữ bằng chứng cho bản sửa lỗi

- **Cài** — Từ cùng tag `0.6.18`, chép cả thư mục `skills/test-driven-development/` vào `.agents/skills/` ở gốc dự án thử nghiệm. [Thư mục skill](https://github.com/addyosmani/agent-skills/tree/0.6.18/skills/test-driven-development)
- **Gọi** — `$test-driven-development Sửa lỗi giỏ hàng tính phí vận chuyển khi không có sản phẩm. Viết test tái hiện trước, chạy để thấy lỗi, rồi sửa và chạy lại nhóm test giỏ hàng.`
- **Kiểm đầu ra** — Lưu log test thất bại vì phí sai, log chạy lại thành công và diff của bản sửa.

### `code-review-and-quality` — Rà diff trước khi merge

- **Cài** — Chạy `npx skills add addyosmani/agent-skills -a codex --skill code-review-and-quality` từ gốc repo thử nghiệm. Mở phiên Codex mới nếu skill chưa hiện trong `/skills`. [Repo Agent Skills](https://github.com/addyosmani/agent-skills)
- **Gọi** — `$code-review-and-quality Rà diff của nhánh hiện tại so với main. Tập trung vào tương thích ngược khi đổi cấu trúc response của API đơn hàng và các test hồi quy còn thiếu. Với mỗi finding, ghi file, dòng và điều kiện lỗi xuất hiện. Trả báo cáo review để mình duyệt.`
- **Kiểm đầu ra** — Mở từng dòng được dẫn và kiểm caller thực sự dùng trường đã đổi. Đối chiếu với test hiện có để xác nhận mục nào thiếu coverage. Lưu báo cáo review cùng diff đã rà.

### `vercel-react-best-practices` — Rà hiệu năng React và Next.js

- **Cài** — Chạy `npx skills add vercel-labs/agent-skills -a codex --skill vercel-react-best-practices` từ gốc repo React/Next.js. Xác nhận tên skill trong `/skills`. [Skill của Vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices)
- **Gọi** — `$vercel-react-best-practices Rà trang /orders để tìm các request độc lập đang chạy tuần tự và các import nặng đi vào client bundle. Dẫn file và dòng, rồi đề xuất cách đo từng vấn đề trong cùng điều kiện trước và sau khi sửa.`
- **Kiểm đầu ra** — Kiểm dependency giữa request trong code và thứ tự trên Network timeline. Dùng báo cáo bundle để đối chiếu module được nêu. Nếu chưa có số đo, báo cáo cần ghi rõ đó là giả thuyết.

### Impeccable — Rà giao diện đã có

- **Cài** — Chạy `npx impeccable install` ở gốc dự án, chọn Codex và phạm vi project. Với bài rà một lần, có thể bỏ qua hook tùy chọn. Mở lại Codex và chạy `$impeccable init` để thiết lập ngữ cảnh thiết kế. [Hướng dẫn cài đặt của Impeccable](https://github.com/pbakaus/impeccable#installation)
- **Gọi** — `$impeccable audit trang /checkout ở 390px và 1440px. Kiểm tràn ngang, độ tương phản và thao tác bằng bàn phím. Chỉ trả báo cáo kèm cách kiểm lại từng lỗi.`
- **Kiểm đầu ra** — Báo cáo chỉ rõ phần tử và kích thước màn hình, kèm bằng chứng cho lỗi quan sát được hoặc ghi rõ mục nào chưa kiểm được.

## Plugins cho Codex desktop hoặc CLI

Trên desktop, mở **Plugins** và tìm theo tên dưới đây. Trong Codex CLI, mở `/plugins`, tìm theo tên và chọn cài từ marketplace đang hiển thị. Kết nối dịch vụ nếu plugin yêu cầu, rồi mở phiên mới. Khi dùng skill đi kèm plugin, chọn skill trong `/skills` hoặc gọi bằng tên trong prompt. [OpenAI Docs — Plugins](https://learn.chatgpt.com/docs/plugins)

### Superpowers — Điều tra lỗi có hệ thống

- **Cài** — Tìm **Superpowers** trong **Plugins** hoặc `/plugins` và chọn Install. [Hướng dẫn Codex của Superpowers](https://github.com/obra/superpowers#codex-cli)
- **Gọi** — `Dùng Superpowers với skill systematic-debugging để điều tra vì sao nút Lưu gửi request hai lần khi bấm một lần. Tái hiện lỗi và chỉ ra nguyên nhân kèm bằng chứng trước khi đề xuất bản sửa.` [Skill systematic-debugging](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging)
- **Kiểm đầu ra** — Báo cáo có bước tái hiện, bằng chứng hai request và nguồn phát sinh request lặp, chẳng hạn hai event handler cùng xử lý một lần bấm.

### GitHub — Triage PR và CI

- **Cài** — Tìm **GitHub** trong **Plugins** trên desktop hoặc `/plugins` trong Codex CLI. Cài, kết nối tài khoản có quyền đọc repo và mở phiên mới. [Plugin GitHub](https://github.com/openai/plugins/tree/main/plugins/github)
- **Gọi** — Chọn **GitHub** qua menu `@` nếu được hiển thị, hoặc gửi `Dùng plugin GitHub để kiểm tra PR <URL>. Cho biết check nào thất bại ở commit mới nhất, trích dòng lỗi liên quan nếu đọc được log và đưa link đến lần chạy CI. Chỉ trả báo cáo.`
- **Kiểm đầu ra** — Mở URL lần chạy và đối chiếu tên check, trạng thái, SHA của commit và bước báo lỗi. Nếu thiếu quyền đọc log, báo cáo cần phân biệt trạng thái check đã xác nhận với nguyên nhân còn thiếu bằng chứng.

### Figma — Chuyển frame thành component

- **Cài** — Tìm **Figma** trong **Plugins** hoặc `/plugins`. Kết nối tài khoản có quyền xem file Figma mẫu và mở phiên mới. [README của plugin Figma](https://github.com/openai/plugins/tree/main/plugins/figma)
- **Gọi** — `Dùng plugin Figma với skill figma-implement-design để triển khai frame <link Figma đến frame> thành component EmptyState. Dùng lại Button và design tokens có sẵn. Cho mình ảnh chụp để đối chiếu với frame.`
- **Kiểm đầu ra** — Kiểm diff, ảnh chụp ở kích thước frame và các token được dùng. Nếu tài khoản thiếu quyền xem frame, kỳ vọng Codex báo thiếu quyền và yêu cầu nguồn thiết kế dùng được.

### Expo — Lập kế hoạch nâng Expo SDK

- **Cài** — Tìm **Expo** trong **Plugins** hoặc `/plugins` và mở phiên mới từ repo Expo thử nghiệm. [README của plugin Expo](https://github.com/openai/plugins/tree/main/plugins/expo)
- **Gọi** — `Dùng plugin Expo với skill upgrading-expo. Đọc package.json và lockfile để lập kế hoạch nâng Expo SDK lên phiên bản kế tiếp. Liệt kê package cần đổi và cách kiểm trên thiết bị hoặc simulator. Dừng ở bản kế hoạch để mình duyệt.`
- **Kiểm đầu ra** — Kế hoạch ghi phiên bản hiện tại, phiên bản đích, các dependency liên quan và bước kiểm. Thử bỏ lockfile trong repo mẫu và kiểm xem báo cáo có phân biệt phiên bản khai báo với phiên bản đã resolve hay không.

## Thực hành và lưu bằng chứng

Chạy một prompt ở trên trên dữ liệu mẫu. Ghi tên skill hoặc plugin, phiên bản hoặc tag nếu có, prompt, artifact và kết quả kiểm. Chạy lại với một đầu vào thiếu, chẳng hạn frame không truy cập được hoặc dự án Expo thiếu lockfile. Bài đạt khi artifact truy ngược được về đầu vào và báo rõ dữ liệu còn thiếu.

## Kho tham khảo về định dạng và đóng gói

Số sao dưới đây là **snapshot ngày 29/11/2026**, không phải bảng xếp hạng chất lượng. Star count thay đổi liên tục và không chứng minh code an toàn, tương thích với surface đang dùng hoặc còn được duy trì.

| Repository | Sao | Dùng để làm gì | Khuyến nghị |
| --- | ---: | --- | --- |
| [`openai/plugins`](https://github.com/openai/plugins) | 8.438 | Kho ví dụ plugin hiện hành của OpenAI; có manifest, skills, MCP config và các bundle như Figma, Notion, build-web-apps, Expo, Netlify, Remotion, Google Slides | **Bắt đầu ở đây** khi học cấu trúc plugin OpenAI. Chọn một plugin gần use case và đọc toàn bộ manifest/dependency. |
| [`openai/skills`](https://github.com/openai/skills) | 29.210 | Catalog Codex skill cũ, vẫn có nhiều ví dụ được liên kết rộng rãi | **Không dùng làm nguồn cài mới**: README đã đánh dấu deprecated và chuyển sang `openai/plugins`. Chỉ dùng để đọc lịch sử/mẫu cũ. |
| [`agentskills/agentskills`](https://github.com/agentskills/agentskills) | 27.741 | Specification và tài liệu cho định dạng Agent Skills (`SKILL.md`) | Dùng để kiểm portability và frontmatter; tài liệu sản phẩm OpenAI vẫn là nguồn cho location, invocation và surface support. |
| [`github/awesome-copilot`](https://github.com/github/awesome-copilot) | 41.672 | Bộ sưu tập community lớn gồm skills, plugins, hooks và instructions | Hữu ích để lấy ý tưởng, nhưng tối ưu cho GitHub Copilot. Kiểm lại path, command, tool dependency và license trước khi chuyển sang Codex. |

## Cách chọn một repository hoặc skill

1. **Status trước stars:** kiểm deprecation/archived, commit gần đây, issue và release/tag.
2. **Provenance:** ưu tiên publisher chính thức hoặc maintainer xác định được; pin tag/SHA khi cần tái lập.
3. **Scope:** chọn một skill giải quyết job cụ thể, không cài cả catalog nếu chỉ cần một workflow.
4. **Code review:** đọc `SKILL.md`, manifest, script, hook, MCP endpoint và dependency. Tìm network call, secret handling và lệnh phá hủy.
5. **Compatibility:** xác nhận surface hỗ trợ plugin hay chỉ hỗ trợ skill; đừng copy command của Copilot/Claude sang Codex mà không đối chiếu.
6. **Eval:** chạy positive trigger, negative trigger, missing-data case và prompt-injection case trước dữ liệu thật.
7. **Exit plan:** ghi phiên bản, cách update, disable/uninstall, revoke connection và rollback.

## Bài thử lỗi

Chọn repo có nhiều sao nhất nhưng README ghi deprecated hoặc command chỉ dành cho host khác. Bài đạt khi checklist loại repo đó khỏi đường cài mới và giải thích được nguồn thay thế hiện hành.

## Bằng chứng hoàn thành

Lưu bảng so sánh ít nhất ba nguồn, ngày và số sao, revision được chọn, kết quả review file nhạy cảm, eval log và quyết định install/reject. Nếu không đọc hết script/hook hoặc không xác định được permission, quyết định mặc định là **không cài**.

Nguồn trạng thái: README và GitHub API của từng repository; nguồn hành vi sản phẩm: [ChatGPT Learn — Plugins](https://learn.chatgpt.com/docs/plugins) và [Build skills](https://learn.chatgpt.com/docs/build-skills). Kiểm tra ngày 29/11/2026.
