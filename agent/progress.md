# Tiến độ đồ án

Quy ước: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong. Ghi người phụ trách sau dấu `—`.
Khi nhận việc, đổi sang `[~]` và ghi tên mình để người khác không làm trùng.
Deadline: **29/11/2026**. Mục lục theo đề bài (mục 3.1 – 3.5 và 4).

## 0. Chuẩn bị
- [x] Chọn dữ liệu: Rain in Australia (D-001)
- [x] Dựng cấu trúc repo theo đề, `environment.yml`, khung 3 notebook — thanh
- [x] Tạo repo GitHub private `Nut05/australia-weather-analysis`, mời binh (D-002) — thanh. Chờ binh chấp nhận lời mời.
- [x] Thư mục `agent/`, `AGENTS.md`, `CLAUDE.md`, skill `/handoff` — thanh
- [ ] binh clone repo, tạo env, tải dữ liệu, chạy thử 3 notebook

## 1. Thu thập dữ liệu (`01_collection_exploration.ipynb`, mục 1)
- [ ] Chủ đề, nguồn (URL, tác giả, ngày công bố)
- [ ] License: kiểm tra điều khoản sử dụng dữ liệu của BoM, yêu cầu trích dẫn
- [ ] Phương pháp thu thập, tổng thể, giai đoạn, hạn chế / thiên lệch
- [ ] Động lực chọn dữ liệu

## 2. Khám phá dữ liệu (`01_collection_exploration.ipynb`, mục 2)
- [ ] Tổng quan: số dòng/cột, ý nghĩa dòng/cột, kiểu dữ liệu, trùng lặp
- [ ] Cột số: phân bố, min/max, outlier
- [ ] Cột phân loại: giá trị, cân bằng, nhãn không nhất quán
- [ ] Dữ liệu thiếu: tỉ lệ, quy luật (theo trạm, theo thời gian), cách xử lý
- [ ] Quan hệ giữa các biến: tương quan, bảng chéo, thống kê theo nhóm
- [ ] Tóm tắt: 3–5 nhận xét, vấn đề chất lượng, kế hoạch tiền xử lý

## 3. Đặt câu hỏi (`01_collection_exploration.ipynb`, mục 3)
- [ ] Liệt kê notebook công khai liên quan trên Kaggle và câu hỏi của nhóm khác ở đâu (README)
- [ ] Chốt 4 câu hỏi: mỗi người 2 câu, ≥ 1 câu ML
- [ ] Mỗi câu phân tích dùng ≥ 2 tiêu chí D1–D6; cả nhóm phủ ≥ 4 tiêu chí
- [ ] Ghi động lực cho từng câu; cập nhật bảng phân công trong README

## 4. Phân tích (`02_analysis.ipynb`)
- [ ] Q1: tiền xử lý (báo số dòng), phân tích, ≥ 2 biểu đồ, trả lời bằng số cụ thể
- [ ] Q2: như trên
- [ ] Q3: như trên

## 5. Câu hỏi machine learning (`03_ml_question.ipynb`)
- [ ] Định nghĩa bài toán, người dùng; liệt kê cột loại bỏ để tránh leakage
- [ ] Chia dữ liệu theo thời gian hoặc theo nhóm
- [ ] Baseline + ≥ 2 mô hình, tiền xử lý trong `Pipeline`
- [ ] Tinh chỉnh bằng CV trên train; đánh giá test một lần; giải thích metric
- [ ] Phân tích lỗi
- [ ] Diễn giải (permutation importance) và trả lời câu hỏi

## 6. Tổng kết & phản tư (`03_ml_question.ipynb`, cuối)
- [ ] 3–5 phát hiện chính, phát hiện bất ngờ nhất
- [ ] Hạn chế, hướng phát triển
- [ ] Phản tư cá nhân — thanh
- [ ] Phản tư cá nhân — binh

## 7. Nộp bài
- [ ] README đầy đủ: câu hỏi, phát hiện chính, notebook liên quan
- [ ] `LLM_USAGE.md` đầy đủ (mỗi người tự ghi phần của mình)
- [ ] Restart & Run All cả 3 notebook trong env sạch
- [ ] `slides.pdf` (thuyết trình 15 phút, mỗi người trình bày câu hỏi của mình)
- [ ] Mở quyền xem repo cho giảng viên (public hoặc thêm collaborator)
- [ ] Tập thuyết trình + đọc chéo phần của nhau cho vấn đáp
