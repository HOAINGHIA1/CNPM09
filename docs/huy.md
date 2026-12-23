# Nhiệm vụ tuần 1 — Dương Gia Huy (môi trường Odoo)

## Việc cần làm

- [ ] Fork và clone repo. Làm theo mục "Chạy Odoo" trong `README.md`, dựng được Odoo ở http://localhost:8069 và tạo database.
- [ ] Bật Developer Mode. Ghi lại version Odoo, version PostgreSQL, hệ điều hành, lượng RAM cấp cho Docker.
- [ ] Cài thử app Sales (`sale_management`) và Inventory. Ghi rõ cài được hay không, có báo lỗi gì.
- [ ] Trong Developer Mode, tìm XML ID thực tế của form báo giá (`sale.view_order_form`) và kiểm tra khớp với tài liệu. Ghi lại, không đoán từ tên menu.
- [ ] Khi Đạt có add-on `erp_sales_student`, chạy Update Apps List, cài add-on và xác nhận trường mới hiện trên báo giá.
- [ ] Tìm cách chạy test cho add-on trong Docker trên một database test riêng, không dùng database thật (xem mục 10.9 và 12.2 của PDF hướng dẫn Docker). Ghi lại lệnh chạy được và kết quả.
- [ ] Hướng dẫn ít nhất 2 bạn khác dựng được môi trường.
- [ ] Làm PR đầu tiên: thêm dòng cấu hình máy và tên GitHub.

## Sản phẩm nộp

`docs/moi-truong.md` gồm version, kết quả cài từng module, XML ID đã tìm được, lệnh chạy test và kết quả, ảnh chụp màn hình Odoo chạy.

## Đọc trước

Mục 10.8 đến 10.9 và 12.2 của PDF hướng dẫn Docker, mục 7 của `CUSTOMIZATION_GUIDE.md`.
