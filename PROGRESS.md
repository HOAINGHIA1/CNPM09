# Theo dõi tiến độ CNPM09

- **Môn:** Công nghệ phần mềm (UTH)
- **Nhóm:** CNPM09
- **Cách làm:** mỗi buổi học là một tuần, thầy kiểm tra tiến độ hằng tuần. Kế hoạch bám 5 cổng G0 đến G4 trong bộ tài liệu của thầy và sẽ chỉnh lại sau khi chốt phạm vi ở G0.
- Mỗi tuần, trước buổi học, trưởng nhóm tích các mục đã xong và ghi vướng mắc ở cuối file.

## Bảng checklist theo tuần

- [ ] **Tuần 1 (G0): Chốt bài toán**
  - [ ] Hỏi thầy phạm vi: phân hệ, số luồng, có được giảm phạm vi không, phần cứng, quy định dùng AI.
  - [ ] Dựng được Odoo bằng Docker trên ít nhất 3 máy, ghi version và XML ID native.
  - [ ] Add-on thực hành `erp_sales_student` cài được và chạy được test.
  - [ ] Chạy đúng kịch bản P2P và O2C của PDF, đối chiếu mốc nghiệm thu.
  - [ ] Tóm tắt chuẩn AI, dựng môi trường huấn luyện, thử chặn mạng trong Docker.
  - [ ] Mọi người đã có Pull Request đầu tiên được merge.
- [ ] **Tuần 2 (G0 → G1): Có chủ đề, bắt đầu dữ liệu**
  - [ ] Thầy giao chủ đề, điền `docs/g0-chot-bai-toan.md` và được thầy duyệt.
  - [ ] Phân tích phân hệ được giao: bảng truy vết 5 luồng nghiệp vụ, điểm cần chốt, khảo sát dữ liệu cho 2 task AI (`docs/phan-tich-<phan-he>.md`).
  - [ ] Thu thập dữ liệu, viết hướng dẫn gán nhãn.
  - [ ] Add-on của phân hệ thật có khung cài được (manifest, group, ACL).
- [ ] **Tuần 3 (G1): Dữ liệu**
  - [ ] Dataset manifest có checksum (`ml/mlcommon/manifest.py`).
  - [ ] Chia train/validation/test, kiểm tra rò rỉ (`ml/mlcommon/splits.py`).
  - [ ] Khóa `experiment_protocol.md` trước khi train.
  - [ ] Làm các luồng nghiệp vụ 1 đến 3.
- [ ] **Tuần 4 (G2): Baseline**
  - [ ] Chạy 2 baseline cho cả 2 task AI.
  - [ ] Làm các luồng nghiệp vụ 4 và 5.
- [ ] **Tuần 5 (G2): Huấn luyện**
  - [ ] Train model của cả 2 task, lưu checkpoint ngoài Git.
  - [ ] Chạy 2 ablation cho mỗi task.
- [ ] **Tuần 6 (G2 → G3): Đánh giá và bắt đầu tích hợp**
  - [ ] Metric kèm khoảng tin cậy 95% (`ml/mlcommon/metrics.py`).
  - [ ] Phân tích ít nhất 20 lỗi thực mỗi task, viết `AI_MODEL_CARD.md`.
  - [ ] Bắt đầu tích hợp vào Odoo: queue, quyền.
- [ ] **Tuần 7 (G3): Tích hợp**
  - [ ] 30 ca tích hợp cho mỗi chức năng AI (`docs/khung-ma-tran-test.md`).
  - [ ] Test quyền, gửi lại trùng, model sập, install và upgrade.
- [ ] **Tuần 8 (G4): Nghiệm thu**
  - [ ] Demo đủ 7 luồng.
  - [ ] Tái lập được từ checkout sạch bằng lệnh Docker.
  - [ ] Bằng chứng chạy offline (`scripts/egress_check.py` và chặn mạng ở mức Docker).

## Bàn giao cuối (theo chuẩn AI của thầy)

`CUSTOMIZATION.md`, `AI_MODEL_CARD.md` cho hai task, `experiment_protocol.md`, schema và manifest dataset, script chuẩn bị, train, evaluate, serve, checksum artifact, báo cáo metric và ablation, API contract, ma trận test, runbook Docker. Danh sách có người phụ trách ở `docs/bang-ban-giao.md`.

## Rủi ro cần nói với thầy ở G0

- Khối lượng lớn so với 8 tuần: 7 luồng, 2 model tự huấn luyện, 30 ca tích hợp mỗi chức năng.
- Dữ liệu phải đạt quy mô sàn (`AI_REQUIREMENTS_STANDARD.md`, mục DATA-04) và không dùng dữ liệu tự sinh làm tập test.
- Một số task cần GPU. Nếu nhóm không có thì phải chốt phương án với thầy trước khi train.

## Ghi chú theo tuần

### Tuần 1

- Đã xong:
- Đang làm:
- Vướng mắc / câu hỏi cho thầy:
