# Đánh giá đồ án mẫu khóa trước (cùng bộ dữ liệu)

Đồ án CSC17104 năm 2025 của nhóm Lê Hà Thanh Chương, Võ Trần Duy Hoàng, Trần Đình Thi:
<https://github.com/ThanhChuong12/Prog4DS-Final-Project>. Bản sao trên máy Thanh: `E:\ĐHK23\NAM4\LTKHDL\EXAMPLE`.
Dùng **đúng** `weatherAUS.csv`, 6 câu hỏi, nộp cho cùng giảng viên vào 12/2025. Đánh giá ngày 2026-11-21 (thanh).

> Bắt buộc: liệt kê repo này trong README (mục notebook công khai liên quan) và nêu câu hỏi của nhóm khác ở đâu. Không dùng lại câu hỏi hay code của họ.

## Câu hỏi của họ (không được trùng)
1. Sụt áp suất trong ngày × độ ẩm × ven biển/nội địa → `RainTomorrow`
2. Đặc trưng theo mùa và các "dấu hiệu sớm" của mưa
3. Biên độ nhiệt (DTR) × số giờ nắng → `RainTomorrow`
4. Chỉ số gió giật × độ lệch hướng gió → `RainTomorrow`
5. So sánh cách điền giá trị thiếu: median và MICE
6. Logistic Regression, Random Forest và XGBoost: mô hình nào cho Recall cao nhất

## Nên học theo
- Mỗi câu hỏi theo một khung cố định: câu hỏi → động lực (vì sao / lợi ích / ai quan tâm / quyết định nào) → tiền xử lý (lời + code) → phân tích (lời + code) → kết quả (trả lời có số liệu, ý nghĩa thực tế, điều bất ngờ, hạn chế). Người chấm dễ đối chiếu với đề.
- Q1 tiền xử lý bằng các hàm đặt tên theo bước, in số dòng sau mỗi bước, cuối cùng có ô kiểm tra hoàn chỉnh / nhất quán / giá trị hợp lý.
- Bổ sung kiến thức ngoài: tự gán 49 trạm vào vùng khí hậu và ven biển / nội địa, rồi kiểm tra lại kết quả theo từng vùng và từng mùa.
- Giải thích chọn metric hợp lý: dữ liệu lệch lớp (22,4% ngày mưa) nên không dùng accuracy.
- Có notebook tổng kết riêng: phát hiện chính, hạn chế, hướng phát triển, phản tư từng người.

## Lỗi cần tránh (đề 2026 bắt lỗi trực tiếp)
- **Rò rỉ dữ liệu khi tiền xử lý** (`src/data_processing.py`): MICE và các bộ scaler được `fit` trên **toàn bộ** dữ liệu trước khi chia train/test; `Location_Risk` = trung bình `RainTomorrow` theo trạm tính trên cả tập test (target encoding làm lộ nhãn).
- **Chia dữ liệu ngẫu nhiên** (`np.random.permutation`) cho dữ liệu chuỗi thời gian, trái ngược với chính kế hoạch của họ ("cấm xáo trộn ngẫu nhiên").
- **Câu ML thiếu:** baseline, `Pipeline`, cross-validation, tinh chỉnh tham số, phân tích lỗi; feature importance dùng gain của XGBoost thay vì permutation importance. Chọn mô hình ngay trên tập test.
- **Kết luận không khớp code:** README nói đã hạ ngưỡng quyết định, nhưng notebook không làm bước này. README nói Recall ≈ 0,5 ở ngưỡng 0,5, trong khi bảng kết quả ở ngưỡng mặc định cho 0,78.
- **Q3 phân tích trên dữ liệu đã chuẩn hóa** (`data/processed/data.csv`: DTR có trung bình ≈ 0, Sunshine trong khoảng 0–1) nhưng kết luận lại ghi "nắng > 8h, DTR > 12°C". Sunshine thiếu 48% và đã được MICE điền vào, nhưng vẫn được phân tích như dữ liệu thật.
- **Q5 đánh giá vòng vo:** MICE dùng `MaxTemp` để điền `Evaporation`, nên tương quan Evaporation–MaxTemp tăng (0,59 → 0,67) là do chính cách điền, không chứng minh "khôi phục cấu trúc". Muốn đánh giá đúng thì phải che bớt các giá trị đã biết rồi đo sai số (RMSE).
- **Ít định lượng bất định:** gần như không có khoảng tin cậy hay kiểm định. Các "ngưỡng tối ưu" được chọn trên toàn bộ dữ liệu.
- **Mỗi câu đọc một nguồn dữ liệu khác nhau** (raw / data.csv / train.csv), nên không nhất quán.
- **Khám phá dàn trải:** notebook 02 dài khoảng 14.900 từ và 28 biểu đồ, mỗi cột một biểu đồ. Đề 2026 yêu cầu đi sâu vào các cột liên quan tới câu hỏi và tóm tắt ngắn các cột còn lại.
- **Văn phong quá dài, nhiều thuật ngữ** trong khi code đơn giản (`03_preprocessing` 30 dòng, Q3 40 dòng). Với vấn đáp năm 2026 (phải giải thích được mọi dòng) thì đây là rủi ro.
- **Tái lập:** `requirements.txt` không ghim phiên bản; **đã commit 84 MB dữ liệu** (raw và processed).
- **Lịch sử Git:** message mơ hồ ("Update README.md", "Bold", "FINAL"); một tác giả tên "No" do cấu hình git sai; 39/75 commit dồn vào 6 ngày cuối; số commit chênh lệch giữa các thành viên. Năm 2026, lịch sử Git ảnh hưởng tới điểm cá nhân.

## Đề 2025 so với đề 2026: phần mới
| Mục | 2025 | 2026 |
|---|---|---|
| Kích thước dữ liệu | ≥ 1.000 dòng | ≥ ~3.000 dòng, có license, truy được nguồn, **không bị dùng quá nhiều** |
| Công trình liên quan | không yêu cầu | **phải liệt kê notebook công khai và nêu điểm khác**; không trích dẫn = đạo văn = 0 điểm |
| Độ sâu câu hỏi | "đủ thách thức" | **mỗi câu ≥ 2 tiêu chí D1–D6, cả nhóm phủ ≥ 4**; có ví dụ câu hỏi bị coi là quá đơn giản |
| Câu ML | train 2 mô hình, so sánh, diễn giải | **không leakage + liệt kê cột loại, chia theo thời gian / nhóm, baseline, `Pipeline`, CV chỉ trên train, test một lần, phân tích lỗi, permutation importance** |
| Tiền xử lý | mô tả + code | thêm: **báo số dòng sau mỗi bước đổi dữ liệu** |
| Khám phá | từng cột | **đi sâu cột liên quan, tóm tắt phần còn lại** |
| Sản phẩm nộp | Team Plan, notebook (ưu tiên 1 file), README | cấu trúc repo cố định, `environment.yml`, **`LLM_USAGE.md`**, `slides.pdf` |
| Thuyết trình | (không ghi) | 15 phút + 10 phút vấn đáp, hỏi bất kỳ ai về bất kỳ phần nào; **điểm cá nhân dựa trên vấn đáp + lịch sử Git** |
| LLM | (không ghi) | chỉ dùng như người hướng dẫn, ghi nhật ký, phải giải thích được mọi dòng |
