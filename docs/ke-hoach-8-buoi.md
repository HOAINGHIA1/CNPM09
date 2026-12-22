# Kế hoạch 8 buổi (đề xuất)

Mỗi buổi là một tuần, thầy kiểm tra tiến độ hằng tuần. Kế hoạch bám 5 cổng G0 đến G4 trong bộ tài liệu của thầy và sẽ chỉnh lại sau khi chốt phạm vi ở G0.

| Buổi | Cổng | Mục tiêu chính | Kết quả để trình thầy |
| --- | --- | --- | --- |
| 1 | G0 | Chốt phân hệ và phạm vi với thầy, dựng Odoo chạy được, khảo sát dữ liệu và phần cứng, lập bảng truy vết yêu cầu | `docs/g0-chot-bai-toan.md`, Odoo chạy trên máy cả nhóm, bảng truy vết |
| 2 | G0 → G1 | Thầy duyệt G0. Bắt đầu thu thập dữ liệu, viết hướng dẫn gán nhãn. Add-on khung cài được (manifest, group, ACL) | Dataset manifest bản nháp, add-on khung cài được |
| 3 | G1 | Chia train/validation/test, kiểm tra rò rỉ dữ liệu, khóa `experiment_protocol.md` trước khi train. Làm các luồng nghiệp vụ 1–3 | Báo cáo chia dữ liệu, protocol đã khóa |
| 4 | G2 | Chạy 2 baseline cho cả 2 task AI. Làm các luồng nghiệp vụ 4–5 | Kết quả baseline |
| 5 | G2 | Huấn luyện model của cả 2 task, lưu checkpoint, chạy ablation | Train log, checkpoint, bảng ablation |
| 6 | G2 → G3 | Hoàn thiện metric, khoảng tin cậy, phân tích 20 lỗi mỗi task. Bắt đầu tích hợp vào Odoo (queue, quyền) | `AI_MODEL_CARD.md`, báo cáo metric |
| 7 | G3 | 30 ca tích hợp cho mỗi chức năng, kiểm tra quyền, idempotency, model sập, install/upgrade | Ma trận test, kết quả test |
| 8 | G4 | Demo đủ 7 luồng, tái lập từ checkout sạch, bằng chứng chạy offline | Demo, runbook Docker |

## Bàn giao cuối (theo chuẩn AI của thầy)

`CUSTOMIZATION.md`, `AI_MODEL_CARD.md` cho hai task, `experiment_protocol.md`, schema/manifest dataset, script chuẩn bị/train/evaluate/serve, checksum artifact, báo cáo metric và ablation, API contract, ma trận test, runbook Docker.

## Rủi ro cần nói với thầy ở G0

- Khối lượng lớn so với 8 buổi: 7 luồng, 2 model tự huấn luyện, 30 ca tích hợp mỗi chức năng.
- Dữ liệu: phải đạt quy mô sàn (xem `AI_REQUIREMENTS_STANDARD.md`, mục DATA-04) và không được dùng dữ liệu tự sinh làm tập test.
- Phần cứng: một số task cần GPU. Nếu nhóm không có thì phải chốt phương án với thầy trước khi train.
