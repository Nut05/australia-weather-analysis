# Notebook 01: license BoM và phần nhận xét mục 1–2

- **Ngày:** 2026-11-21
- **Thành viên:** thanh
- **Agent:** Claude Code

## Đã làm
- Giấy phép BoM: kết quả tìm kiếm ban đầu ghi "CC BY 4.0" là **sai** (tóm tắt quá đà). Thanh mở trang <https://www.bom.gov.au/copyright> bằng trình duyệt và dán nguyên văn: chỉ nội dung được ghi rõ mới là CC BY; mặc định chỉ dùng cá nhân / trong tổ chức, không phân phối lại, không thương mại. Viết lại mục 1.3 và dòng License trong README theo đó.
- Thanh báo giảng viên đã cho phép dùng AI viết phần nhận xét nếu sâu sắc, lời văn tự nhiên → ghi thành D-009, thêm dòng ngoại lệ trong `AGENTS.md`.
- Viết nháp 20 ô NHẬN XÉT mục 2, bảng 2.5.4, tóm tắt 2.7, bối cảnh 1.1, hạn chế 1.4, động lực 1.5.
- Thêm 3 ô code để các số liệu trích trong nhận xét có output đi kèm: giá trị lớn nhất của `Evaporation` / `WindGustSpeed` (2.3.3), hướng gió thiếu khi lặng gió (2.5.1), ngày cuối cùng mỗi trạm còn đo `Sunshine` (2.5.3). Ô 2.2.4 in thêm tên trạm theo ngày bắt đầu.
- Chạy `nbconvert --execute --inplace` trong env: 91 ô, không lỗi; đối chiếu số trong nhận xét với output.
- Phát hiện mới ghi vào `data_notes.md` (lặng gió, trạm ngừng đo nắng, mã mây 9 okta, gió đo bằng knot, baseline).

## File thay đổi
- `notebooks/01_collection_exploration.ipynb`
- `README.md` (dòng License), `AGENTS.md`, `LLM_USAGE.md`
- `agent/decisions.md` (D-009), `agent/progress.md`, `agent/context/data_notes.md`

## Vấn đề / còn dở
- D-009: chép nguyên văn email của giảng viên.
- Thanh cần đọc lại toàn bộ nhận xét, sửa giọng văn cho đúng ý mình, kiểm tra các dữ kiện lấy từ kiến thức ngoài dữ liệu (bão Yasi / Carlos, bão bụi Sydney 23/09/2009, mã mây 9 okta của WMO, hạn hán thiên niên kỷ, giả thuyết BoM ngừng chương trình đo nắng).
- Mục 3 (đặt câu hỏi) chưa làm: cần cả nhóm chốt Q1–Q4.

## Việc tiếp theo đề xuất
1. Thanh đọc lại notebook 01, điền dòng `LLM_USAGE.md`, commit trên nhánh `thanh/eda` và mở PR.
2. Họp với binh chốt 4 câu hỏi (mục 3), dựa trên phần "Các pattern có thể dẫn tới câu hỏi" ở 2.7.
3. Viết hàm làm sạch chung trong `src/` theo kế hoạch tiền xử lý ở 2.7.
