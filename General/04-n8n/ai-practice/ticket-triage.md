# Mẫu JSON workflow phân loại ticket

Sao chép nội dung khối JSON bên dưới vào một tệp cục bộ tên `ticket-triage.workflow.json`. Nhập tệp theo [bài phân loại ticket](../04-ai-with-openrouter.md#chạy-workflow-mô-phỏng).

```json
{
  "name": "Bài 04 — Phân loại ticket với OpenRouter (mô phỏng)",
  "nodes": [
    {
      "parameters": {},
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9701",
      "name": "Chạy tay",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        160
      ]
    },
    {
      "parameters": {
        "mode": "runOnceForEachItem",
        "jsCode": "const testCase = 'shipping';\nconst tickets = {\n  shipping: { ticketId: 'AI-1', message: 'Đơn hàng của tôi đã đến kho nào?' },\n  invalid_json: { ticketId: 'AI-2', message: 'Tôi cần bản sao hóa đơn.' },\n  rate_limit: { ticketId: 'AI-3', message: 'Tôi muốn kiểm tra phí vận chuyển.' },\n  other: { ticketId: 'AI-4', message: 'Tôi muốn góp ý về giao diện website.' },\n  unknown_category: { ticketId: 'AI-5', message: 'Tôi cần hỏi về khoản thanh toán.' },\n};\n\nif (!Object.hasOwn(tickets, testCase)) {\n  throw new Error('Ca kiểm thử không tồn tại: ' + testCase);\n}\n\nreturn { json: { testCase, ...tickets[testCase] } };"
      },
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9702",
      "name": "Chọn ticket",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        240,
        160
      ]
    },
    {
      "parameters": {
        "mode": "runOnceForEachItem",
        "jsCode": "const testCase = $json.testCase;\n\nif (testCase === 'rate_limit') {\n  return {\n    json: {\n      statusCode: 429,\n      headers: { 'retry-after': '60' },\n      body: { error: { code: 429, message: 'Rate limit exceeded (mock).' } },\n    },\n  };\n}\n\nconst replies = {\n  shipping: JSON.stringify({\n    category: 'shipping',\n    summary: 'Khách hỏi vị trí hiện tại của đơn hàng.',\n  }),\n  invalid_json: 'Đây là một hóa đơn.',\n  other: JSON.stringify({\n    category: 'other',\n    summary: 'Khách góp ý về giao diện website.',\n  }),\n  unknown_category: JSON.stringify({\n    category: 'refund',\n    summary: 'Khách hỏi về khoản thanh toán.',\n  }),\n};\n\nreturn {\n  json: {\n    statusCode: 200,\n    body: {\n      id: 'mock-' + testCase,\n      model: 'mock/ticket-triage',\n      choices: [{ finish_reason: 'stop', message: { content: replies[testCase] } }],\n      usage: { total_tokens: 70, cost: 0 },\n    },\n  },\n};"
      },
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9703",
      "name": "Mô phỏng OpenRouter",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        480,
        160
      ]
    },
    {
      "parameters": {
        "mode": "runOnceForEachItem",
        "jsCode": "const { ticketId } = $('Chọn ticket').first().json;\nconst { statusCode, headers, body } = $json;\nconst base = {\n  ticketId,\n  httpStatus: statusCode ?? null,\n  requestId: body?.id ?? null,\n  model: body?.model ?? null,\n  totalTokens: body?.usage?.total_tokens ?? null,\n  cost: body?.usage?.cost ?? null,\n};\n\nfunction review(reason, details = {}) {\n  return { json: { ...base, ...details, status: 'needs_review', reason } };\n}\n\nif (statusCode === 429) {\n  return review('rate_limit', { retryAfter: headers?.['retry-after'] ?? null });\n}\nif (!Number.isInteger(statusCode) || statusCode < 200 || statusCode >= 300) {\n  return review('http_error');\n}\nconst choice = body?.choices?.[0];\nif (body?.error || choice?.error || choice?.finish_reason !== 'stop') {\n  return review('model_error');\n}\nif (typeof choice.message?.content !== 'string' || !choice.message.content.trim()) {\n  return review('missing_content');\n}\n\nlet proposal;\ntry {\n  proposal = JSON.parse(choice.message.content);\n} catch {\n  return review('invalid_json');\n}\n\nconst { category, summary } = proposal ?? {};\nif (Object.keys(proposal ?? {}).length !== 2\n    || !['shipping', 'billing', 'other'].includes(category)\n    || typeof summary !== 'string' || !summary.trim()) {\n  return review('invalid_shape');\n}\n\nconst label = { category, summary: summary.trim() };\nif (category === 'other') {\n  return review('other_category', label);\n}\nreturn { json: { ...base, ...label, status: 'proposed' } };"
      },
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9704",
      "name": "Kiểm tra đề xuất",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        720,
        160
      ]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 2
          },
          "conditions": [
            {
              "id": "bff1c62e-9f14-4cec-ae6f-ee57bb6488b2",
              "leftValue": "={{ $json.status }}",
              "rightValue": "proposed",
              "operator": {
                "type": "string",
                "operation": "notEquals"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9705",
      "name": "Cần người duyệt?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [
        960,
        160
      ]
    },
    {
      "parameters": {},
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9706",
      "name": "Hàng đợi duyệt",
      "type": "n8n-nodes-base.noOp",
      "typeVersion": 1,
      "position": [
        1200,
        60
      ]
    },
    {
      "parameters": {},
      "id": "dbfe54e6-2a24-4a0d-9761-011407ae9707",
      "name": "Nhãn đề xuất",
      "type": "n8n-nodes-base.noOp",
      "typeVersion": 1,
      "position": [
        1200,
        260
      ]
    }
  ],
  "pinData": {},
  "connections": {
    "Chạy tay": {
      "main": [
        [
          {
            "node": "Chọn ticket",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Chọn ticket": {
      "main": [
        [
          {
            "node": "Mô phỏng OpenRouter",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Mô phỏng OpenRouter": {
      "main": [
        [
          {
            "node": "Kiểm tra đề xuất",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Kiểm tra đề xuất": {
      "main": [
        [
          {
            "node": "Cần người duyệt?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Cần người duyệt?": {
      "main": [
        [
          {
            "node": "Hàng đợi duyệt",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Nhãn đề xuất",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "active": false,
  "settings": {
    "executionOrder": "v1"
  },
  "tags": []
}
```
