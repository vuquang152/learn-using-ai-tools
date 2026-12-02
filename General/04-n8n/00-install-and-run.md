# 00 — Cài và mở n8n

**Đầu ra** là một n8n editor bạn truy cập được và một lượt chạy tay trả về `{"status":"ready"}`. Chọn một cách triển khai, rồi làm bài kiểm tra ở cuối trang.

## A. Dùng n8n Cloud

1. Mở trang đăng ký n8n Cloud hoặc đăng nhập vào instance bạn đã được cấp. Kiểm tra điều kiện và thời hạn dùng thử trước khi đăng ký. [n8n Cloud](https://app.n8n.cloud/register) · [Hướng dẫn dùng thử](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial)
2. Mở editor từ Cloud console. Dùng URL của instance khi bài sau hỏi địa chỉ webhook.
3. Làm bài kiểm tra bên dưới ngay trong editor. Bạn có thể làm bài này bằng dữ liệu giả và các node tích hợp sẵn.

## B. Chạy cục bộ bằng Docker Compose

1. Cài và mở Docker Desktop trên macOS hoặc Windows. Trên Linux, cài Docker Engine và Compose v2. Chạy `docker info` và `docker compose version` để kiểm tra. [Cài Docker](https://docs.docker.com/get-docker/)
2. Tạo một thư mục riêng cho bài tập, rồi lưu mẫu sau thành `compose.yml` trong thư mục đó. Mẫu dùng một container n8n, cơ sở dữ liệu SQLite mặc định và cổng chỉ truy cập từ máy hiện tại. Phiên bản image được ghim để tái lập bài học.

```yaml
services:
  n8n:
    image: docker.io/n8nio/n8n:2.49.9
    ports:
      - "127.0.0.1:5678:5678"
    environment:
      TZ: Asia/Ho_Chi_Minh
      GENERIC_TIMEZONE: Asia/Ho_Chi_Minh
      N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS: "true"
    volumes:
      - n8n_data:/home/node/.n8n

volumes:
  n8n_data:
```

3. Từ thư mục chứa `compose.yml`, kiểm tra cấu hình, khởi động và xác nhận instance sẵn sàng. Nếu health check chưa trả `200`, đợi n8n khởi động xong rồi thử lại.

```bash
docker compose config --quiet
docker compose up -d
docker compose ps
curl -i http://127.0.0.1:5678/healthz/readiness
```

4. Mở `http://localhost:5678` trong trình duyệt và tạo tài khoản owner ở lần đầu. Lưu thông tin đăng nhập riêng. n8n dùng user management cho editor. Các biến `N8N_BASIC_AUTH_*` trong một số bài cũ đã bị loại bỏ khỏi cơ chế đăng nhập editor. [Hướng dẫn chuyển đổi n8n v1](https://docs.n8n.io/changelog/v10-migration-guide.md#mandatory-owner-account) · [Kiểm tra trạng thái n8n](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/monitor-n8n.md)
5. Sau bài học, dùng `docker compose stop` để dừng và `docker compose start` để tiếp tục. Volume `n8n_data` chứa cơ sở dữ liệu và khóa mã hóa của instance. Giữ volume khi cần dùng lại workflow và credentials. [Cài n8n bằng Docker](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker.md) · [Docker Compose cho n8n](https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose.md)

## C. Chạy n8n 2.x bằng npm

Dùng cách này khi bạn đã có Node.js tương thích và cần chạy n8n 2.x trên máy học. Tài liệu n8n ghi Node.js từ 20.19 đến 24.x. Từ n8n 3.0, self-host cần triển khai dựa trên Docker. [Cài n8n bằng npm](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-npm.md) · [Thay đổi trong n8n 3.0](https://docs.n8n.io/changelog/v30-breaking-changes.md) · [Phiên bản dùng trong bài](https://github.com/n8n-io/n8n/releases/tag/n8n%402.49.9)

```bash
node --version
N8N_LISTEN_ADDRESS=127.0.0.1 npx n8n@2.49.9
```

Lệnh trên dùng cú pháp Bash hoặc Zsh. Với PowerShell, đặt `$env:N8N_LISTEN_ADDRESS = "127.0.0.1"` trước khi chạy `npx n8n@2.49.9`. Mở `http://localhost:5678`, tạo tài khoản owner, rồi giữ terminal chạy trong lúc làm bài. Nhấn Ctrl+C để dừng.

## Nếu muốn triển khai trên VPS

VPS là hạ tầng để self-host. Dùng Docker Compose trên máy chủ và cấu hình theo yêu cầu vận hành. Trước khi nhận dữ liệu thật, cấu hình tên miền và HTTPS qua reverse proxy, đặt đúng URL webhook theo phiên bản, kiểm tra quyền truy cập, sao lưu dữ liệu cùng khóa mã hóa và thử khôi phục. Với quy trình vận hành cho đội ngũ, xem hướng dẫn PostgreSQL trong tài liệu Compose. Mẫu local ở trên dùng để học trên máy cá nhân. [Hướng dẫn self-host](https://docs.n8n.io/deploy/host-n8n.md) · [Webhook sau reverse proxy](https://docs.n8n.io/hosting/configuration/configuration-examples/webhook-url/)

## Kiểm tra editor bằng một workflow chạy tay

1. Tạo workflow mới và đặt tên `Learn n8n - First run`. Thêm **Manual Trigger**, rồi nối với **Edit Fields (Set)**.
2. Trong **Edit Fields**, chọn **Manual Mapping** và thêm field kiểu String tên `status`, giá trị `ready`.
3. Chọn **Execute Workflow**. Mở **Output** của **Edit Fields** ở chế độ JSON và kiểm tra có một item với `status: "ready"`.
4. Cố ý đổi tên field thành `state` rồi chạy lại. Execution vẫn có thể thành công, nhưng output đã sai tên trường đã định. Đổi lại thành `status` và xác nhận lần chạy sau đúng. Đây là cách kiểm một lỗi dữ liệu ngay cả khi node có dấu xanh.
5. Lưu workflow và giữ ảnh hoặc JSON đầu ra của hai ca. Nếu muốn lưu execution chạy tay để xem lại, kiểm tra **Save manual executions** trong **Workflow Settings**.

| Hiện tượng | Kiểm tra |
| --- | --- |
| Docker báo không kết nối được daemon | Mở Docker Desktop hoặc khởi động Docker Engine rồi chạy lại `docker info`. |
| Docker báo cổng `5678` đang được dùng | Đổi ánh xạ thành `127.0.0.1:5679:5678` và mở `http://localhost:5679`. Cổng trong container vẫn là `5678`. |
| Trình duyệt không mở được editor local | Xem `docker compose ps`, `docker compose logs n8n` hoặc terminal đang chạy npm. Kiểm tra lại cổng bằng `/healthz/readiness`. |
| Node chạy được nhưng output thiếu `status` | Mở lại **Edit Fields**, sửa tên field và chạy lại toàn bộ workflow. |

**Đạt khi** bạn có workflow đã lưu, một output sai do cố ý đổi tên trường và output đúng sau khi sửa. [Quickstart chính thức](https://docs.n8n.io/build-your-first-workflow.md) · [Workflow Settings](https://docs.n8n.io/workflows/settings/)

### Thử chạy theo lịch

Nhân bản workflow vừa tạo. Trong bản sao, thay **Manual Trigger** bằng **Schedule Trigger**, đặt khoảng chạy là **Minutes** và **Minutes Between Triggers** là `1`. Chọn **Publish**, đợi một lượt và mở **Executions** để xem output `status: "ready"` do lịch kích hoạt. Nếu chưa có lượt chạy, kiểm tra trạng thái publish và tùy chọn lưu execution thành công. Chọn **Unpublish** sau khi đã ghi lại kết quả. [Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) · [Publish workflow](https://docs.n8n.io/workflows/publish/)

Tiếp tục với [bài 01 — Trigger và luồng dữ liệu](./01-triggers-and-data.md).

Đối chiếu nguồn ngày 02/12/2026.
