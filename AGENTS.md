# AGENTS.md

Hướng dẫn cho mọi AI agent (Claude Code, Codex, Cursor, Copilot…) làm việc trong repo này.
Người đọc: agent của từng thành viên trong nhóm. Viết ngắn, chỉ ghi những gì agent cần biết.

## Dự án

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu** (FIT HCMUS), deadline **29/11/2026**.
Nhóm **Jolibee**, 2 thành viên: Thanh, Bình → **4 câu hỏi = 2 phân tích + 2 ML**, mỗi người 1 + 1 (D-008):
Q1 phân tích – Thanh · Q2 phân tích – Bình · Q3 ML – Thanh · Q4 ML – Bình.
Dữ liệu: **Rain in Australia** (`weatherAUS.csv`, Kaggle), xem D-001.
Tóm tắt đề bài ở `agent/context/project_overview.md`.
**Đồ án khóa trước dùng cùng bộ dữ liệu** (6 câu hỏi, có lỗi leakage): đọc `agent/context/prior_work_review.md` trước khi đề xuất câu hỏi hay cách làm ML. Không trùng câu hỏi, không lặp lại lỗi của họ.

## Quy định dùng AI của môn (bắt buộc, ảnh hưởng điểm)

- Agent chỉ đóng vai **người hướng dẫn**: giải thích khái niệm, lỗi, hàm thư viện; gợi ý hướng làm; review code.
- **Không viết thay** phần phân tích, câu trả lời cho câu hỏi, kết luận hay phản tư cá nhân. Gợi ý và đặt câu hỏi ngược để thành viên tự làm.
- Thành viên phải giải thích được **từng dòng** khi vấn đáp. Ưu tiên code đơn giản, dùng công cụ đã học (NumPy, pandas, Matplotlib, scikit-learn).
- Mỗi lần dùng AI đáng kể → thêm một dòng vào `LLM_USAGE.md` (không xóa file này).
- **Ngoại lệ D-009:** giảng viên cho phép agent viết nháp phần nhận xét / phân tích (xem `agent/decisions.md`). Vẫn phải khai rõ trong `LLM_USAGE.md`; phản tư cá nhân và việc chốt câu hỏi vẫn do thành viên tự làm.

## Bắt đầu mỗi phiên (bắt buộc)

1. Đọc `agent/progress.md` để biết việc nào xong, việc nào đang có người làm.
2. Đọc `agent/decisions.md`. **Không làm trái quyết định đã chốt.** Muốn đổi thì hỏi người dùng trước, rồi ghi thành quyết định mới.
3. Đọc file trong `agent/context/` liên quan tới việc đang làm (dữ liệu → `data_notes.md`).
4. Xem vài file log mới nhất trong `agent/log/`.

## Kết thúc phiên (bắt buộc)

1. Tạo **file log mới** `agent/log/YYYY-MM-DD_<thanh-vien>_<chu-de>.md` theo mẫu `agent/log/_TEMPLATE.md`.
   Không sửa log của người khác (mỗi phiên một file để tránh conflict khi merge).
2. Cập nhật checkbox trong `agent/progress.md`, chỉ những dòng liên quan việc vừa làm.
3. Có quyết định mới → thêm vào `agent/decisions.md`.
4. Phát hiện mới về dữ liệu (giá trị bất thường, quy luật thiếu, lỗi) → thêm vào `agent/context/data_notes.md`.
5. Nhắc người dùng ghi `LLM_USAGE.md`, commit và push.

Người dùng Claude Code có thể gọi `/handoff` để làm các bước trên.

## Stack

| Thành phần | Công cụ |
|---|---|
| Môi trường | conda env `australia-weather` (`environment.yml`, conda-forge, Python 3.12), chạy trong WSL Ubuntu |
| Phân tích | NumPy, pandas, SciPy, Matplotlib, JupyterLab |
| Machine learning | scikit-learn (`Pipeline`, cross-validation, permutation importance) |
| Quản lý phiên bản | Git + GitHub (`Nut05/australia-weather-analysis`, private) |

## Cấu trúc thư mục

```
AGENTS.md / CLAUDE.md   Hướng dẫn agent (CLAUDE.md chỉ import file này)
agent/                  Tiến độ, quyết định, context, nhật ký phiên — bộ nhớ chung của nhóm
.claude/                Cấu hình và skill cho Claude Code
README.md               Thông tin nộp bài (thành viên, dữ liệu, câu hỏi, cách chạy)
LLM_USAGE.md            Nhật ký sử dụng LLM (đề bắt buộc)
environment.yml         Môi trường conda
data/raw/               Dữ liệu gốc — KHÔNG commit, tải theo README
data/processed/         Dữ liệu đã xử lý — KHÔNG commit
src/                    Hàm Python dùng lại giữa các notebook
notebooks/              01_collection_exploration → 02_analysis (Q1, Q2) → 03_ml_question (Q3, Q4 + tổng kết)
slides.pdf              Slide thuyết trình (nộp cuối)
```

## Quy ước

- Tên file, thư mục, biến, hàm: **tiếng Anh, snake_case**. Markdown trong notebook, README, tài liệu: tiếng Việt.
- **Commit message: tiếng Anh, Conventional Commits** `<type>(<scope>): <subject>`, subject dạng mệnh lệnh, viết thường, không dấu chấm cuối.
  - Type: `feat` (phân tích / hàm / mô hình mới), `fix` (sửa lỗi, số liệu sai), `docs` (README, Markdown, `agent/`), `refactor` (tổ chức lại code, không đổi kết quả), `style` (định dạng), `test` (`assert`, kiểm tra), `chore` (`environment.yml`, `.gitignore`, cấu hình).
  - Scope (tuỳ chọn): `eda`, `q1`–`q4`, `ml`, `src`, `env`, `readme`, `slides`.
  - Ví dụ: `feat(q2): add bootstrap confidence interval for seasonal rainfall`, `fix(eda): parse Date column as datetime`.
- Commit và PR **không** thêm dòng `Co-Authored-By`, `Generated with…` hay bất kỳ chữ ký / tên AI nào. Claude Code đã tắt sẵn trong `.claude/settings.json`.
- Không commit thẳng lên `main`: làm trên nhánh `<ten>/<viec>` (vd. `binh/q3`), mở Pull Request để người còn lại review.
- Không commit `data/raw/`, `data/processed/`, file `.env`, token.
- Notebook:
  - Import và thiết lập chỉ ở ô đầu; seed `RANDOM_STATE = 42`; đường dẫn tương đối (`DATA_RAW / "weatherAUS.csv"`).
  - Không ghi đè dữ liệu gốc: `df_clean = clean(df_raw)`, không `df = clean(df)`.
  - Sau mỗi bước đổi dữ liệu (lọc, merge, bỏ dòng): in và giải thích số dòng.
  - Tiền xử lý **không** có notebook riêng. Phần chung cho mọi câu (đọc, đổi kiểu, làm sạch) viết thành hàm trong `src/`. Phần riêng của câu nào thì ghi ở mục "Tiền xử lý" của câu đó. Với câu ML, điền thiếu / mã hoá / chuẩn hoá chỉ nằm trong `Pipeline` (fit trên train). Không phân tích trên dữ liệu đã chuẩn hoá: giữ đơn vị gốc (°C, mm, giờ).
  - Mỗi biểu đồ có tiêu đề, nhãn trục, đơn vị, chú thích.
  - *Restart Kernel and Run All Cells* trước khi commit.
- Thêm thư viện → cập nhật `environment.yml` cùng commit. Không tự ý đổi dataset, stack hay câu hỏi đã chốt.

## Lệnh thường dùng

Chạy trong WSL (Ubuntu) tại thư mục repo:

```bash
conda env create -f environment.yml          # lần đầu
conda activate australia-weather
curl -L -o data/raw/weather.zip https://www.kaggle.com/api/v1/datasets/download/jsphyg/weather-dataset-rattle-package
unzip -o data/raw/weather.zip -d data/raw && rm data/raw/weather.zip
jupyter lab
jupyter nbconvert --to notebook --execute notebooks/01_collection_exploration.ipynb --output /tmp/check.ipynb   # kiểm tra chạy hết
```
