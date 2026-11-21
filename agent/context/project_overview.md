# Tóm tắt đề bài

Nguồn: `CSC17104_2026_Final_Project.pdf` (không có trong repo). Nếu khác biệt, đề gốc là chuẩn.

## Yêu cầu dữ liệu
- Dữ liệu thật, công khai; ≥ ~3.000 dòng và ~10 cột; có license, biết ai thu thập và thu thập thế nào.
- Không dùng dữ liệu "đồ chơi" (Iris, Titanic). Nếu đã có notebook công khai → liệt kê trong README và nêu câu hỏi của nhóm khác ở đâu. Dùng lại câu hỏi / code không trích dẫn = đạo văn.

## Câu hỏi
- 2 × số thành viên câu (nhóm 2 người → 4 câu), mỗi người phụ trách 2. Ít nhất 1 câu dùng ML.
- Mỗi câu: câu hỏi cụ thể + động lực (ai quan tâm, hỗ trợ quyết định gì).
- Câu không dùng ML: dùng rõ ràng ≥ 2 tiêu chí; cả nhóm phủ ≥ 4 / 6:

| Mã | Tiêu chí |
|---|---|
| D1 | Kết hợp dữ liệu: merge với bảng / bộ dữ liệu khác, kiểm tra số dòng trước–sau, khoá không khớp |
| D2 | Reshape & thời gian: pivot/melt, resample, rolling window, lag, so sánh theo kỳ |
| D3 | Biến dẫn xuất có lý do |
| D4 | Kiểm soát biến gây nhiễu: pattern có còn đúng trong từng nhóm con / sau khi tính tới biến thứ ba |
| D5 | Định lượng độ bất định: khoảng tin cậy (bootstrap), kiểm định, effect size |
| D6 | Kiểm tra độ vững: kết luận có đổi khi đổi quy tắc làm sạch, ngưỡng outlier, khung thời gian |

- **Không đạt:** chỉ một `groupby` / `value_counts` / `describe` + một biểu đồ; mô tả một biến; câu hỏi có đáp án hiển nhiên.

## Câu hỏi ML
1. Bài toán dự đoán có người dùng rõ ràng, chỉ dùng đặc trưng có sẵn tại thời điểm dự đoán; liệt kê cột bị loại để tránh leakage.
2. Chia dữ liệu hợp lý: theo thời gian (dữ liệu thời gian), theo nhóm (nhiều dòng cùng thực thể).
3. So sánh ≥ 2 mô hình và một baseline đơn giản; mọi tiền xử lý trong `Pipeline` của scikit-learn.
4. Tinh chỉnh bằng cross-validation chỉ trên train; đánh giá test **một lần**; giải thích metric.
5. Phân tích lỗi: sai ở nhóm con nào, khoảng giá trị nào, ví dụ dòng cụ thể.
6. Diễn giải (vd. permutation importance) và trả lời câu hỏi ban đầu.

## Mỗi câu hỏi khi phân tích
- Mô tả tiền xử lý bằng Markdown; sau mỗi bước đổi dữ liệu báo số dòng và giải thích.
- Giải thích phương pháp và vì sao phù hợp.
- ≥ 2 biểu đồ đủ tiêu đề, trục, đơn vị, chú thích; trả lời bằng số cụ thể; ý nghĩa thực tế, điều bất ngờ, hạn chế.

## Tổng kết & phản tư
- 3–5 phát hiện chính (nhấn phát hiện bất ngờ nhất), hạn chế, hướng phát triển.
- Phản tư cá nhân mỗi người: khó khăn và cách vượt qua, điều học được, cách dùng LLM.

## Sản phẩm nộp
`README.md`, `environment.yml`, `LLM_USAGE.md`, `data/raw`, `data/processed` (file lớn không commit), `src/`, `notebooks/01_collection_exploration.ipynb`, `02_analysis.ipynb` (tách theo câu nếu lớn), `03_ml_question.ipynb`, `slides.pdf`.

README phải có: thành viên + MSSV; phân công câu hỏi; mô tả dữ liệu, nguồn, license, notebook công khai liên quan; danh sách câu hỏi; phát hiện chính; cách chạy (tạo env, tải dữ liệu, chạy notebook theo thứ tự).

## Thuyết trình & vấn đáp
- 15 phút trình bày + 10 phút hỏi đáp. Kể câu chuyện dữ liệu, không đọc code từng dòng. Mỗi người trình bày câu hỏi của mình.
- Giảng viên có thể hỏi bất kỳ ai về bất kỳ phần nào. Điểm cá nhân có thể khác điểm nhóm, dựa trên vấn đáp và lịch sử Git.

## Dùng LLM
- Chỉ dùng như người hướng dẫn (giải thích khái niệm, lỗi, hàm). Không dùng để viết phân tích, câu trả lời, phản tư.
- Ghi mỗi lần dùng đáng kể vào `LLM_USAGE.md`: công cụ, đã hỏi gì, đã dùng / chỉnh sửa thế nào.
- Phải giải thích được mọi dòng đã nộp.
