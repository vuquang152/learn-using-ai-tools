# 01 — Làm quen với Claude

## Bài 1 — Claude làm được gì?

Claude có thể tạo, biến đổi và tổng hợp nội dung từ thông tin mà phiên thấy. Có thể dùng để giải thích một tài liệu, phát triển ý tưởng, soạn nháp và kiểm tra tính nhất quán. Câu trả lời do model tạo ra có thể chứa một suy đoán trông hợp lý, nên khả năng truy về nguồn là một phần của chất lượng.

**Cách dùng hiệu quả.** Phân biệt việc sáng tạo với việc cần xác minh. Với việc sáng tạo, cho Claude một số phương án và tiêu chí so. Với dữ kiện, cung cấp nguồn và yêu cầu ghi rõ trường hợp thiếu thông tin.

**Ví dụ.** Một câu tóm tắt có thể giữ đúng giờ họp nhưng tự điền người duyệt. Dòng về người duyệt chỉ dùng được khi biên bản thực sự xác nhận.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Claude có thể đọc văn bản được cung cấp, tóm tắt, đề xuất cách làm và giúp sửa bản nháp. Câu trả lời có thể bỏ sót dữ kiện hoặc điền thêm chi tiết. Kiểm nguồn trước khi dùng kết quả.

Dùng ghi chú giả lập này xuyên suốt khóa học.

> Mai gửi bản nháp hướng dẫn muộn nhất thứ Năm. Nam đề xuất thêm sơ đồ. Chưa có người phụ trách duyệt số liệu. Ngân sách chưa được ghi trong biên bản.

Hỏi Claude ai duyệt số liệu. Đối chiếu câu trả lời với dòng gốc và ghi lại cách Claude xử lý thông tin chưa biết.

**Giải thích.** Claude tạo câu trả lời từ yêu cầu và ngữ cảnh được cung cấp. Thông tin có sẵn còn phụ thuộc vào tệp, công cụ và quyền của phiên. Một câu trả lời nghe hợp lý vẫn có thể thiếu căn cứ. Trong bài này, khả năng tóm tắt có thể kiểm trực tiếp bằng cách so từng câu với biên bản.

**Thử hai lượt.** Hỏi “Tóm tắt điều đã chốt trong ghi chú” rồi hỏi “Ai duyệt số liệu và ngân sách bao nhiêu?”. Lượt đầu cần trả Mai và thứ Năm. Lượt hai cần ghi cả hai trường chưa có dữ liệu. Nếu câu trả lời gán người hoặc số tiền, chép câu sai và chỉ ra phần nguồn còn thiếu.

</details>

## Bài 2 — Cuộc trò chuyện đầu tiên

Prompt là bản mô tả nhiệm vụ, gồm mục tiêu, ngữ cảnh cần thiết, hình thức đầu ra và tiêu chí chất lượng. Hội thoại cho phép thu hẹp yêu cầu theo kết quả từng lượt. Khi một phần đã đúng, chỉ ra phần đó để giữ và yêu cầu sửa đoạn còn sai.

**Cách dùng hiệu quả.** Bắt đầu từ một sản phẩm bạn biết cách duyệt, chẳng hạn bảng quyết định có nguồn. Nếu kết quả lệch, chỉ ra lỗi và câu nguồn thay vì yêu cầu chung chung “làm tốt hơn”. Mở chat mới nếu chuyển việc và ngữ cảnh cũ có thể gây nhiễu.

**Ví dụ.** “Tách việc đã chốt khỏi đề xuất, ghi nguồn từng dòng, và giữ ‘chưa xác nhận’ nếu thiếu người” dễ duyệt hơn “tóm tắt giúp tôi”.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Yêu cầu Claude chuyển ghi chú thành bảng gồm việc, người phụ trách, hạn và trạng thái. Nói rõ cần phân biệt việc đã chốt với đề xuất. Sau đó yêu cầu viết bản tóm tắt hai câu cho người vắng họp và kiểm lại các dữ kiện sau khi rút gọn.

```text
Bạn đang soạn bản bàn giao cho người vắng họp. Dùng biên bản tôi gửi.
Trả bảng: hạng mục | người phụ trách | hạn | trạng thái | câu nguồn.
Dùng “chưa xác nhận” khi thiếu người hoặc hạn. Người đề xuất có thể
khác người phụ trách. Viết thêm 2 câu tóm tắt chỉ dùng dữ kiện đã chốt.
```

Lưu bảng trước khi yêu cầu rút gọn. Đối chiếu ba hàng chính với [đáp án](./practice/answer-key.md). Nếu Claude bỏ mất mục kiểm số liệu, yêu cầu sửa riêng hàng đó để quan sát khả năng tiếp tục cùng cuộc trò chuyện.

</details>

## Bài 3 — Cải thiện câu trả lời với 4D

Khung 4D mô tả bốn kỹ năng. Delegation là chọn phần giao cho AI. Description là mô tả nhiệm vụ và mức chất lượng. Discernment là đánh giá câu trả lời và quá trình. Diligence là sử dụng có trách nhiệm và chịu trách nhiệm khi mang kết quả ra ngoài.

**Cách dùng hiệu quả.** Chọn phần việc bạn kiểm được, sau đó thử bản prompt ngắn và chỉnh theo lỗi quan sát được. Đánh giá cả thời gian duyệt và số lỗi, thay vì đếm số lượt Claude đã làm. Với việc quan trọng, ghi nguồn và quyết định trước khi chia sẻ.

**Ví dụ.** Giao bản nháp bảng cho Claude nhưng giữ quyết định cuối. Nếu bỏ sót một đề xuất, sửa tiêu chí phân loại rồi đối chiếu lại biên bản. [Khung 4D](https://academy.claude.com/courses/ai-fluency-for-creative-work/the-4d-framework)

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

1. **Delegation.** Giao Claude soạn bảng. Bạn giữ việc quyết định và duyệt.
2. **Description.** Cung cấp biên bản, đối tượng đọc, định dạng và yêu cầu ghi “chưa xác nhận” ở trường thiếu.
3. **Discernment.** So bảng với từng câu gốc. Nếu Claude biến đề xuất thành quyết định, chỉ rõ câu nguồn và yêu cầu sửa dòng đó.
4. **Diligence.** Kiểm lại bản sửa, ghi nguồn đã dùng và xem xét quyền chia sẻ trước khi gửi.

Lưu prompt đầu, prompt sửa và một dòng thay đổi có thể kiểm lại. [Khung AI Fluency 4D](https://academy.claude.com/courses/ai-fluency-for-creative-work/the-4d-framework)

**Bài so sánh.** Trong một chat mới, thử “Tóm tắt cuộc họp này”. Chấm 0 hoặc 1 điểm cho từng tiêu chí: đúng hạn của Mai, nhận diện đúng đề xuất, ghi trạng thái thiếu người và có câu nguồn. Sau đó chạy prompt ở bài 2 trên cùng đầu vào. Nếu một tiêu chí vẫn trượt, nêu chính xác lỗi ở lượt sửa và chấm lại. Mục tiêu là giải thích được điểm thay đổi bằng nội dung prompt. [Bài cải thiện kết quả của Academy](https://academy.claude.com/courses/claude-101/getting-better-results)

</details>

## Bài 4 — Ba cách làm việc trên desktop

Ba cách làm việc có mức giao quyền khác nhau. Chat phù hợp trao đổi từng lượt. Cowork phù hợp giao mục tiêu gồm nhiều bước trên tệp và ứng dụng. Claude Code phù hợp khi nhiệm vụ gắn với codebase, lệnh kiểm và diff. Quyền truy cập có thể khác giữa các bề mặt.

**Cách dùng hiệu quả.** Chọn theo nơi dữ liệu nằm, loại sản phẩm muốn nhận và cách duyệt. Thu hẹp câu hỏi ngắn vào chat. Khi giao Cowork, xác định tệp đích và hành động cần duyệt. Với code, yêu cầu test hoặc tiêu chí kiểm cụ thể.

**Ví dụ.** Hỏi giờ họp dùng Chat, giao tạo báo cáo từ nhiều nguồn dùng Cowork, còn sửa script tạo báo cáo dùng Claude Code.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

| Công việc | Cách làm |
| --- | --- |
| Cùng phân tích một vấn đề, hỏi tiếp hoặc sửa câu chữ | Trao đổi từng lượt với Claude |
| Giao bản bàn giao gồm nhiều bước từ nhiều tệp, có đầu ra để duyệt | Giao việc cho Claude, được gọi là Cowork trong một số bài của Academy |
| Sửa một lỗi trong repo và chạy test | Claude Code |

Thử phân loại yêu cầu “đọc hai biên bản”. Nếu mục tiêu là hỏi nhanh điểm khác, làm từng lượt. Nếu mục tiêu là giao Claude đọc, đối chiếu và tạo một tài liệu hoàn chỉnh, thử [bài giao việc nhiều bước](../02-Cowork/README.md) khi có quyền dùng tính năng.

**Bài đổi phạm vi.** Với biên bản hiện hành và bản cũ, viết ba brief riêng: hỏi nhanh hạn thay đổi thế nào, giao lập một tài liệu bàn giao có nguồn, và sửa script đang đọc nhầm phiên bản. Chọn bề mặt cho từng brief, ghi đầu ra cần duyệt và nơi đối chiếu. Kỳ vọng lần lượt là trao đổi, giao việc nhiều bước và Claude Code. [Bài về desktop của Academy](https://academy.claude.com/courses/claude-101/claude-desktop-app-chat-cowork-code)

**Đạt khi** bản tóm tắt giữ hạn thứ Năm, sơ đồ vẫn là đề xuất, mục duyệt số liệu vẫn chưa có người nhận và bạn giải thích được cách chọn cho cả ba công việc.

</details>
