# BÁO CÁO TRIỂN KHAI MÔI TRƯỜNG ODOO

## 1. Thông tin sinh viên

- Họ và tên: Dương Gia Huy
- Nhóm: CNPM09
- Nhiệm vụ: Triển khai môi trường Odoo và khảo sát kỹ thuật
- Giai đoạn: 1

## 2. Mục tiêu

- Xây dựng môi trường Odoo phục vụ bài tập lớn.
- Tìm hiểu cấu trúc và chức năng của các module mua hàng.
- Khảo sát Model, Form View, List View và External ID.
- Chuẩn bị nền tảng cho việc phát triển add-on tùy chỉnh.

## 3. Môi trường triển khai

| Thành phần | Thông tin |
|---|---|
| Odoo | Odoo 19 Community (theo cấu hình dự án) |
| Công cụ triển khai | Docker Desktop |
| Cơ sở dữ liệu | PostgreSQL |
| Database phát triển | odoo_purchase_dev |
| Hệ điều hành | Windows |
| Địa chỉ truy cập | http://localhost:8069 |
| Developer Mode | Đã kích hoạt |
| Phiên bản PostgreSQL | Cần bổ sung |
| RAM cấp cho Docker | Cần bổ sung |

## 4. Kết quả cài đặt module

| Module | Technical Name | Kết quả |
|---|---|---|
| Purchase | purchase | Thành công |
| Inventory | stock | Thành công |
| Invoicing | account | Thành công |
| Purchase Stock | purchase_stock | Thành công |

Các module đã được truy cập và khảo sát trên môi trường Odoo cục bộ.

## 5. Khảo sát chức năng

### 5.1. Purchase

- Khảo sát danh sách yêu cầu báo giá (RFQ).
- Khảo sát biểu mẫu yêu cầu báo giá.
- Khảo sát danh sách đơn mua hàng (Purchase Order).
- Tìm hiểu cấu trúc XML của giao diện mua hàng.

### 5.2. Inventory

- Khảo sát danh sách phiếu nhập kho (Receipts).
- Khảo sát biểu mẫu phiếu nhập kho.
- Tìm hiểu cấu trúc giao diện quản lý nhập hàng.

### 5.3. Invoicing

- Khảo sát danh sách hóa đơn nhà cung cấp.
- Khảo sát biểu mẫu Vendor Bill.
- Tìm hiểu cấu trúc giao diện hóa đơn.

## 6. Tổng hợp Model và External ID

| Giao diện | Model | View Type | External ID |
|---|---|---|---|
| RFQ Form | purchase.order | Form | purchase.purchase_order_form |
| RFQ List | purchase.order | List | purchase.purchase_order_kpis_tree |
| Purchase Order Form | purchase.order | Form | purchase.purchase_order_form |
| Purchase Order List | purchase.order | List | purchase.purchase_order_view_tree |
| Receipt Form | stock.picking | Form | stock.view_picking_form |
| Receipt List | stock.picking | List | stock.vpicktree |
| Vendor Bill Form | account.move | Form | account.view_move_form |
| Vendor Bill List | account.move | List | account.view_in_invoice_bill_tree |

Các External ID được xác định trực tiếp thông qua Developer Mode trên Odoo.

RFQ Form và Purchase Order Form sử dụng chung một Form View.

## 7. Hình ảnh minh chứng

Các hình ảnh đã thu thập:

- Giao diện danh sách RFQ.
- Thông tin RFQ Form View.
- Thông tin RFQ List View.
- Thông tin Purchase Order List View.
- Thông tin Receipt Form View.
- Thông tin Receipt List View.
- Thông tin Vendor Bill Form View.
- Thông tin Vendor Bill List View.

Hình ảnh sẽ được bổ sung vào repository.

## 8. Kết quả giai đoạn 1

- [x] Triển khai môi trường Odoo bằng Docker.
- [x] Tạo database phát triển.
- [x] Kích hoạt Developer Mode.
- [x] Cài đặt các module phục vụ mua hàng.
- [x] Khảo sát Form View và List View.
- [x] Xác định Model và External ID.
- [x] Thu thập hình ảnh minh chứng.
- [ ] Bổ sung đầy đủ thông số môi trường.
- [ ] Đưa hình ảnh minh chứng lên GitHub.
- [ ] Cài đặt và kiểm thử add-on tùy chỉnh.
- [ ] Kiểm thử trên database riêng.
- [ ] Hoàn tất Pull Request.

## 9. Kế hoạch giai đoạn tiếp theo

- Tìm hiểu cấu trúc add-on tùy chỉnh.
- Nghiên cứu cơ chế kế thừa Model và View.
- Phối hợp với các thành viên phát triển add-on.
- Kiểm tra khả năng tích hợp module.
- Thực hiện kiểm thử trên database riêng.
- Hoàn thiện tài liệu kỹ thuật.

## 10. Kết luận

Giai đoạn 1 đã thiết lập được môi trường Odoo phục vụ phát triển và khảo sát các giao diện liên quan đến quy trình mua hàng, nhập kho và hóa đơn nhà cung cấp.

Các thông tin Model và External ID thu thập được là cơ sở cho việc phát triển và kế thừa giao diện trong các giai đoạn tiếp theo.

Trạng thái chung: In Progress.
---

## Phụ lục: Hình ảnh minh chứng

### 1. Môi trường Docker

![Docker Containers](images/huy/docker-containers.png)

### 2. Cài đặt module Purchase và Inventory

![Purchase và Inventory](images/huy/purchase-inventory-installed.png)

### 3. RFQ Form

![RFQ Form](images/huy/xml-id-rfq-form.png)

### 4. RFQ List

![RFQ List](images/huy/xml-id-rfq-list.png)

### 5. Purchase Order Form

![Purchase Order Form](images/huy/xml-id-purchase-order-form.png.png)

### 6. Purchase Order List

![Purchase Order List](images/huy/xml-id-purchase-order-list.png.webp)

### 7. Receipt Form

![Receipt Form](images/huy/xml-id-receipt-form.png)

### 8. Receipt List

![Receipt List](images/huy/xml-id-receipt-list.png)

### 9. Vendor Bill Form

![Vendor Bill Form](images/huy/xml-id-vendor-bill-form.png)

### 10. Vendor Bill List

![Vendor Bill List](images/huy/xml-id-vendor-bill-list.png)
