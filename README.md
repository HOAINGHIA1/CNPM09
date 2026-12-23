# CNPM09 – Odoo 19 ERP Lab

Bài tập nhóm môn Công nghệ phần mềm (UTH). Nhóm dựng Odoo 19 Community bằng Docker, viết add-on tùy chỉnh theo bộ tài liệu của thầy và tự huấn luyện 2 chức năng AI chạy nội bộ (không gọi API bên ngoài).

- **Môn học:** Công nghệ phần mềm
- **Nhóm:** CNPM09
- **Phân hệ thực hiện:** chốt ở cổng G0 trong tuần 1 (hai ứng viên: Dashboard và AI), xem [PROGRESS.md](PROGRESS.md)

---

## 1. Thành viên và phân công

| STT | Họ tên | GitHub | Mảng phụ trách tuần 1 |
| --- | --- | --- | --- |
| 1 | Trầm Hoài Nghĩa | | Git, Jira, khung kiểm thử và bàn giao, làm việc với thầy |
| 2 | Nguyễn Thành Đạt | | Khung add-on và phân quyền Odoo |
| 3 | Dương Gia Huy | | Môi trường Odoo và chạy test |
| 4 | Chiêm Quế Chi | | Phân tích phân hệ Dashboard |
| 5 | Phạm Ngọc Diểm | | Phân tích phân hệ AI |
| 6 | Hà Vũ Khang | | Chuẩn AI và hạ tầng huấn luyện |

Nhiệm vụ chi tiết từng người xem trong [docs/tuan-1](docs/tuan-1/README.md).

---

## 2. Cấu trúc thư mục

```text
CNPM09/
├── .github/
│   ├── workflows/ci.yml          # chạy pytest và kiểm tra add-on cho mỗi PR
│   └── PULL_REQUEST_TEMPLATE.md  # mẫu PR của thầy
├── config/
│   └── odoo.conf.example         # mẫu cấu hình Odoo
├── custom_addons/                # add-on của nhóm (tạo khi có add-on đầu tiên)
├── docs/
│   ├── tuan-1/                   # nhiệm vụ và issue Jira của tuần 1
│   ├── cau-hinh-may.md           # cấu hình máy các thành viên
│   ├── g0-chot-bai-toan.md       # hồ sơ cổng G0
│   └── khai-bao-su-dung-ai.md    # nhật ký sử dụng công cụ AI
├── ml/
│   ├── mlcommon/
│   │   ├── manifest.py           # tạo manifest dataset kèm checksum
│   │   ├── metrics.py            # chỉ số đánh giá và khoảng tin cậy bootstrap
│   │   └── splits.py             # chia train/val/test, rolling-origin, kiểm tra rò rỉ
│   └── requirements.txt
├── scripts/
│   ├── check_addons.py           # kiểm tra manifest, Python, XML của add-on
│   └── egress_check.py           # thử kết nối ra Internet để lưu bằng chứng chạy offline
├── tests/ml/                     # test cho mlcommon và script kiểm tra add-on
├── .env.example
├── .gitignore
├── CONTRIBUTING.md
├── PROGRESS.md                   # tiến độ 8 tuần
├── compose.yaml
├── pytest.ini
└── README.md
```

---

## 3. Cài đặt và hướng dẫn chạy

### Chạy Odoo (cần Docker Desktop)

1. Fork repo về tài khoản của mình rồi clone bản fork.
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

### Chạy kiểm tra và công cụ (cần Python 3.12)

Chạy từ thư mục gốc của repo:

```bash
pip install -r ml/requirements.txt
pytest
python scripts/check_addons.py
python ml/mlcommon/manifest.py data/raw --name ten-dataset --source nguon --license giay-phep --collected-on 2026-12-22 --out ml/manifests/ten-dataset.json
python scripts/egress_check.py --out egress_report.json
```

- `pytest` chạy bộ test của `mlcommon` và của script kiểm tra add-on.
- `check_addons.py` kiểm tra mọi add-on trong `custom_addons/` (manifest, version 19.0, file khai báo có tồn tại, cú pháp Python, XML hợp lệ).
- `manifest.py` ghi checksum và số dòng của dataset vào file JSON. Dữ liệu thô nằm trong `data/` và không được đưa lên Git, chỉ commit file manifest.
- `egress_check.py` trả mã thoát 0 khi mọi kết nối ra ngoài đều bị chặn. Đây chỉ là một bằng chứng, việc chặn thật phải làm ở mức mạng Docker.

CI trên GitHub tự chạy `pytest` và `check_addons.py` cho mỗi Pull Request vào `main`.

---

## 4. Quy trình làm việc nhóm

- Jira (project `SCRUM`) dùng để phân công việc cho từng thành viên.
- Theo yêu cầu của thầy, chỉ trưởng nhóm được push, merge và tạo tag trên repo gốc. Các thành viên làm trên bản fork rồi gửi Pull Request.
- Quy ước chi tiết xem trong [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 5. Kế hoạch 8 tuần

| Tuần | Cổng | Nội dung |
| --- | --- | --- |
| 1 | G0 | Chốt phân hệ và phạm vi, dựng Odoo, khảo sát dữ liệu |
| 2 | G0 → G1 | Thầy duyệt G0, thu thập dữ liệu, add-on khung |
| 3 | G1 | Chia dữ liệu, kiểm tra rò rỉ, khóa protocol thực nghiệm |
| 4 | G2 | Baseline, luồng nghiệp vụ 4 và 5 |
| 5 | G2 | Huấn luyện model, ablation |
| 6 | G2 → G3 | Metric, phân tích lỗi, bắt đầu tích hợp |
| 7 | G3 | 30 ca tích hợp mỗi chức năng |
| 8 | G4 | Demo end-to-end, tái lập, bằng chứng chạy offline |

Chi tiết từng đầu việc xem tại [PROGRESS.md](PROGRESS.md).

---

## 6. Nguồn tham khảo và khai báo sử dụng AI

### Nguồn tham khảo

1. Bộ tài liệu Odoo của thầy: `README.md`, `REQUIREMENTS.md`, `CUSTOMIZATION_GUIDE.md`, `AI_REQUIREMENTS_STANDARD.md`, `REFERENCE_SOURCES.md`, `IMPLEMENTATION_AUDIT.md`, `PULL_REQUEST_TEMPLATE.md` và 4 file của từng phân hệ.
2. Odoo 19.0 Documentation. https://www.odoo.com/documentation/19.0/
3. Odoo ERP 19 Community, hướng dẫn triển khai Docker và phát triển module (tài liệu thầy cung cấp).

### Khai báo sử dụng AI

Nhóm có dùng công cụ AI để hỗ trợ. Nhật ký từng lần dùng xem tại [docs/khai-bao-su-dung-ai.md](docs/khai-bao-su-dung-ai.md). Đoạn tóm tắt cuối kỳ sẽ được viết lại vào mục này khi nộp bài.
