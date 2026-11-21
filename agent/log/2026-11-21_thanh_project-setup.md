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
