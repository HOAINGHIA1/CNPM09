# Nhiệm vụ tuần 1 — Hà Vũ Khang (chuẩn AI và hạ tầng huấn luyện)

## Việc cần làm

- [ ] Đọc `AI_REQUIREMENTS_STANDARD.md` và viết `docs/checklist-chuan-ai.md`: tóm tắt ngắn gọn bằng ngôn ngữ của nhóm các mục DATA-01 đến 04, EXP-01 đến 04, LOCAL-01 đến 03 và G0 đến G4. Phần SYS-01 đến 05 (ca tích hợp) do Nghĩa làm. Mỗi mục một dòng "phải nộp gì".
- [ ] Ghi bảng ngưỡng chất lượng (mục 5) cho các nhóm task liên quan: Forecast, Anomaly, Ranking, Grounded generation.
- [ ] Dựng thử môi trường Python để huấn luyện (venv, cài thư viện học máy), chạy được một ví dụ nhỏ trên máy mình. Ghi phiên bản Python và thư viện.
- [ ] Tìm hiểu cách chặn mạng khi chạy Docker (yêu cầu LOCAL: không được gọi ra Internet). Thử một mạng Docker nội bộ, chạy `scripts/egress_check.py` trong container và lưu kết quả JSON làm bằng chứng.
- [ ] Tổng hợp từ `docs/cau-hinh-may.md` các máy nào có GPU, đủ VRAM để fine-tune không.
- [ ] Làm PR đầu tiên: thêm dòng cấu hình máy của mình.

## Sản phẩm nộp

`docs/checklist-chuan-ai.md` và `docs/ha-tang-huan-luyen.md` gồm môi trường huấn luyện, cách chặn mạng đã thử, kết luận về phần cứng.

## Đọc trước

`AI_REQUIREMENTS_STANDARD.md` mục 2 (thế nào là tự build model) và mục 7 (không gọi API bên thứ ba).
