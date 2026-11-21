# Các quyết định đã chốt

Mỗi quyết định có mã `D-xxx`. Không sửa quyết định cũ: nếu đổi, thêm quyết định mới
và ghi "thay thế D-xxx", rồi ghi chú "(đã bị thay bởi D-yyy)" vào quyết định cũ.

---

### D-001 · Dữ liệu: Rain in Australia · 2026-11-21
- **Quyết định:** Dùng `weatherAUS.csv` từ Kaggle <https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package>.
- **Lý do:** dữ liệu thật (BoM), 145.460 dòng × 23 cột, có thời gian và địa điểm, còn nhiều giá trị thiếu (không quá sạch).
- **Lưu ý:** Kaggle có khoảng 858 notebook công khai, hầu hết dự đoán `RainTomorrow` → câu hỏi của nhóm phải khác biệt và phải khai báo trong README.

### D-002 · Repo GitHub private · 2026-11-21
- **Quyết định:** `https://github.com/Nut05/australia-weather-analysis`, private, nhánh chính `main`.
- **Lưu ý:** Trước deadline phải mở quyền xem cho giảng viên.

### D-003 · Môi trường conda · 2026-11-21
- **Quyết định:** env `australia-weather` theo `environment.yml`, chỉ dùng kênh `conda-forge`, Python 3.12, ghim phiên bản dạng `x.y`. Chạy trong WSL Ubuntu.
- **Đã kiểm tra:** tạo env thành công (numpy 2.3.5, pandas 2.3.3, scipy 1.16.3, matplotlib 3.10.9, scikit-learn 1.7.2); 3 notebook khung chạy hết.

### D-004 · Quy ước commit · 2026-11-21
- **Quyết định:** commit message bằng tiếng Anh theo Conventional Commits. Không ghi tên AI (`Co-Authored-By`, `Generated with…`) trong commit và PR.
- Commit `initial` đầu tiên là ngoại lệ về định dạng.

### D-005 · Không commit dữ liệu · 2026-11-21
- **Quyết định:** `data/raw/` và `data/processed/` nằm trong `.gitignore`. Mỗi người tự tải bằng lệnh `curl` trong README.

### D-006 · Làm việc theo nhánh · 2026-11-21
- **Quyết định:** mỗi người làm trên nhánh `<ten>/<viec>`, mở Pull Request để người còn lại review rồi mới merge vào `main`.

### D-007 · Bố cục notebook · 2026-11-21 (đã bị thay bởi D-008)
- **Quyết định:** `01_collection_exploration` (thu thập, khám phá, đặt câu hỏi) → `02_analysis` (Q1–Q3, không ML) → `03_ml_question` (Q4 ML + tổng kết, phản tư).
- **Lưu ý:** đây là bố cục mặc định của khung; nếu khi chốt câu hỏi nhóm có 2 câu ML thì thêm quyết định mới.

### D-008 · Cơ cấu câu hỏi: 2 phân tích + 2 ML · 2026-11-21 (thay thế D-007)
- **Quyết định:** 4 câu hỏi (ML tính trong 2 × n theo đề), mỗi người 1 câu phân tích + 1 câu ML:
  Q1 phân tích – Thanh · Q2 phân tích – Bình · Q3 ML – Thanh · Q4 ML – Bình.
- **Bố cục notebook:** `02_analysis` chứa Q1, Q2; `03_ml_question` chứa Q3, Q4 + tổng kết, phản tư (tách file nếu quá dài).
- **Ràng buộc kéo theo:**
  - Q1, Q2 mỗi câu ≥ 2 tiêu chí D1–D6, hai câu cộng lại phủ **≥ 4 tiêu chí khác nhau**.
  - Q3, Q4 mỗi câu đủ 6 yêu cầu ML của đề và là **hai bài toán dự đoán khác nhau** (không cùng target + cùng cách chia chỉ đổi mô hình); không trùng Q6 của đồ án khóa trước (`context/prior_work_review.md`).
- **Lý do:** chia đều khối lượng; cả hai đều tự làm và giải thích được ML khi vấn đáp.

### D-009 · Ngoại lệ quy định dùng AI: được viết phần nhận xét · 2026-11-21
- **Quyết định:** Theo Thanh, giảng viên đã trả lời email cho phép nhóm dùng AI viết phần nhận xét / phân tích, với điều kiện nội dung phải sâu sắc và lời văn tự nhiên. Agent được viết nháp các ô nhận xét, tóm tắt, bối cảnh, động lực trong notebook.
- **Vẫn giữ:** mọi lần dùng phải ghi vào `LLM_USAGE.md`, nói rõ phần nào do AI viết; thành viên phải đọc, kiểm tra số liệu và giải thích được từng dòng khi vấn đáp; **phản tư cá nhân** do từng người tự viết; câu hỏi nghiên cứu (mục 3 notebook 01) do nhóm chốt.
- **Việc cần làm:** Thanh lưu email của giảng viên và chép nguyên văn câu cho phép (kèm ngày gửi) vào đây.
