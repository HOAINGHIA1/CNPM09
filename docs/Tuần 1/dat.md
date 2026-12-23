# Nhiệm vụ tuần 1 — Nguyễn Thành Đạt (khung add-on chung và add-on thực hành)

## Việc cần làm

- [ ] Đọc `CUSTOMIZATION_GUIDE.md` mục 2 đến 5.
- [ ] Viết `docs/thiet-ke-addon.md`, áp dụng cho mọi phân hệ, gồm:
  - Cấu trúc thư mục add-on và manifest mẫu cho Odoo 19.
  - Thứ tự nạp file: group → ACL → record rule → view.
  - Cách kế thừa model và view native (`_inherit`, `inherit_id`, `xpath`).
  - Cách thiết lập group, ACL và record rule, và vì sao không dùng `sudo()` để né lỗi quyền.
  - Các điểm riêng của Odoo 19 cần nhớ (`privilege_id` của `res.groups`, `models.Constraint`, không chép `attrs` hay `states` từ bản cũ).
- [ ] Tạo add-on thực hành `custom_addons/erp_sales_student` theo đúng ví dụ ở mục 2 và 3 của `CUSTOMIZATION_GUIDE.md` (thêm trường ghi chú vào báo giá), kèm một test `TransactionCase`. Thư mục `custom_addons/` chưa có trong repo nên tạo luôn.
- [ ] Chạy `python scripts/check_addons.py` để kiểm tra manifest và cú pháp, rồi nhờ Huy cài và chạy test trong Odoo.
- [ ] Sau khi Nghĩa báo đã đẩy bản mới lên `main`, bật bảo vệ nhánh `main` (nếu Nghĩa chưa bật). Phần này chỉ cần làm khi Nghĩa nhờ.
- [ ] Làm PR đầu tiên: thêm dòng cấu hình máy và tên GitHub.

## Sản phẩm nộp

`docs/thiet-ke-addon.md` và add-on `custom_addons/erp_sales_student`.

## Lưu ý

Tài liệu của thầy ghi rõ các đoạn mã mẫu chưa được cài thử trong Odoo, nên chỗ nào chưa chắc thì ghi "chưa xác minh". Add-on này chỉ để thực hành và kiểm tra quy trình, sau này sẽ thay bằng add-on của phân hệ thật.
