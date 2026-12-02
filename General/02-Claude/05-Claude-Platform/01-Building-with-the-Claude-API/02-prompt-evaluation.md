# 02 · Prompt evaluation

## Cơ chế

Eval dùng tập ca có kỳ vọng và tiêu chí rõ. Chấm bằng code cho schema hay nhãn, và bằng rubric cho chất lượng khó lượng hóa. Tách dữ liệu phát triển prompt khỏi ca xác nhận để giảm học thuộc.

## Cách dùng hiệu quả

Chọn ca bình thường, thiếu và dễ nhầm. Giữ model, prompt, dữ liệu và điểm theo từng loại lỗi. Khi sửa, chạy lại ca lỗi và ca đã đạt.

**Ví dụ.** Đoạn “lịch họp” có trong ticket hoàn phí nhưng không giải thích nhãn billing. Đó là lỗi bằng chứng.

<details>
<summary>Xem minh họa kỹ thuật và tài liệu chạy thử</summary>

**Đầu ra** là bộ test JSONL, bảng pass/fail theo từng case và điểm baseline.

### Thực hành trong repo

Trong thư mục `practice/`, chạy `python3 eval_demo.py`. Kết quả mẫu là `Passed: 4/7`. Tìm ba lỗi được gắn loại `schema`, `label` và `evidence`, sau đó sửa bản sao của file dự đoán để đạt `7/7`. Chạy `python3 -m unittest -v test_practice.EvalTests` để kiểm bộ chấm. [Dữ liệu, kết quả và đáp án](./practice/README.md#bài-02--chấm-bằng-bộ-dữ-liệu-mẫu)

### Mở rộng bộ eval

1. Tạo ít nhất sáu ticket có ID, đầu vào, nhãn kỳ vọng và bằng chứng cần xuất hiện. Bắt đầu với “Tôi bị tính phí hai lần” → `billing`, “Không tải được PDF” → `technical`, “Tôi cần giúp” → `needs_clarification`. Thêm ca rỗng, ca dài và ca mâu thuẫn.
2. Có thể nhờ model đề xuất thêm case. Duyệt nhãn bằng tay và giữ lại vài case chưa dùng để chỉnh prompt.
3. Chấm bằng code đối với schema và nhãn. Với chất lượng giải thích, thử model grader với rubric về tính bám nguồn, sau đó kiểm tay một mẫu có cả pass và fail.
4. Ghi phiên bản prompt, model, số case đạt trên tổng số và ID lỗi. Tiêm phản hồi sai nhãn vào bộ chấm để kiểm nó thực sự bắt được lỗi.

**Đạt khi** có thể chạy lại bộ test và phân biệt được lỗi định dạng, nhãn và bằng chứng.

</details>

[Building with the Claude API trên Claude Academy](https://academy.claude.com/courses/building-with-the-claude-api) · [Mục lục](./README.md)
