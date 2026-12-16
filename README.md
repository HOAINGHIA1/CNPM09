# CNPM09 – Odoo 19 ERP Lab

Bài tập nhóm môn Công nghệ phần mềm (UTH). Nhóm dựng Odoo 19 Community bằng Docker, chạy thử các quy trình ERP cơ bản (mua hàng, bán hàng, kho) và viết hai addon nhỏ:

- `lab_equipment`: quản lý danh mục thiết bị CNTT.
- `lab_sale_extension`: thêm trường mã dự án vào báo giá của Sales.

## Thành viên

- Nguyễn Thành Đạt
- Trầm Hoài Nghĩa
- Dương Gia Huy
- Chiêm Quế Chi
- Hà Vũ Khang
- Phạm Ngọc Diểm

## Công nghệ

- Odoo 19.0 Community
- PostgreSQL 15
- Docker Desktop / Docker Compose
- Python, XML, CSV cho addon
- Git, GitHub, Jira

## Cấu trúc repo

```text
CNPM09/
├── addons/                  # addon tự viết, Odoo đọc thư mục này
├── config/
│   └── odoo.conf.example
├── docs/                    # tài liệu của nhóm
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
├── compose.yaml
└── README.md
```

Các addon và tài liệu sẽ được thêm vào dần theo từng issue trên Jira.

## Chạy thử trên máy

Cần cài sẵn Docker Desktop.

1. Clone repo về máy.
2. Tạo file `.env` từ file mẫu rồi đổi mật khẩu:
   - macOS / Linux / WSL: `cp .env.example .env`
   - Windows PowerShell: `Copy-Item .env.example .env`
3. Tạo file cấu hình Odoo từ file mẫu, đổi `admin_passwd` (khác mật khẩu DB):
   - macOS / Linux / WSL: `cp config/odoo.conf.example config/odoo.conf`
   - Windows PowerShell: `Copy-Item config/odoo.conf.example config/odoo.conf`
4. Chạy `docker compose up -d`.
5. Mở http://localhost:8069 và tạo database theo hướng dẫn trên màn hình.
6. Xem log nếu cần: `docker compose logs -f odoo`.

Dừng lại bằng `docker compose down`. Đừng thêm `-v` vì sẽ xóa luôn dữ liệu.

## Cách làm việc nhóm

- Jira (project `SCRUM`) dùng để phân công việc cho từng thành viên.
- Code quản lý trên GitHub: mỗi việc làm trên một branch riêng rồi tạo Pull Request vào `main`.
- Quy ước đặt tên branch và commit xem trong [CONTRIBUTING.md](CONTRIBUTING.md).

## Liên kết

- GitHub: https://github.com/nguyenthanhdat10042007-eng/CNPM09
- Jira: https://ut-team-pzszs0np.atlassian.net/jira/software/projects/SCRUM/boards/2/backlog
