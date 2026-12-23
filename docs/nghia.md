# Nhiệm vụ tuần 1 — Trầm Hoài Nghĩa (Git, Jira, điều phối)

## Git

- [ ] Cập nhật repo theo bản mới: đổi `addons/` thành `custom_addons/`, thêm `.github/PULL_REQUEST_TEMPLATE.md`, cập nhật `README.md`, `CONTRIBUTING.md`, `compose.yaml`, thêm các file trong `docs/`. Xóa `addons/.gitkeep` và `docs/.gitkeep` cũ.
- [ ] Hướng dẫn 5 bạn còn lại fork, thêm remote `upstream`, tạo branch và mở PR (theo `CONTRIBUTING.md`).
- [ ] Review và merge các PR (chỉ trưởng nhóm được merge). Mỗi PR kiểm tra theo mẫu của thầy.
- [ ] Sau khi đã đẩy bản mới lên `main`, nhờ Đạt (chủ repo) bật bảo vệ nhánh `main`. Phải làm theo thứ tự này, vì bật bảo vệ trước thì không push thẳng được nữa.

## Jira

- [ ] Tạo issue tuần 1 cho từng người theo bảng trong `docs/tuan-1/README.md`, gán đúng người.
- [ ] Theo dõi và chuyển trạng thái issue khi PR được merge.

## Nội dung riêng: khung kiểm thử và bàn giao

- [ ] Đọc `AI_REQUIREMENTS_STANDARD.md` mục 6 (SYS-01 đến SYS-05, bộ ca tích hợp) và mục 8 (bộ bàn giao), cùng `PULL_REQUEST_TEMPLATE.md`.
- [ ] Viết `docs/khung-ma-tran-test.md`: bảng gồm mã ca, loại ca (bình thường, thiếu dữ liệu, không có quyền, nguồn đổi version, gửi lại trùng, model sập...), mô tả, kết quả mong đợi, task AI liên quan, trạng thái. Mục tiêu 30 ca cho mỗi chức năng AI, tuần này chỉ cần lập khung và mỗi nhóm ca có vài ví dụ viết bằng ngôn ngữ chung.
- [ ] Viết `docs/bang-ban-giao.md`: danh sách sản phẩm bàn giao cuối theo mục 8, kèm cột người phụ trách (để trống) và buổi dự kiến nộp theo `PROGRESS.md`.

## Việc nhỏ khác

- [ ] Hỏi thầy và ghi câu trả lời vào `docs/g0-chot-bai-toan.md`:
  - Nhóm thực hiện phân hệ nào, một hay nhiều phân hệ?
  - Với 8 tuần, có bắt buộc đủ 7 luồng và 2 model AI không, có được giảm phạm vi không?
  - Phần cứng: có máy hoặc GPU của trường không, hay dùng máy cá nhân?
  - Có phải dùng app ngoài Community không?
  - Thầy kiểm tra tiến độ hằng tuần bằng cách nào?
  - Nhóm có được dùng công cụ AI để hỗ trợ viết mã và tài liệu không, và khai báo ra sao?
- [ ] Chép kết luận từ báo cáo của các bạn vào `docs/g0-chot-bai-toan.md`.
- [ ] Cập nhật `PROGRESS.md` mục Tuần 1.
- [ ] Làm PR đầu tiên: thêm dòng cấu hình máy của mình.

## Sản phẩm nộp

Repo đã cập nhật, board Jira có issue tuần 1, `docs/g0-chot-bai-toan.md`, `docs/khung-ma-tran-test.md`, `docs/bang-ban-giao.md`.
