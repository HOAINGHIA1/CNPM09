# Quy ước làm việc nhóm

Jira (project `SCRUM`) dùng để phân công việc. Code và lịch sử thay đổi quản lý hoàn toàn trên GitHub theo các quy ước dưới đây.

1. Cập nhật `main` mới nhất trước khi tạo branch.
2. Đặt tên branch theo nội dung công việc:
   - `feature/<noi-dung>`
   - `fix/<loi>`
   - `docs/<tai-lieu>`
3. Mỗi commit làm một việc và có thông điệp rõ nghĩa, ví dụ: `thêm model thiết bị`.
4. Push branch và tạo Pull Request vào `main`. Mô tả ngắn đã làm gì, kiểm tra bằng cách nào, kèm ảnh hoặc log nếu có.
5. Nhờ ít nhất 1 bạn review. Thay đổi lớn thì không tự merge khi chưa có người xem.
6. Không commit `.env`, `config/odoo.conf`, mật khẩu, token, file backup hoặc dữ liệu thật.
7. Sửa code thì cập nhật luôn tài liệu và test liên quan.
