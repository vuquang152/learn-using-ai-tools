# 01 — Làm quen với coding agent

## Bài 1 — Claude Code làm gì trong repo?

Claude Code là coding agent có thể đọc repo, tìm mối liên hệ, sửa tệp và chạy công cụ theo quyền được cấp. Thao tác của agent để lại dấu vết qua dòng lệnh, thay đổi file và kết quả test. Đó là những thứ người dùng có thể kiểm độc lập.

**Cách dùng hiệu quả.** Chọn ngữ cảnh bằng cách mở đúng repo và nói rõ chỉ đọc hay được sửa. Khi chỉ cần giải thích một đoạn đã có, chat thường đủ. Khi cần tìm qua nhiều file và kiểm lại bằng test, dùng Claude Code.

**Ví dụ.** Một câu giải thích parser có thể trả trong chat. Câu hỏi parser ảnh hưởng ba module nào cần Claude Code đọc repo và chỉ ra bằng chứng.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Mở [repo mẫu](./practice/README.md) hoặc đọc hai file mẫu trước khi cài ở bài sau. Viết một câu hỏi cùng nội dung cho chat và cho coding agent: “Hàm gắn nhãn ticket nằm ở đâu và test hiện kiểm điều gì?”. Khi dùng chat, chỉ đưa đoạn bạn chọn. Khi dùng Claude Code, giới hạn phạm vi vào repo thử và yêu cầu chỉ đọc. So bằng chứng hai câu trả lời dùng.

**Cách kiểm.** Vẽ bảng `Thao tác | Đầu vào Claude thấy | Bằng chứng`. Chat chỉ thấy đoạn bạn đưa. Trong repo thử, Claude Code có thể tìm tên hàm và mở file mà phiên có quyền đọc. Kỳ vọng tìm thấy `labelTicket` trong `label-ticket.mjs`, và ba trường hợp trong `label-ticket.test.mjs`. Nếu câu trả lời đề cập một tệp không tồn tại, yêu cầu kiểm lại danh sách file trước khi kết luận.

</details>

## Bài 2 — Vòng lặp đọc, hành động, kiểm tra

Vòng làm việc thường lặp từ tìm context, chọn thao tác, đọc kết quả đến quyết định bước tiếp theo. Tool output giúp Claude cập nhật nhận định. Kết luận vẫn bị giới hạn bởi tệp, lệnh và kết quả quan sát được.

**Cách dùng hiệu quả.** Yêu cầu phân biệt quan sát với dự đoán. Sau lệnh test, xác nhận test nào đã chạy và biến thể nào chưa được kiểm. Nếu tool lỗi hoặc bị từ chối, chỉnh phạm vi hoặc ghi là chưa xác minh.

**Ví dụ.** Test nền đạt có thể chứng minh hành vi chuỗi rỗng, nhưng không chứng minh trường hợp chuỗi chỉ có khoảng trắng nếu chưa có assertion.

<details>
<summary>Xem ví dụ thao tác và cách đối chiếu</summary>

Yêu cầu Claude tìm hàm, đọc test, đề xuất lệnh kiểm và đợi bạn duyệt lệnh. Sau khi có kết quả, yêu cầu nêu tên file, assertion được chạy và điều test chưa chứng minh. Trước khi cài Claude Code, bạn có thể tự chạy các bước rồi đối chiếu với transcript ở bài 4.

Hỏi thêm “Test hiện đã kiểm trường hợp chỉ có dấu cách chưa?”. Mở test để đối chiếu câu trả lời. Một lượt chạy thành công chỉ xác nhận các assertion thực sự có trong test.

```text
Chỉ đọc repo. Tìm hàm labelTicket, tên các test và điểm chưa bao phủ.
Đề xuất lệnh kiểm cục bộ và đợi tôi duyệt trước khi chạy.
Sau khi chạy, báo exit code, trường hợp thực sự đã kiểm và phần chưa kiểm.
```

Sau khi duyệt `node --test label-ticket.test.mjs`, ghi ba giai đoạn: tìm ngữ cảnh, dùng công cụ, kiểm kết quả. Kỳ vọng ba assertion đạt, ca chỉ có khoảng trắng chưa được test. So `git status --short` với trước buổi làm. Quyền truy cập công cụ quyết định bước nào Claude có thể thực hiện hoặc cần bạn duyệt.

**Đạt khi** bạn chỉ được file và lệnh dùng làm bằng chứng, mô tả quyền đã cấp và xác định đúng ca mà test chưa bao phủ.

</details>
