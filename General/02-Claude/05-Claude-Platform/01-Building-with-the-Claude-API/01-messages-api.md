# 01 · Messages API

**Đầu ra** là script Python gửi ticket thử nghiệm, giữ lịch sử hội thoại và lưu kết quả kiểm định.

## Thực hành trong repo

Trong thư mục `practice/`, chạy `python3 messages_demo.py`. Kết quả gồm hai lượt `technical`, với bằng chứng lần lượt là “Lỗi khi tải tệp” và “PDF”. Mở `converse()` để xem lịch sử được gửi lại. Chạy `python3 -m unittest -v test_practice.MessagesTests` để kiểm lịch sử, JSON sai, phản hồi bị cắt và bằng chứng thiếu. [Hướng dẫn chạy giả lập và gọi API thật](./practice/README.md#bài-01--messages-api)

## Thử thêm với API thật

1. Tạo virtual environment, cài SDK `anthropic` và thiết lập `ANTHROPIC_API_KEY` theo quickstart. Đặt `CLAUDE_MODEL` thành model ID bạn có quyền dùng.
2. Chạy ví dụ dưới đây. Đọc các content block kiểu text và ghi `stop_reason` vào log thử nghiệm.

```python
import os

from anthropic import Anthropic

client = Anthropic()
history = [{"role": "user", "content": "Trang báo lỗi khi tải tệp."}]
response = client.messages.create(
    model=os.environ["CLAUDE_MODEL"],
    max_tokens=256,
    system="Classify the support ticket. Use billing, technical, or needs_clarification.",
    messages=history,
)
for block in response.content:
    if block.type == "text":
        print(block.text)
```

3. Thêm câu trả lời vào lịch sử với role `assistant`, sau đó thêm lượt `user` “Lỗi chỉ xảy ra với PDF”. Gửi lại lịch sử và kiểm Claude hiểu đây là cùng ticket.
4. Thử streaming theo hướng dẫn SDK. Chỉ kiểm schema sau khi nhận đủ kết quả. Với structured output, đặt schema cho `label` và `evidence`, rồi kiểm lại kiểu và enum ở ứng dụng. Thử temperature khi model hỗ trợ và ghi kết quả trên cùng đầu vào.
5. Thử đầu vào rỗng và một phản hồi giả bị cắt hoặc sai định dạng. Ghi lỗi phân tích riêng với lỗi xác thực hoặc lỗi API.

**Đạt khi** ticket mẫu ra `technical`, lượt sau giữ đúng ngữ cảnh, và ứng dụng phát hiện được phản hồi thiếu hoặc sai schema. [Claude Platform Docs — Quickstart](https://platform.claude.com/docs/en/get-started) · [Messages API Python](https://platform.claude.com/docs/en/api/python/messages/create)
