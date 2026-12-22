# Tuần 1 — Cổng G0: chốt bài toán

Mục tiêu tuần này không phải code xong, mà là biết rõ nhóm làm gì, làm được không và môi trường chạy được. Thầy chỉ duyệt khi có bằng chứng, nên mỗi người nộp sản phẩm bằng Pull Request.

## Giả định đang dùng

Nhóm chưa chốt phân hệ, hai ứng viên đang xét là **Dashboard** và **AI (RAG cục bộ)**. Nếu thầy đã giao sẵn một phân hệ thì bỏ phần việc của ứng viên còn lại.

## Phân công

| Người | Vai trò tuần 1 | File nhiệm vụ | Sản phẩm nộp |
| --- | --- | --- | --- |
| Trầm Hoài Nghĩa | Git, Jira, khung kiểm thử và bàn giao, hỏi thầy | [nghia.md](nghia.md) | Repo đã cập nhật, issue Jira, `docs/g0-chot-bai-toan.md`, `docs/khung-ma-tran-test.md`, `docs/bang-ban-giao.md` |
| Nguyễn Thành Đạt | Khung add-on và phân quyền Odoo | [dat.md](dat.md) | `docs/thiet-ke-addon.md`, hai add-on rỗng |
| Dương Gia Huy | Môi trường Odoo và chạy test | [huy.md](huy.md) | `docs/moi-truong.md` |
| Chiêm Quế Chi | Phân tích phân hệ Dashboard | [chi.md](chi.md) | `docs/phan-tich-dashboard.md` |
| Phạm Ngọc Diểm | Phân tích phân hệ AI | [diem.md](diem.md) | `docs/phan-tich-ai.md` |
| Hà Vũ Khang | Chuẩn AI và hạ tầng huấn luyện | [khang.md](khang.md) | `docs/checklist-chuan-ai.md`, `docs/ha-tang-huan-luyen.md` |

Phân công theo vai để có người phụ trách rõ ràng. Ai muốn đổi thì báo trưởng nhóm trước.

## Việc chung cho cả 6 người

1. Fork repo, clone bản fork về máy.
2. Thêm một dòng cấu hình máy của mình vào `docs/cau-hinh-may.md` và mở Pull Request. Đây cũng là lần tập quy trình fork + PR đầu tiên.
3. Đọc trước: `README_1.md` và `CUSTOMIZATION_GUIDE.md` của thầy. Trong repo các file này chưa có, hỏi trưởng nhóm để lấy bản.

## Tiêu chí hoàn thành tuần 1

- Mọi người đã có PR đầu tiên được merge.
- Ít nhất 3 máy chạy được Odoo bằng Docker.
- Có bảng truy vết yêu cầu và bảng khảo sát dữ liệu cho cả hai ứng viên.
- Trưởng nhóm đã hỏi thầy các câu ở [nghia.md](nghia.md) và ghi lại câu trả lời.
- `docs/tien-do.md` đã cập nhật mục Buổi 1.

## Hạn

Nộp PR trước buổi học tới ít nhất một ngày để trưởng nhóm kịp review và merge.
