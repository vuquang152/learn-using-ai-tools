# Gọi OpenRouter và đọc kết quả phân loại

**Đầu ra** là một request Chat Completions phân loại ticket giả, một phản hồi đã rút gọn để đối chiếu, và bằng chứng chương trình nhận diện lỗi giới hạn lượt gọi.

## 1. Đọc phản hồi mẫu

Chạy các khối lệnh lần lượt trong cùng một terminal Bash hoặc Zsh có `jq`. Bắt đầu bằng hàm đọc phản hồi Chat Completions. Hàm trả mã lỗi khi API báo lỗi hoặc nội dung văn bản trống.

```bash
read_response() {
  jq -e '
    (.error // .choices[0].error) as $api_error |
    if $api_error != null then
      error("OpenRouter \($api_error.code // "?"): \($api_error.message // "Lỗi API")")
    elif (.choices[0].message.content | type) != "string" then
      error("Phản hồi thiếu nội dung văn bản trong choices[0].message.content")
    elif (.choices[0].message.content | test("\\S") | not) then
      error("Nội dung phản hồi trống")
    else
      {
        id,
        model,
        provider,
        content: .choices[0].message.content,
        finish_reason: .choices[0].finish_reason,
        usage
      }
    end'
}
```

Chạy hàm với phản hồi mẫu. Ticket về hóa đơn bị tính hai lần có nhãn mong đợi `billing`.

```bash
sample_result=$(read_response <<'JSON'
{
  "id": "gen-example-offline",
  "model": "example/free-text-model:free",
  "provider": "Example Provider",
  "choices": [
    {
      "finish_reason": "stop",
      "message": {"role": "assistant", "content": "billing"}
    }
  ],
  "usage": {"prompt_tokens": 61, "completion_tokens": 1, "total_tokens": 62, "cost": 0}
}
JSON
)
printf '%s\n' "$sample_result"
printf '%s\n' "$sample_result" | jq -e '.content == "billing" and .finish_reason == "stop"'
```

Kết quả gồm JSON đã rút gọn và `true` khi nhãn và lý do dừng khớp kỳ vọng. `content` nằm trong `choices[0].message.content` của phản hồi gốc. `finish_reason` có giá trị `length` khi model dừng do chạm giới hạn token. [Đọc phản hồi từ OpenRouter](https://learn.openrouter.ai/courses/first-request/read-the-response)

## 2. Tạo ca lỗi có thể lặp lại

Chạy hàm với phản hồi mô phỏng lỗi 429.

```bash
read_response <<'JSON'
{
  "error": {
    "code": 429,
    "message": "Rate limit reached (offline example)",
    "metadata": {"limit_source": "openrouter_free_tier_per_minute"}
  }
}
JSON
printf 'exit=%s\n' "$?"
```

Kết quả mong đợi là thông báo chứa `OpenRouter 429` và mã thoát khác `0`. Khi tích hợp vào ứng dụng, kiểm tra trường `error` ngay cả khi HTTP là `200`, rồi chuyển lỗi sang nhánh cần xem xét. Với `429`, đọc `error.metadata.limit_source` nếu có, tôn trọng thời điểm được thử lại trong header nếu API cung cấp, rồi giới hạn số lần thử. Với `401`, kiểm tra tình trạng key. Với `402`, đọc chi tiết lỗi để phân biệt hết credit, chạm giới hạn key và giới hạn chi tiêu của các yêu cầu đang chạy. [Chẩn đoán lỗi](https://openrouter.ai/docs/api_reference/errors-and-debugging) · [Cách xử lý giới hạn lượt gọi](https://openrouter.ai/blog/llm-api-rate-limits/)

## 3. Gọi API bằng dữ liệu giả

Bước này cần `curl`, kết nối mạng và một API key OpenRouter. Tạo key riêng cho bài tập trong workspace của bạn và đặt giới hạn chi. Nhập key trong terminal Bash hoặc Zsh bằng `read` để ẩn giá trị khi nhập. [Trang API Keys](https://openrouter.ai/settings/keys) · [Tạo API key](https://learn.openrouter.ai/courses/first-request/create-an-api-key)

```bash
printf 'OpenRouter API key: '
IFS= read -r -s OPENROUTER_API_KEY
printf '\n'
```

Gửi request mẫu đến `POST /api/v1/chat/completions`. JSON gồm model, giới hạn token, chỉ dẫn và ticket giả. Lệnh ghi phản hồi vào thư mục tạm và in mã HTTP. Nếu `openrouter/free` hết khả năng phục vụ, xem danh mục và chọn một model chat còn khả dụng có biến thể `:free`. [Danh mục model](https://openrouter.ai/models) · [Chat Completions API](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)

```bash
request_body=$(cat <<'JSON'
{
  "model": "openrouter/free",
  "stream": false,
  "max_completion_tokens": 128,
  "messages": [
    {
      "role": "system",
      "content": "Phân loại ticket hỗ trợ. Dùng billing cho hóa đơn và thanh toán, technical cho lỗi kỹ thuật, other cho các trường hợp còn lại. Chỉ trả về đúng một nhãn viết thường."
    },
    {"role": "user", "content": "Hóa đơn tháng này bị tính hai lần."}
  ]
}
JSON
)
result_dir=$(mktemp -d)
printf 'Authorization: Bearer %s\n' "$OPENROUTER_API_KEY" | curl \
  --silent --show-error --max-time 45 \
  --header @- --header 'Content-Type: application/json' \
  --data-binary "$request_body" \
  --dump-header "$result_dir/headers.txt" \
  --output "$result_dir/response.json" --write-out 'HTTP %{http_code}\n' \
  https://openrouter.ai/api/v1/chat/completions
unset OPENROUTER_API_KEY
```

Khi có phản hồi HTTP, đọc JSON bằng `read_response < "$result_dir/response.json"`. Với ca thành công, đối chiếu nhãn và `finish_reason` như bước 1. Nếu nội dung trống và `finish_reason` trong JSON gốc là `length`, hãy thử một model chat khác có đầu ra ngắn phù hợp với bài tập. Ghi lại model và provider thực tế vì `openrouter/free` có thể chọn model khác ở lượt tiếp theo. Dùng `id` để đối chiếu với Logs và xem `usage.cost` trong phản hồi. [Logs](https://openrouter.ai/docs/guides/features/logs)

## Bằng chứng hoàn thành

Lưu request JSON, kết quả kiểm tra `true` và thông báo lỗi kèm mã thoát từ ca 429. Ghi rõ kết quả nào đến từ phản hồi mẫu và kết quả nào đến từ API. Nếu thực hiện bước 3, ghi thêm mã HTTP, `id`, model, provider, nhãn và chi phí sau khi đã bỏ secret khỏi mọi log lưu lại.

Để ứng dụng vào một form tiếp nhận ticket, dùng nhãn AI làm dữ liệu đầu vào cho quy tắc phân luồng và chuyển trường hợp lỗi hoặc nhãn ngoài danh sách sang kiểm tra thủ công. Thực hành luồng này trong [n8n](../04-n8n/04-ai-with-openrouter.md) hoặc quay về [lộ trình n8n](../04-n8n/README.md).

Đối chiếu nguồn ngày 02/12/2026.
