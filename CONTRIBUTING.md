# Quy ước làm việc nhóm

Jira (project `SCRUM`) dùng để phân công việc. Code và tài liệu quản lý trên GitHub theo quy trình fork + Pull Request. Chỉ trưởng nhóm được push, merge và tạo tag trên repo gốc.

## Quy trình cho thành viên

1. Fork repo gốc về tài khoản của mình, clone bản fork về máy.
2. Thêm repo gốc làm remote `upstream`: `git remote add upstream https://github.com/HOAINGHIA1/CNPM09.git`
3. Trước mỗi việc mới: `git fetch upstream`, rồi tạo branch từ `upstream/main`:
   - `feature/<noi-dung>`
   - `fix/<loi>`
   - `docs/<tai-lieu>`
4. Mỗi commit làm một việc và có thông điệp rõ nghĩa, ví dụ: `thêm bảng truy vết yêu cầu Dashboard`.
5. Push branch lên bản fork của mình, mở Pull Request vào `main` của repo gốc. Mẫu PR sẽ tự hiện, điền đủ các mục và ghi rõ phần chưa hoàn thành.
6. Trưởng nhóm review và merge. Không ai khác push trực tiếp vào repo gốc.

## Quy ước chung

- Không commit `.env`, `config/odoo.conf`, mật khẩu, token, dữ liệu cá nhân, dataset riêng hoặc file trọng số model lớn.
- Không sửa core của Odoo và không dùng `sudo()` để né lỗi quyền.
- Add-on đặt trong `custom_addons/erp_<ten_phan_he>_student`.
- Sửa code thì cập nhật luôn tài liệu và test liên quan.
- Mỗi tuần cập nhật `PROGRESS.md` trước buổi học.
- Chạy `pytest` và `python scripts/check_addons.py` trước khi tạo Pull Request, CI cũng chạy hai lệnh này.
- Có dùng công cụ AI thì ghi vào `docs/khai-bao-su-dung-ai.md`.
