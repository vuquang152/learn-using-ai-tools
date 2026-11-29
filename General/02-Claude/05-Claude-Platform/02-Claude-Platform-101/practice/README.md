# Lab cục bộ · Trợ lý hỗ trợ Sao Mai

Dùng Python 3.10 trở lên. Các bài giả lập chạy bằng thư viện chuẩn. Đầu vào là ticket mẫu và chính sách hư cấu sau.

| ID | Nội dung ticket | Kết quả |
| --- | --- | --- |
| T-01 | Tôi bị tính phí hai lần. | billing |
| T-02 | Không tải được PDF. | technical |
| T-03 | Tôi cần giúp. | needs_clarification |

`P-REFUND` yêu cầu mã giao dịch. `P-UPLOAD` cần mã lỗi và dung lượng tệp. Với ticket thiếu dữ kiện, chỉ đưa câu hỏi làm rõ. Ca không có chính sách phải báo thiếu căn cứ.

Chạy trong thư mục này:

```sh
python3 lab.py models
python3 lab.py policy
python3 lab.py policy --missing
python3 lab.py context
python3 lab.py events
python3 lab.py events --missing
python3 -m unittest -v
```

| Demo | Đầu ra kỳ vọng |
| --- | --- |
| models | A đạt 2/3 và 90 ms. B đạt 3/3 và 160 ms. Hai số thời gian là fixture. |
| policy | Tìm thấy P-REFUND và nội dung yêu cầu mã giao dịch. |
| policy --missing | `policy_not_found`. |
| context | Hai chính sách có sẵn, chỉ P-REFUND được chọn. |
| events | Dòng tool, câu trả lời và `idle: end_turn`. |
| events --missing | Dòng tool, câu trả lời và `stream incomplete`. |

Replay dùng dữ liệu giả để học cách xử lý, nên không đo tốc độ hoặc chất lượng của model thật. Với Messages API, eval và tool call, dùng thêm [project Python đã có](../../01-Building-with-the-Claude-API/practice/README.md). Các bài có API thật dẫn tới ví dụ chính thức của Academy để chọn cấu hình và model phù hợp.
