# Thực hành P2P trên Odoo 19 Community

Ngày 30/12/2026 · CNPM09 · Môi trường Docker · Purchase, Inventory, Invoicing

**Kết quả.** Đơn mua P00003 của Công ty TNHH Minh Khang đã nhận đủ 20 chuột Logitech M185. Hóa đơn BILL/2026/12/0001 có tổng giá trị **3.960.000 đồng** và trạng thái **Paid**. Toàn bộ giao dịch sử dụng dữ liệu mô phỏng trong Odoo.

## 1. Thiết lập nhà cung cấp và sản phẩm

Trong **Purchase → Orders → Vendors**, tạo hai nhà cung cấp dạng Company để lấy báo giá cho cùng một mặt hàng.

![Hai nhà cung cấp An Phát và Minh Khang](images/p2p/01-nha-cung-cap.png)

Trong **Products → Products**, tạo Chuột Logitech M185, mã M185, loại Goods. Bật Purchase và Track Inventory để theo dõi nhập kho. Ảnh đầu ghi lại thông tin sản phẩm trước khi bật theo dõi tồn kho. Nhật ký ở ảnh tiếp theo xác nhận Track Inventory đã chuyển từ No sang Yes.

![Thông tin ban đầu của sản phẩm M185](images/p2p/02-san-pham.png)

![Nhật ký bật theo dõi tồn kho cho M185](images/p2p/03-theo-doi-kho.png)

Tại tab **Purchase**, khai báo đơn giá theo từng nhà cung cấp. Giá áp dụng từ 1 chiếc, thời gian giao hàng 3 ngày. Chọn **On received quantities** để lập hóa đơn theo số lượng thực nhận.

![Đơn giá hai nhà cung cấp và chính sách lập hóa đơn](images/p2p/04-gia-mua.png)

## 2. Lập và so sánh hai yêu cầu báo giá

Tạo yêu cầu báo giá (RFQ) P00002 cho An Phát tại **Orders → Requests for Quotation**. Nhập số lượng 20 và thuế mua 10%.

![P00002 của An Phát có tổng tiền 4.400.000 đồng](images/p2p/05-an-phat.png)

Từ tab **Alternatives** của P00002, chọn **Create Alternative**, nhập thông tin Minh Khang và cùng số lượng M185. Chọn **Save & Close** để lưu báo giá thứ hai.

![Thông tin báo giá Minh Khang trước khi lưu](images/p2p/06-minh-khang.png)

Chọn **Compare Product Lines** và mở nhóm M185 để đối chiếu hai dòng hàng. Cột Total trong màn hình so sánh hiển thị giá trị trước thuế.

| Tiêu chí | An Phát | Minh Khang |
| --- | ---: | ---: |
| Mã RFQ | P00002 | P00003 |
| Số lượng | 20 | 20 |
| Đơn giá (đồng) | 200.000 | 180.000 |
| Tiền hàng (đồng) | 4.000.000 | 3.600.000 |
| VAT 10% (đồng) | 400.000 | 360.000 |
| Tổng sau thuế (đồng) | 4.400.000 | **3.960.000** |
| Giao dự kiến | 02/01/2027, 01:39 | 02/01/2027, 01:44 |

![So sánh hai báo giá theo sản phẩm M185](images/p2p/07-so-sanh.png)

**Chọn Minh Khang.** Hai bên cùng dự kiến giao ngày 02/01/2027. Minh Khang giao muộn hơn 5 phút theo lịch dự kiến và có giá thấp hơn 20.000 đồng mỗi chiếc. Với 20 chiếc, tổng chi phí giảm 400.000 đồng trước thuế và **440.000 đồng sau thuế (10%)**. Số lượng 40 ở dòng tổng là tổng của hai phương án, nhu cầu mua thực tế là 20 chiếc.

## 3. Xác nhận đơn mua và nhận hàng

Chọn **Choose** trên dòng P00003, mở báo giá Minh Khang và nhấn **Confirm Order**. Khi Odoo hỏi cách xử lý phương án còn lại, chọn **Cancel Alternatives**. P00003 chuyển thành Purchase Order. Trước khi nhận hàng, Received và Billed đều bằng 0.

![Đơn P00003 trước khi nhận hàng](images/p2p/08-don-mua.png)

Trên P00003, chọn **Receive**, kiểm tra số lượng 20 và xác nhận bằng **Validate**. Đơn mua sau khi nhận hàng hiển thị **Received = 20** và **Billed = 0**. Đây là thời điểm hàng đã về kho và chưa lập hóa đơn.

![Đơn mua ghi nhận đủ 20 chiếc từ Minh Khang](images/p2p/09-da-nhan.png)

Tại **Inventory → Products → Products**, tìm mã M185. Chỉ số **On hand = 20** khớp với số lượng đã nhận.

![Tồn kho thực tế của M185](images/p2p/10-ton-kho.png)

## 4. Lập hóa đơn từ đơn mua

Vào **Invoicing → Vendors → Bills → New**, chọn Minh Khang và dùng **Auto-Complete** để lấy dữ liệu từ P00003. Nhập tham chiếu HD-MK-001, ngày hóa đơn 30/12/2026 và chọn **Confirm** sau khi đối chiếu.

Hóa đơn **BILL/2026/12/0001** chuyển sang Posted. Tiền hàng là 20 × 180.000 = 3.600.000 đồng. Cộng 360.000 đồng VAT, số tiền phải trả là 3.960.000 đồng, khớp với P00003.

![Hóa đơn đã ghi sổ có liên kết với P00003 và số tiền còn phải trả](images/p2p/11-hoa-don.png)

## 5. Ghi nhận thanh toán

Trên hóa đơn, chọn **Pay**. Kiểm tra sổ Bank, phương thức Manual Payment, nội dung HD-MK-001 và số tiền 3.960.000 đồng, sau đó chọn **Create Payment**.

![Thông tin thanh toán mô phỏng ngày 30/12/2026](images/p2p/12-thong-tin-thanh-toan.png)

Odoo hiển thị **Payments 1**. Nhật ký ghi nhận trạng thái thanh toán chuyển từ Not Paid sang Paid. Có thể truy ngược từ hóa đơn về P00003 qua nút **Purchases**.

![Hóa đơn có nhãn PAID và một khoản thanh toán](images/p2p/13-da-thanh-toan.png)
