# 03 — Quy trình hằng ngày

## Bài 5 — Explore → Plan → Code → Commit

Explore hiểu luồng và trạng thái repo. Plan nêu phạm vi và tiêu chí. Code thay đổi nhỏ và gắn test. Commit lưu phần đã review. Lỗi được tái hiện trước fix giúp phân biệt bản sửa có tác dụng với một bộ test vốn đã đạt.

**Cách dùng hiệu quả.** Dùng một thay đổi quan sát được, tái hiện trước, sửa nhỏ và chạy cả test mục tiêu lẫn hồi quy. Review diff và phần stage trước khi commit. Nếu phát hiện việc ngoài phạm vi, tách riêng thay vì giấu trong cùng diff.

**Ví dụ.** Với Ticket Labels, chuỗi khoảng trắng phải đổi từ general sang needs_clarification, còn nhãn billing và technical giữ nguyên.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

1. **Explore.** Đối chiếu bản đồ repo và lệnh test ở bài trước. Xác nhận ca chuỗi rỗng hiện đã đạt.
2. **Plan.** Thêm tiêu chí cho chuỗi chỉ có dấu cách, tab và xuống dòng. Giữ nguyên nhãn hoàn phí và kỹ thuật.
3. **Code.** Yêu cầu Claude thêm test mới trước rồi chạy `node --test label-ticket.test.mjs`. Giữ output lỗi của assertion mới. Duyệt bản sửa tối thiểu và chạy lại tất cả test.
4. **Commit.** Hoàn thành lượt review ở bài 7 rồi tạo commit cục bộ trên repo thử nếu muốn lưu mốc, chẳng hạn `fix: classify whitespace-only tickets`.

Xem thêm [quy trình chi tiết](../01-explore-plan-code-commit.md) nếu cần mẫu prompt cho từng bước.

**Ca kiểm có thể sao chép** vào file test.

```js
test('whitespace-only tickets need clarification', () => {
  assert.equal(labelTicket(' \t\n'), 'needs_clarification');
});
```

Lượt đầu cần thấy `actual: general` và `expected: needs_clarification`. Sau khi xác nhận red test, một bản sửa tối thiểu là kiểm `text.trim() === ''`. Chạy lại và kiểm bốn test đạt. Sửa đúng một lỗi giúp review dễ hơn. Lưu output của hai lượt trước khi chuyển sang bài 6.

</details>

## Bài 6 — Quản lý context

Context là lượng thông tin phiên còn dùng được, gồm chỉ dẫn, tệp đã đọc, hội thoại và kết quả tool. Khi phiên dài, /context giúp xem mức sử dụng, /compact giữ tóm tắt của việc đang làm và /clear mở đầu với phần trao đổi mới.

**Cách dùng hiệu quả.** Giữ quyết định quan trọng trong một ghi chú bàn giao hoặc tệp ổn định. Trước khi thu gọn, chốt goal, file sửa và test. Sau khi thu gọn, xác minh lại dữ kiện. Khi đổi nhiệm vụ, tạo phiên mới hoặc clear sau khi lưu phần cần mang theo.

**Ví dụ.** Sau compact, hỏi lại chứng cứ của lỗi khoảng trắng. Nếu thông tin không còn rõ, đưa tóm tắt và đường dẫn test thay vì gửi lại toàn bộ phiên.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Dùng `/context` để xem phần nào đang chiếm context. Trước khi dùng `/compact`, yêu cầu giữ tiêu chí, file đã sửa và kết quả test. Hỏi lại ba dữ kiện đó và kiểm với diff. Lưu ghi chú bàn giao trước khi dùng `/clear` để bắt đầu việc khác hoặc chạy lượt review độc lập.

**Mẫu ghi chú bàn giao.** Ghi mục tiêu, quyết định đã chốt, tên file đổi, lệnh test, kết quả và điểm còn mở. Sau khi thu gọn, hỏi “Tiêu chí nào chưa có test?”. So với ghi chú và diff. Nếu mất quyết định quan trọng, cung cấp lại ghi chú ngắn rồi chỉ định file liên quan. Khi bắt đầu việc mới, kiểm phiên mới chỉ có ngữ cảnh phù hợp thay vì dựa vào nội dung cũ. [Bài quản lý context của Academy](https://academy.claude.com/courses/claude-code-101/context-management)

</details>

## Bài 7 — Review code

Review đối chiếu diff với tiêu chí, hành vi cũ và test. Một reviewer độc lập có thể giảm việc chấp nhận giả định của phiên đã sửa. Finding có giá trị cần vị trí, hành vi cụ thể và bằng chứng tái hiện.

**Cách dùng hiệu quả.** Bắt đầu từ nguy cơ sai hành vi, mất dữ liệu hoặc thay đổi ngoài phạm vi. Kiểm từng finding bằng file hoặc test. Giữ nhận xét chưa có bằng chứng dưới dạng câu hỏi. Đọc diff đã stage nếu chuẩn bị commit.

**Ví dụ.** Một test xanh sau khi xóa chính assertion cũ không chứng minh hồi quy được bảo vệ. Đọc diff của test và thử ca cũ.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Tự đọc `git diff` và chạy lại test. Mở phiên mới, đưa cho Claude tiêu chí cùng diff và yêu cầu nêu nhận xét kèm đường dẫn, bằng chứng và cách tái hiện. Sau review đầu, thêm tạm một thay đổi ngoài phạm vi, chẳng hạn sửa nội dung một test hoàn phí, rồi thử review lại và bỏ phần thử đó trước khi commit.

**Prompt review.** “Chỉ review diff. Kiểm xử lý chuỗi khoảng trắng, test hồi quy và thay đổi ngoài phạm vi. Với mỗi finding, ghi file, dòng, tiêu chí bị vi phạm và ca tái hiện. Nếu chưa có căn cứ, ghi câu hỏi.” Kiểm từng finding bằng file và kết quả test. Khi chuẩn bị commit cục bộ, chạy `git diff --cached` để xác nhận phần đã stage khớp phần bạn duyệt.

**Đạt khi** bạn giữ được bằng chứng test mới thất bại trước fix, cả bộ test đạt sau fix và diff cuối chỉ có thay đổi cần thiết.

</details>
