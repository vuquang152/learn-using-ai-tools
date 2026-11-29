# Roadmap OpenAI

Roadmap dùng năm nhóm trên [OpenAI Academy Courses](https://academy.openai.com/pages/courses?linkMenu=Courses) để xác định thứ tự biên soạn. Nội dung vẫn nằm trong [thư mục theo sản phẩm](./README.md) để dễ tra cứu. Academy là nguồn cho mục tiêu, thứ tự và phạm vi khóa học; tài liệu OpenAI chính thức được dùng để kiểm tra thao tác sản phẩm và API có thể thay đổi.

Mức “Đủ đề cương công khai” xác nhận bản tiếng Việt có bài thực hành, tình huống lỗi và cách tự kiểm cho các mục đề cương công khai. Assessment và badge chính thức nằm trên Academy.

## 1. Apply AI at Work

Học ba khóa theo thứ tự từ hiểu nền tảng, biến prompt thành workflow, đến giao việc có cấu trúc cho agent.

| Thứ tự | Khóa Academy | Đề cương chính | Trạng thái trong repo |
| --- | --- | --- | --- |
| 1 | [AI Foundations](https://academy.openai.com/public/courses/ai-foundations-dnq5w) | Giới thiệu, LLM, prompt và đánh giá, thêm ngữ cảnh, dùng có trách nhiệm | Đủ 5/5 mục công khai. [Bản tiếng Việt](./01-ChatGPT/01-AI-Foundations/README.md) |
| 2 | [Applied AI Foundations](https://academy.openai.com/public/courses/applied-ai-foundations-szsmv) | Từ prompt đến workflow, mô hình suy luận, chọn khả năng, thiết kế và kiểm soát quy trình | Đủ 5/5 mục công khai. [Bản tiếng Việt](./01-ChatGPT/02-Applied-AI-Foundations/README.md) |
| 3 | [Agents and Workflows](https://academy.openai.com/public/courses/agents-and-workflows-y0qoc) | Chuyển sang giao việc, mô tả nhiệm vụ, thêm ngữ cảnh và soạn nháp, cải thiện và chia sẻ, dùng Work, dùng có trách nhiệm | Đủ 6/6 mục công khai. [Bản tiếng Việt](./02-ChatGPT-Work/01-Agents-and-Workflows/README.md) |

Trước lần rà soát này, ChatGPT, research brief và ChatGPT Work đã có bài minh họa. Các khoảng trống chính là kiến thức LLM và đánh giá prompt, quy trình chạy lại trên kỳ mới, chọn khả năng theo bước, giao việc cho agent có ranh giới và kiểm nhiều đầu ra. Các bài mới dùng [bộ nguồn hai kỳ](./practice/weekly-update-sources.md) để kiểm các năng lực này.

## 2. Learn the latest

Nhóm này thay đổi theo release nên không dùng làm nền tảng bắt buộc. Mỗi lần biên soạn cần ghi ngày kiểm tra và giữ tên model/tính năng đúng với bài Academy tại thời điểm đó.

- [ ] [Astra at Work — Enterprise Release Activation: October 2026](https://academy.openai.com/home/courses/astra-at-work-zpprq): giới thiệu Astra và ChatGPT Work, cá nhân hóa Work, reasoning level, Apps và files, tạo document/slide/spreadsheet, phân tích dữ liệu. Academy ghi đây là release pack tự học, không có assessment hoặc badge.

## 3. Build with AI

Học Scope trước để chọn bài toán; sau đó tách hai nhánh OpenAI API và Codex. Evals phải xuất hiện trước khi tối ưu hiệu năng hoặc mở rộng quy mô.

### OpenAI API

| Thứ tự | Khóa Academy | Kết quả khóa | Trạng thái trong repo |
| --- | --- | --- | --- |
| 1 | [Scope AI Solutions](https://academy.openai.com/public/courses/scope-ai-solutions-kjplw) | Chọn cơ hội có giá trị và biến thành solution plan | Chưa biên soạn. |
| 2 | [Evaluate AI Applications](https://academy.openai.com/public/courses/evaluate-ai-applications-pxds7) | Tạo eval đại diện, chẩn đoán lỗi và ngăn quality regression | Có một bài kiểm đầu ra trong [API Platform](./04-API-Platform/README.md), chưa đủ khóa. |
| 3 | [Design and Build Agentic Systems](https://academy.openai.com/public/courses/design-and-build-agentic-systems-k5uke) | Thiết kế agent với vai trò, tool và handoff được kiểm soát | Chưa biên soạn. |
| 4 | [Build with Retrieval-Augmented Generation](https://academy.openai.com/public/courses/build-with-retrieval-augmented-generation-2v6xg) | Xây retrieval pipeline và cải thiện chất lượng bằng eval | Chưa biên soạn. |
| 5 | [Optimize AI Application Performance](https://academy.openai.com/public/courses/optimize-ai-application-performance-1k50h) | Cân bằng chất lượng, latency, reliability, throughput và cost bằng dữ liệu production | Chưa biên soạn. |

### Codex

| Thứ tự | Khóa Academy | Kết quả khóa | Trạng thái trong repo |
| --- | --- | --- | --- |
| 1 | [Get Started with Codex](https://academy.openai.com/public/courses/get-started-with-codex-jkhsq) | Scope task trong repo, kiểm thay đổi và đưa bằng chứng review | Có [lộ trình bốn tutorial](./03-Codex/README.md), cần đối chiếu toàn bộ đề cương để đánh dấu đủ khóa. |
| 2 | [Extend Codex Workflows](https://academy.openai.com/public/courses/extend-codex-workflows-4e61p) | Biến thói quen tốt thành workflow tái sử dụng và có governance | Có bài [automation và integrations](./03-Codex/04-automation-and-integrations.md), [Plugins và Skills cho OpenAI](./05-Plugins-and-Skills/README.md), cùng phần dùng chung [Skills](../06-Skills/README.md) và [Plugins](../07-Plugins/README.md); chưa đủ khóa. |
| 3 | [Scale Codex Across Governed Teams and Systems](https://academy.openai.com/public/courses/scale-codex-across-teams-and-systems-jr83a) | Điều phối nhiều workstream Codex và tích hợp đầu ra an toàn | Chưa biên soạn. |

## 4. Lead AI Adoption

- [ ] [AI Leadership](https://academy.openai.com/public/courses/ai-leadership-kaf7k): tạo AI Strategy Brief Pack; nối sáng kiến với business value; xác định roadmap, ownership, governance, adoption và cách operationalize điều đã chứng minh hiệu quả.

Khi biên soạn, artifact tối thiểu là một strategy brief có giả thuyết giá trị, owner, rủi ro, tín hiệu đo lường và quyết định go/no-go. Failure case phải kiểm một sáng kiến hấp dẫn nhưng không có bằng chứng hoặc không có owner.

## 5. Teach and Learn with AI

Hai khóa này là nhánh theo vai trò, học sau AI Foundations hoặc học trực tiếp nếu người học đã biết kiểm đầu ra.

| Đối tượng | Khóa Academy | Nội dung chính | Trạng thái trong repo |
| --- | --- | --- | --- |
| Giảng viên | [AI for Educators](https://academy.openai.com/public/courses/ai-for-educators-lc8j1) | Lập session plan; tạo và review activity/assessment; điều chỉnh thông điệp; tạo routine và tài liệu đã duyệt | Chưa biên soạn. |
| Sinh viên đại học | [AI for College Students](https://academy.openai.com/public/courses/ai-for-college-students-gxgmr) | Lập study plan; lập và review group project; chuyển kinh nghiệm thành cơ hội học tập và nghề nghiệp | Chưa biên soạn. |

## Trạng thái danh mục

Trang Academy hiển thị **15 khóa hoặc release pack** ngày 29/11/2026. Repo có bản tiếng Việt bao phủ 16/16 mục đề cương công khai của ba khóa Apply AI at Work. Trong Build with AI, hai khóa Codex và một khóa eval có bài thực hành liên quan.
