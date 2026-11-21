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
- [x] Chủ đề, nguồn (URL, tác giả, ngày công bố), ý nghĩa + đơn vị các cột (theo tài liệu gói `rattle`) — thanh
- [x] License: Kaggle + quyền BoM theo tài liệu `rattle` + nguyên văn điều khoản mặc định trang Copyright BoM (truy cập 21/11/2026); cập nhật cả README — thanh
- [x] Phương pháp thu thập + hạn chế / thiên lệch (nháp Claude theo D-009)
- [x] Động lực chọn dữ liệu (1.5) + bối cảnh thực tế (1.1) — thanh (nháp Claude theo D-009)

## 2. Khám phá dữ liệu (`01_collection_exploration.ipynb`, mục 2)
Toàn bộ notebook 01 do **thanh** phụ trách (quyết định 2026-11-21, cho nhanh). Code + biểu đồ đã xong và chạy hết trong env (91 ô, 10 biểu đồ). Các ô **NHẬN XÉT** do Claude viết nháp theo D-009:
- [x] Nhận xét 2.1 đọc dữ liệu, 2.2 tổng quan (kiểu dữ liệu, trùng / rỗng, phạm vi thời gian – địa điểm) — thanh
- [x] Nhận xét 2.3 cột số (thống kê, phân bố, IQR, giá trị bất khả thi, Rainfall) — thanh
- [x] Nhận xét 2.4 cột phân loại (giá trị, nhãn, cân bằng `RainTomorrow`) — thanh
- [x] Nhận xét 2.5 dữ liệu thiếu + bảng hướng xử lý 2.5.4 — thanh
- [x] Nhận xét 2.6 quan hệ giữa các biến — thanh
- [x] 2.7 Tóm tắt: 3–5 nhận xét, vấn đề chất lượng, kế hoạch tiền xử lý — thanh
- [ ] thanh đọc lại toàn bộ nhận xét mục 1–2, đối chiếu số liệu với output, sửa giọng văn cho đúng ý mình; kiểm tra các dữ kiện ngoài dữ liệu (bão Yasi / Carlos, bão bụi Sydney 23/09/2009, mã mây 9 okta của WMO, hạn hán thiên niên kỷ)

## 3. Đặt câu hỏi (`01_collection_exploration.ipynb`, mục 3)
- [x] Chốt cơ cấu: 2 câu phân tích + 2 câu ML, mỗi người 1 + 1 (D-008)
- [~] Liệt kê notebook công khai liên quan + đồ án khóa trước trong README; cột "câu hỏi của nhóm khác ở đâu" còn TODO
- [ ] Chốt nội dung Q1 (phân tích) — thanh
- [ ] Chốt nội dung Q2 (phân tích) — binh
- [ ] Chốt nội dung Q3 (ML) — thanh
- [ ] Chốt nội dung Q4 (ML) — binh
- [ ] Kiểm tra: Q1 + Q2 phủ ≥ 4 tiêu chí D1–D6 khác nhau; Q3 và Q4 là hai bài toán khác nhau; không trùng câu hỏi đồ án khóa trước
- [ ] Ghi động lực cho từng câu; cập nhật bảng câu hỏi trong README

## 4. Phân tích (`02_analysis.ipynb`)
- [ ] Q1 — thanh: tiền xử lý (báo số dòng), phân tích, ≥ 2 biểu đồ, trả lời bằng số cụ thể
- [ ] Q2 — binh: như trên

## 5. Câu hỏi machine learning (`03_ml_question.ipynb`)
Mỗi câu đủ 6 yêu cầu:
1. định nghĩa bài toán + liệt kê cột loại bỏ (leakage)
2. chia dữ liệu theo thời gian / nhóm
3. baseline + ≥ 2 mô hình trong `Pipeline`
4. CV trên train, test một lần, giải thích metric
5. phân tích lỗi
6. diễn giải (permutation importance) và trả lời câu hỏi

- [ ] Hàm dùng chung trong `src/`: đọc + làm sạch dữ liệu, chia train/test theo thời gian
- [ ] Q3 — thanh: yêu cầu 1–2
- [ ] Q3 — thanh: yêu cầu 3–4
- [ ] Q3 — thanh: yêu cầu 5–6
- [ ] Q4 — binh: yêu cầu 1–2
- [ ] Q4 — binh: yêu cầu 3–4
- [ ] Q4 — binh: yêu cầu 5–6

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
