# Tutorial — Tạo một skill có thể kiểm thử

## Mục tiêu

Đóng gói một workflow lặp lại thành skill tập trung vào một nhiệm vụ.

## Cấu trúc

```text
my-skill/
├── SKILL.md
├── references/   # tùy chọn
├── scripts/      # tùy chọn
└── assets/       # tùy chọn
```

`SKILL.md` cần `name`, `description` và hướng dẫn imperative. Description phải nói rõ khi nào dùng và khi nào không dùng; đây là dữ liệu quan trọng để host chọn skill.

## Thực hiện

1. Viết ba prompt nên trigger và ba prompt không nên trigger.
2. Mô tả input, các bước, output schema, verification và stop condition.
3. Chỉ thêm script khi cần hành vi deterministic; ưu tiên instruction nếu agent có thể thực hiện trực tiếp.
4. Đưa tài liệu dài vào `references/`, template vào `assets/`; giữ `SKILL.md` đủ ngắn để điều hướng.
5. Cài ở scope thử nghiệm, chạy sáu prompt, kiểm output và sửa description trước khi thêm nhiều nội dung.

## Đạt khi

Skill tập trung vào một job, trigger đúng test set, không chứa secret và người khác có thể dùng mà không cần giải thích miệng.

Nguồn: [ChatGPT Learn — Build skills](https://learn.chatgpt.com/docs/build-skills). Kiểm tra ngày 28/11/2026.

