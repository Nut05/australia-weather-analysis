# Quy ước cho trợ lý AI (và thành viên nhóm)

File này dành cho mọi công cụ AI (Copilot, Cursor, ChatGPT, Claude, Gemini, ...) làm việc trong repo này. **Đọc và tuân thủ toàn bộ trước khi sửa code hoặc tạo commit.**

Bối cảnh: đồ án cuối kỳ CSC17104 – Lập trình cho Khoa học Dữ liệu (HCMUS), nhóm Jolibee gồm 2 thành viên Thanh và Bình, phân tích bộ dữ liệu Rain in Australia. Yêu cầu chi tiết xem `README.md`.

## 1. Commit message

### 1.1. Bắt buộc

- Viết **bằng tiếng Anh**.
- Theo chuẩn [Conventional Commits](https://www.conventionalcommits.org/): `<type>(<scope>): <subject>`.
- **Không ghi tên bất kỳ công cụ AI nào** trong commit: không dòng `Co-Authored-By: ...` của AI, không dòng `Generated with ...`, không nhắc tới AI trong nội dung commit.

### 1.2. Type

| Type | Dùng khi |
|---|---|
| `feat` | Thêm nội dung / chức năng mới: phần phân tích mới, câu hỏi mới, biểu đồ mới, hàm mới trong `src/`, mô hình mới |
| `fix` | Sửa lỗi: code chạy sai, số liệu sai, lỗi tiền xử lý |
| `docs` | Chỉ sửa tài liệu / chữ: `README.md`, `LLM_USAGE.md`, `AGENTS.md`, các ô Markdown trong notebook |
| `refactor` | Tổ chức lại code mà không đổi kết quả (ví dụ: chuyển code từ notebook sang `src/`) |
| `style` | Chỉ định dạng: đổi tên biến, xuống dòng, thứ tự import, không đổi logic |
| `test` | Thêm / sửa kiểm tra (`assert`, kiểm tra số dòng, ...) |
| `chore` | Việc lặt vặt khác: `environment.yml`, `.gitignore`, `.gitattributes`, cấu trúc thư mục |

### 1.3. Scope (không bắt buộc)

`eda`, `q1`, `q2`, `q3`, `q4`, `ml`, `src`, `env`, `readme`, `slides`.

### 1.4. Subject

- Dạng mệnh lệnh, viết thường, không có dấu chấm cuối: `add`, `fix`, `update`, `remove` (không viết `added`, `adds`).
- Tối đa khoảng 72 ký tự.
- Nếu cần giải thích thêm: để một dòng trống rồi viết phần body (tiếng Anh).

### 1.5. Ví dụ

```
feat(eda): add missing-value analysis by location
feat(q2): add bootstrap confidence interval for seasonal rainfall
fix(q1): drop duplicated rows before merging station metadata
docs(readme): add key findings
docs: log LLM usage for q3
refactor(src): move cleaning functions out of notebook 01
chore(env): add seaborn to environment.yml
```

Ví dụ **sai**: `update`, `Cập nhật notebook`, `Added Q1 analysis.`, `feat: q1 (Co-Authored-By: Claude ...)`.

## 2. Quy định sử dụng AI của đồ án (mục 6 đề bài)

- AI chỉ được dùng như **người hướng dẫn**: giải thích khái niệm, thông báo lỗi, cách dùng hàm thư viện, review code.
- AI **không được viết thay** phần phân tích, câu trả lời cho các câu hỏi, kết luận hay phần phản tư cá nhân. Hãy gợi ý, giải thích, đặt câu hỏi ngược lại để thành viên tự làm.
- Thành viên phải giải thích được **từng dòng** code đã nộp. Ưu tiên code đơn giản, dùng các công cụ đã học trong môn (NumPy, pandas, Matplotlib, scikit-learn).
- Mỗi lần dùng AI đáng kể phải ghi vào `LLM_USAGE.md` (ngày, thành viên, công cụ, đã hỏi gì, đã dùng / chỉnh sửa câu trả lời thế nào). Không xóa file này.

## 3. Quy ước làm việc trong repo

- **Nhánh:** không commit thẳng lên `main`. Mỗi người làm trên nhánh riêng, đặt tên `<tên>/<việc>` (ví dụ `binh/q3`, `thanh/eda`), rồi mở Pull Request để người còn lại review.
- **Dữ liệu:** không commit file dữ liệu (`data/raw/`, `data/processed/` đã nằm trong `.gitignore`). Đọc dữ liệu bằng đường dẫn tương đối, ví dụ `DATA_RAW / "weatherAUS.csv"`.
- **Môi trường:** dùng conda env `australia-weather` (`environment.yml`). Thêm thư viện mới thì cập nhật `environment.yml` trong cùng commit (`chore(env): ...`).
- **Notebook:**
  - Import và thiết lập chỉ đặt ở ô đầu tiên; seed cố định `RANDOM_STATE = 42`.
  - Không ghi đè dữ liệu gốc (`df_clean = clean(df_raw)`, không `df = clean(df)`).
  - Sau mỗi bước làm thay đổi dữ liệu (lọc, merge, bỏ dòng): in ra và giải thích số dòng.
  - Mỗi biểu đồ có tiêu đề, nhãn trục, đơn vị, chú thích.
  - Chạy *Restart Kernel and Run All Cells* trước khi commit notebook.
- **Code dùng lại:** đặt trong `src/` thay vì copy giữa các notebook.
