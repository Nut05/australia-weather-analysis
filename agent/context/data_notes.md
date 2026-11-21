# Ghi chú về dữ liệu

Chỉ ghi điều **đã kiểm tra**. Ghi ngày và người kiểm tra. Điều chưa chắc thì đánh dấu _(chưa kiểm chứng)_.

## Nguồn
- Kaggle: <https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package>, uploader Joe Young, cập nhật lần cuối 2020-12-11.
- Nguồn gốc: Australian Bureau of Meteorology (BoM); Graham Williams (dự án Rattle) tổng hợp.
- License trên Kaggle: "Other (specified in description)", mô tả ghi *Copyright Commonwealth of Australia 2010, Bureau of Meteorology*. Điều khoản chi tiết của BoM _(chưa kiểm chứng)_.
- Kaggle: khoảng 858 notebook công khai (kernelCount tại 2026-11-21).
- Tải không cần đăng nhập: `https://www.kaggle.com/api/v1/datasets/download/jsphyg/weather-dataset-rattle-package` → zip chứa `weatherAUS.csv` (~14 MB).

## Cấu trúc (kiểm tra 2026-11-21 — thanh)
- 145.460 dòng × 23 cột. Một dòng = quan sát thời tiết của một `Location` trong một `Date`.
- Không có dòng trùng lặp; không trùng cặp (`Date`, `Location`).
- `Date` từ 2007-11-01 đến 2017-06-25; 49 địa điểm.
- Ngày bắt đầu khác nhau giữa các trạm: 23 trạm từ 2009-01-01, 15 trạm từ 2008-12-01, 6 trạm từ 2008-07-01, 3 trạm từ 2013-03-01.
- Mỗi trạm có khoảng 97% số ngày trong khoảng của nó (min 96,9%, trung vị 97,1%) → có ngày bị thiếu hẳn dòng.
- Ít dòng nhất: Katherine (1.578 dòng); nhiều nhất: 3.436 dòng.
- Giá trị thiếu trong CSV ghi là `NA` (pandas tự đọc thành NaN).

## Biến mục tiêu và định nghĩa
- `RainToday` = "Yes" **khi và chỉ khi** `Rainfall` > 1 mm (khớp 100% trên các dòng có cả hai giá trị).
- `RainTomorrow` (ngày t) **trùng 100%** với `RainToday` của ngày t+1 cùng địa điểm (142.017 cặp ngày liên tiếp).
  → Cảnh báo leakage: không dùng bất kỳ thông tin nào của ngày t+1 làm đặc trưng khi dự đoán `RainTomorrow`.
- `RainTomorrow`: No 110.316, Yes 31.877, thiếu 3.267 → Yes ≈ 22,4% (lệch lớp; accuracy dễ gây hiểu nhầm).

## Dữ liệu thiếu
- Tỉ lệ thiếu cao nhất: `Sunshine` 48,0%, `Evaporation` 43,2%, `Cloud3pm` 40,8%, `Cloud9am` 38,4%, `Pressure9am` 10,4%, `Pressure3pm` 10,3%, `WindDir9am` 7,3%, `WindGustSpeed` 7,1%.
- Thiếu **theo trạm** (cột thiếu 100% ở cả trạm): `Sunshine` 19 trạm, `Evaporation` 16, `Cloud9am`/`Cloud3pm` 12, `Pressure9am`/`Pressure3pm` 4, `WindGustDir`/`WindGustSpeed` 2.
  → Nhiều khả năng do trạm không có thiết bị đo, không phải thiếu ngẫu nhiên. Cân nhắc khi điền giá trị thiếu.

## Khoảng giá trị (sơ bộ)
- `Rainfall` max 371 mm.
- `MinTemp` từ −8,5 đến 33,9 °C; `MaxTemp` từ −4,8 đến 48,1 °C.
- Chưa kiểm tra kỹ outlier của các cột khác.
