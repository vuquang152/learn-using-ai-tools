# Mẫu workflow n8n cho bài 01 và 02

Sao chép phần bên trong khối mã JSON của từng mẫu vào tệp `.json` trên máy. Trong n8n, mở một workflow mới, chọn `⋯` → **Import from File** và chọn tệp vừa lưu. Sau khi import, thực hiện các bước ở [bài 01](../01-triggers-and-data.md) hoặc [bài 02](../02-api-and-control-flow.md). [Hướng dẫn import và export của n8n](https://docs.n8n.io/workflows/export-import/).

## 01 — Normalize sample tickets

Tên tệp khi lưu là `01-normalize-tickets.workflow.json`.

```json
{
  "name": "01 - Normalize sample tickets",
  "nodes": [
    {
      "parameters": {},
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000001",
      "name": "Start manually"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "{\n  \"tickets\": [\n    {\n      \"id\": \"A-1\",\n      \"priority\": \" HIGH \"\n    },\n    {\n      \"id\": \"A-2\",\n      \"priority\": \"low\"\n    }\n  ]\n}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        240,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000002",
      "name": "Load sample tickets"
    },
    {
      "parameters": {
        "fieldToSplitOut": "tickets",
        "include": "noOtherFields",
        "options": {}
      },
      "type": "n8n-nodes-base.splitOut",
      "typeVersion": 1,
      "position": [
        480,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000003",
      "name": "Split tickets"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "={{ { id: $json.id ?? '', priority: typeof $json.priority === 'string' ? ($json.priority.trim().toLowerCase() || 'unknown') : 'unknown' } }}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        720,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000004",
      "name": "Normalize tickets"
    }
  ],
  "pinData": {},
  "connections": {
    "Start manually": {
      "main": [
        [
          {
            "node": "Load sample tickets",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Load sample tickets": {
      "main": [
        [
          {
            "node": "Split tickets",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Split tickets": {
      "main": [
        [
          {
            "node": "Normalize tickets",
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
  }
}
```

## 02 — Mock ticket lookup

Tên tệp khi lưu là `02-ticket-lookup-mock.workflow.json`.

```json
{
  "name": "02 - Mock ticket lookup",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "GET",
        "path": "learn-n8n-ticket-lookup",
        "responseMode": "responseNode",
        "options": {}
      },
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [
        0,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000021",
      "name": "Receive lookup",
      "webhookId": "9037e827-7106-46d0-aa95-000000000121"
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
              "id": "9037e827-7106-46d0-aa95-000000000122",
              "leftValue": "={{ $json.query.mode === 'timeout' }}",
              "rightValue": "",
              "operator": {
                "type": "boolean",
                "operation": "true",
                "singleValue": true
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [
        240,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000022",
      "name": "Simulate delay?"
    },
    {
      "parameters": {
        "resume": "timeInterval",
        "amount": 3,
        "unit": "seconds"
      },
      "type": "n8n-nodes-base.wait",
      "typeVersion": 1.1,
      "position": [
        480,
        -100
      ],
      "id": "9037e827-7106-46d0-aa95-000000000023",
      "name": "Wait three seconds",
      "webhookId": "9037e827-7106-46d0-aa95-000000000123"
    },
    {
      "parameters": {
        "respondWith": "json",
        "responseBody": "={{ $json.query.id === 'A-1' ? { id: 'A-1', team: 'support' } : { id: $json.query.id ?? '', error: 'not_found' } }}",
        "options": {
          "responseCode": "={{ $json.query.id === 'A-1' ? 200 : 404 }}"
        }
      },
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1.4,
      "position": [
        720,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000024",
      "name": "Reply to lookup"
    }
  ],
  "pinData": {},
  "connections": {
    "Receive lookup": {
      "main": [
        [
          {
            "node": "Simulate delay?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Simulate delay?": {
      "main": [
        [
          {
            "node": "Wait three seconds",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Reply to lookup",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Wait three seconds": {
      "main": [
        [
          {
            "node": "Reply to lookup",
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
  }
}
```

## 02 — Look up sample tickets

Tên tệp khi lưu là `02-look-up-tickets.workflow.json`.

```json
{
  "name": "02 - Look up sample tickets",
  "nodes": [
    {
      "parameters": {},
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000011",
      "name": "Start manually"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "{\n  \"tickets\": [\n    {\n      \"id\": \"A-1\",\n      \"priority\": \" HIGH \"\n    },\n    {\n      \"id\": \"A-2\"\n    }\n  ]\n}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        240,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000012",
      "name": "Load sample tickets"
    },
    {
      "parameters": {
        "fieldToSplitOut": "tickets",
        "include": "noOtherFields",
        "options": {}
      },
      "type": "n8n-nodes-base.splitOut",
      "typeVersion": 1,
      "position": [
        480,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000013",
      "name": "Split tickets"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "={{ { id: $json.id ?? '', priority: typeof $json.priority === 'string' ? ($json.priority.trim().toLowerCase() || 'unknown') : 'unknown' } }}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        720,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000014",
      "name": "Normalize tickets"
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
              "id": "9037e827-7106-46d0-aa95-000000000115",
              "leftValue": "={{ typeof $json.id === 'string' && $json.id.trim() !== '' && ['high', 'low'].includes($json.priority) }}",
              "rightValue": "",
              "operator": {
                "type": "boolean",
                "operation": "true",
                "singleValue": true
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [
        960,
        0
      ],
      "id": "9037e827-7106-46d0-aa95-000000000015",
      "name": "Valid ticket?"
    },
    {
      "parameters": {
        "method": "GET",
        "url": "http://127.0.0.1:5678/webhook/learn-n8n-ticket-lookup",
        "sendQuery": true,
        "queryParameters": {
          "parameters": [
            {
              "name": "id",
              "value": "={{ $json.id }}"
            }
          ]
        },
        "options": {
          "timeout": 5000
        }
      },
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [
        1200,
        -100
      ],
      "id": "9037e827-7106-46d0-aa95-000000000016",
      "name": "Look up ticket"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "={{ { id: $('Normalize tickets').item.json.id, priority: $('Normalize tickets').item.json.priority, status: 'looked_up', team: $json.team } }}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1440,
        -100
      ],
      "id": "9037e827-7106-46d0-aa95-000000000017",
      "name": "Record lookup result"
    },
    {
      "parameters": {
        "mode": "raw",
        "jsonOutput": "={{ { id: $json.id, priority: $json.priority, status: 'needs_input' } }}",
        "options": {}
      },
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        1200,
        100
      ],
      "id": "9037e827-7106-46d0-aa95-000000000018",
      "name": "Mark needs input"
    }
  ],
  "pinData": {},
  "connections": {
    "Start manually": {
      "main": [
        [
          {
            "node": "Load sample tickets",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Load sample tickets": {
      "main": [
        [
          {
            "node": "Split tickets",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Split tickets": {
      "main": [
        [
          {
            "node": "Normalize tickets",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Normalize tickets": {
      "main": [
        [
          {
            "node": "Valid ticket?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Valid ticket?": {
      "main": [
        [
          {
            "node": "Look up ticket",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Mark needs input",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Look up ticket": {
      "main": [
        [
          {
            "node": "Record lookup result",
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
  }
}
```
