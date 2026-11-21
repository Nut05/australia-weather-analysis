# Khởi tạo dự án: chọn dữ liệu, dựng repo, quy ước nhóm

- **Ngày:** 2026-11-21
- **Thành viên:** thanh
- **Agent:** Claude Code

## Đã làm
- Đọc slide môn học và đề `CSC17104_2026_Final_Project.pdf`; tóm tắt đề vào `agent/context/project_overview.md`.
- Chốt dữ liệu Rain in Australia (D-001). Tải `weatherAUS.csv` qua API Kaggle (không cần đăng nhập), kiểm tra: 145.460 × 23, 49 trạm, 2007-11-01 → 2017-06-25, không trùng lặp.
- Dựng cấu trúc repo theo mục 4 của đề; khung 3 notebook chỉ gồm tiêu đề mục và gợi ý.
- Viết `environment.yml` (D-003); tạo env `australia-weather` trong WSL thành công (~1,8 GB); chạy cả 3 notebook bằng `nbconvert --execute`, không lỗi.
- Tạo repo GitHub private `Nut05/australia-weather-analysis` (D-002), mời `nngoccbinnh1902` (quyền write).
- Thống nhất quy ước commit tiếng Anh, không ghi tên AI (D-004); viết lại lịch sử commit cho đúng quy ước (lúc đó binh chưa chấp nhận lời mời nên chưa có bản clone nào).
- Tạo `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` (tắt attribution), skill `/handoff`, thư mục `agent/`.
- Kiểm chứng: `RainTomorrow`(t) = `RainToday`(t+1) 100% → nguy cơ leakage; `RainToday` = `Rainfall` > 1 mm; nhiều cột thiếu toàn bộ theo trạm. Ghi ở `data_notes.md`.

- Đọc đồ án mẫu khóa trước (`E:\ĐHK23\NAM4\LTKHDL\EXAMPLE`, cùng bộ dữ liệu) và đề 2025; ghi điểm mạnh / lỗi / phần mới của đề 2026 vào `agent/context/prior_work_review.md`; thêm repo đó vào bảng notebook liên quan trong README.

- Chốt cơ cấu 4 câu = 2 phân tích + 2 ML, mỗi người 1 + 1 (D-008, thay D-007). Tạo lại khung notebook 01/02/03 theo cơ cấu mới (02: Q1, Q2; 03: Q3, Q4 + tổng kết); chạy thử cả 3 trong env, không lỗi. Cập nhật README, AGENTS.md, progress.md.
- Lưu ý chung: câu hỏi nào lấy cảm hứng từ đồ án khóa trước phải ghi nguồn trong README và nêu rõ điểm khác (đề: dùng lại không trích dẫn = đạo văn = 0 điểm).

- Notebook 01: dựng đầy đủ (đề mục IN HOA, mỗi mục: giới thiệu → code → ô NHẬN XÉT có gợi ý để nhóm tự viết). Mô tả cột lấy từ tài liệu gói `rattle` (rdrr.io); trang BoM chặn truy cập tự động (403). Chạy `nbconvert --execute --inplace` trong env: 88 ô, 10 biểu đồ, không lỗi. Phát hiện mới ghi vào `data_notes.md` (3 tháng trống toàn bộ, 182 dòng rỗng, 3 dòng mây = 9 okta).

## File thay đổi
- `README.md`, `LLM_USAGE.md`, `environment.yml`, `.gitignore`, `.gitattributes`
- `notebooks/01_collection_exploration.ipynb`, `02_analysis.ipynb`, `03_ml_question.ipynb`, `src/__init__.py`
- `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.claude/skills/handoff/SKILL.md`
- `agent/progress.md`, `agent/decisions.md`, `agent/context/project_overview.md`, `agent/context/data_notes.md`, `agent/log/_TEMPLATE.md`

## Vấn đề / còn dở
- License chi tiết của BoM chưa kiểm tra.
- Chưa chốt 4 câu hỏi; bố cục notebook (D-007) là mặc định, có thể đổi.
- Bộ dữ liệu bị dùng nhiều trên Kaggle → câu hỏi cần khác biệt (gợi ý: ghép thêm nguồn thứ hai như chỉ số ENSO/SOI hoặc toạ độ trạm; câu ML không chỉ là dự đoán `RainTomorrow` chia ngẫu nhiên).
- binh chưa chấp nhận lời mời, chưa chạy thử trên máy binh.

## Việc tiếp theo đề xuất
1. binh chấp nhận lời mời, clone, tạo env, tải dữ liệu, chạy thử.
2. Cả nhóm làm mục 1–2 của notebook 01 (thu thập, khám phá).
3. Họp chốt 4 câu hỏi + phân công, ghi thành quyết định mới trong `decisions.md`.
