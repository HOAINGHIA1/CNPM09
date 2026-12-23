# Khai báo sử dụng công cụ AI

Nhóm dùng công cụ AI để hỗ trợ làm bài. Mọi lần dùng ghi vào bảng dưới đây ngay khi dùng, không đợi đến cuối. Cuối kỳ phần này được tóm tắt vào mục "Khai báo sử dụng AI" của `README.md`.

## Quy tắc

1. Chỉ dùng AI để hỗ trợ (gợi ý, rà soát, soạn khung). Người nhận việc phải đọc, hiểu và tự chạy lại kết quả trước khi tạo Pull Request.
2. Không đưa mật khẩu, token, dữ liệu cá nhân hoặc dataset riêng vào công cụ AI.
3. Phần code, số liệu và kết quả huấn luyện trong báo cáo phải do nhóm tự chạy được. Không ghi kết quả chưa chạy.
4. Hai chức năng AI của đồ án phải do nhóm tự huấn luyện và chạy nội bộ, không gọi API bên thứ ba (xem `AI_REQUIREMENTS_STANDARD.md`). Quy tắc này nói về sản phẩm, không áp dụng cho việc dùng AI để hỗ trợ viết mã.

## Nhật ký sử dụng

| Ngày | Người dùng | Công cụ | Mục đích | File hoặc phần bị ảnh hưởng | Cách đã kiểm chứng | PR |
| --- | --- | --- | --- | --- | --- | --- |
| 22/12/2026 | Hoài Nghĩa | Claude (Anthropic) | Dựng khung repo, soạn nhiệm vụ tuần 1, viết thư viện `ml/mlcommon`, script kiểm tra và CI | Toàn bộ khung ban đầu của repo | Chạy `pytest` (25 test đạt) và `python scripts/check_addons.py` | PR đầu tiên |

## Mẫu đoạn khai báo cuối kỳ (đưa vào README)

> Nhóm có sử dụng công cụ AI (ghi tên công cụ) để hỗ trợ (ghi các việc đã dùng, ví dụ: rà soát lỗi biên, gợi ý cấu trúc script, soạn tài liệu). Toàn bộ mã nguồn, kết quả huấn luyện và số liệu đánh giá đều do các thành viên tự chạy lại, đối chiếu và kiểm chứng trước khi nộp. Chi tiết xem `docs/khai-bao-su-dung-ai.md`.
