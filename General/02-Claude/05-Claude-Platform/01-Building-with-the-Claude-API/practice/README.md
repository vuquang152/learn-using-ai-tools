# Project thực hành · Claude API với ticket hỗ trợ

Dùng Python 3.10 trở lên. Mở terminal trong thư mục này. Ba demo mặc định và bộ test chỉ dùng thư viện chuẩn, dữ liệu giả và phản hồi đã chuẩn bị sẵn.

```sh
python3 messages_demo.py
python3 eval_demo.py
python3 tools_demo.py found
python3 tools_demo.py missing
python3 -m unittest -v
```

## Bài 01 · Messages API

Đọc `converse()` trong [messages_demo.py](./messages_demo.py). Lượt hai gửi ba message theo thứ tự user → assistant → user. Phản hồi giả dùng cùng cấu trúc content block và stop reason mà lớp SDK chuyển về.

Kết quả mong đợi:

```text
Turn 1: technical | Lỗi khi tải tệp
Turn 2: technical | PDF
```

Test xác nhận request thứ hai giữ nguyên content của assistant. Thử làm phản hồi giả bị cắt bằng stop reason `max_tokens`, hoặc đổi evidence thành một cụm không có trong tin nhắn user. Chạy lại và kiểm demo báo lỗi tương ứng.

### Gọi API thật nếu có key

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install anthropic
```

Đặt `ANTHROPIC_API_KEY` và `CLAUDE_MODEL` trong môi trường terminal. Dùng model ID bạn có quyền gọi và giữ API key ngoài repo. Hai lệnh sau là hai lựa chọn, mỗi lệnh gửi hai request:

```sh
python messages_demo.py --live
python messages_demo.py --live --stream
```

Cả hai in kết quả sau khi đọc xong từng response. Chế độ streaming gom sự kiện thành message hoàn chỉnh trước khi kiểm JSON. Kỳ vọng cả hai lượt có nhãn `technical`. Đoạn evidence có thể khác demo giả, nhưng phải trích từ lượt user. Đây là JSON theo prompt có bộ kiểm cục bộ. Structured Outputs là bước mở rộng trong [bài Messages API](../01-messages-api.md).

## Bài 02 · Chấm bằng bộ dữ liệu mẫu

Đọc [eval_cases.jsonl](./data/eval_cases.jsonl) để xem dữ liệu chuẩn và [mock_predictions.jsonl](./data/mock_predictions.jsonl) để xem phản hồi đóng băng. [eval_demo.py](./eval_demo.py) kiểm lần lượt định dạng, nhãn và bằng chứng. Kết quả là điểm của fixture trên bộ chấm, chưa đo được chất lượng của model thật.

Kết quả mong đợi:

```text
E01 PASS
E02 PASS
E03 PASS
E04 PASS
E05 FAIL (schema)
E06 FAIL (label)
E07 FAIL (evidence)
Passed: 4/7
```

Sao chép file dự đoán sang `predictions-local.jsonl`, sửa ba ca lỗi và chạy:

```sh
python3 eval_demo.py --predictions predictions-local.jsonl --require-all-pass
```

<details>
<summary>Đáp án tự kiểm</summary>

- E05 cần JSON đầy đủ với nhãn `billing` và evidence `tính phí hai lần`.
- E06 cần nhãn `technical` và evidence `Tải tài liệu bị lỗi`.
- E07 cần evidence `hoàn tiền`. Cụm “lịch họp” nằm trong nguồn nhưng không hỗ trợ nhãn.
- Sửa đúng ba ca thì báo `Passed: 7/7`. Khi bật `--require-all-pass`, còn ca sai thì lệnh trả exit code 1.

</details>

## Bài 04 · Tool calling với phản hồi giả

Đọc [tools_demo.py](./tools_demo.py). Phản hồi đầu chứa `tool_use`. Ứng dụng kiểm tên và đối số, tra ticket cục bộ rồi gửi toàn bộ content của lượt assistant và một lượt user chứa `tool_result`. Phản hồi cuối được phát lại từ script. Test đối chiếu chính request gửi lại để xác nhận luồng.

```text
$ python3 tools_demo.py found
toolu_demo_01 ok {"ticket_id": "T-01", "status": "open", "subject": "Yêu cầu hoàn phí"}
Assistant: Ticket T-01 đang mở.

$ python3 tools_demo.py missing
toolu_demo_01 error {"error": "ticket_not_found", "ticket_id": "T-99"}
Assistant: Không tìm thấy ticket T-99.
```

Quan sát trường `tool_use_id` và `is_error` trong lượt user. Thử thêm lời gọi T-02 vào cùng lượt hoặc giảm `max_rounds` và cho model giả tiếp tục yêu cầu tool. Test đã có ca cho cả hai tình huống. [Claude Platform Docs — Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)

## Bằng chứng hoàn thành

Lưu kết quả hai lượt Messages, báo cáo eval trước và sau khi sửa fixture và log hai nhánh tool. Chạy `python3 -m unittest -v` và kiểm dòng cuối là `OK`.
