# Ghi chú về dữ liệu

Chỉ ghi điều **đã kiểm tra**. Ghi ngày và người kiểm tra. Điều chưa chắc thì đánh dấu _(chưa kiểm chứng)_.

## Nguồn
- Kaggle: <https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package>, uploader Joe Young, cập nhật lần cuối 2020-12-11.
- Nguồn gốc: Australian Bureau of Meteorology (BoM); Graham Williams (dự án Rattle) tổng hợp.
- License trên Kaggle: "Other (specified in description)", mô tả ghi *Copyright Commonwealth of Australia 2010, Bureau of Meteorology*. Trang <https://www.bom.gov.au/copyright> (Thanh mở bằng trình duyệt 2026-11-21; trang chặn truy cập tự động 403): **không** phải mọi nội dung đều CC BY 4.0 — chỉ nội dung được ghi rõ. Mặc định: *"for personal use, or use within your organisation. You must not supply it to any other person or use it for any commercial purpose."* Ghi nguồn tối thiểu *"© Bureau of Meteorology"*. → Không phân phối lại CSV (khớp D-005), chỉ dùng học tập, ghi nguồn.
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

## Bổ sung từ notebook 01 (chạy 2026-11-21 — thanh, env `australia-weather`)
- **3 tháng không có dòng nào ở mọi trạm: 2011-04, 2012-12, 2013-02** → độ phủ mỗi trạm chỉ ~97%; cẩn thận khi tính lag / rolling / ngày liên tiếp.
- Số trạm theo thời gian: 1 trạm từ 2007-11, 2 từ 2008-02, 8 từ 2008-07, ~46 từ 2009-01, 49 từ 2013-03 → so sánh giữa các năm bị ảnh hưởng bởi tập trạm thay đổi.
- 182 dòng thiếu toàn bộ 21 cột đo; 2.789 dòng thiếu ≥ 50% cột đo. Mỗi dòng thiếu trung bình 11,2% số cột.
- 3 dòng có `Cloud9am` / `Cloud3pm` = 9 (ngoài thang 0–8 okta): Sydney 2009-09-23, Canberra 2012-05-27, Woomera 2012-11-02. Không có vi phạm độ ẩm 0–100, giá trị âm, nắng > 24 giờ, MinTemp > MaxTemp.
- `Rainfall`: 64,1% ngày = 0 mm; trung vị 0; phân vị 95% = 13,0 mm; 99% = 37,4 mm; theo IQR thì 18% là "ngoại lai" (do phân bố dồn về 0). Lớn nhất: CoffsHarbour 2009-11-07 (371 mm), Darwin 2011-02-16 (367,6 mm).
- Nhãn hướng gió: 3 cột dùng cùng bộ 16 hướng la bàn. Tên địa điểm viết liền không dấu cách (vd. `CoffsHarbour`, `MelbourneAirport`), không có khoảng trắng thừa.
- Tương quan |r| ≥ 0,7: MaxTemp–Temp3pm 0,985; Pressure9am–Pressure3pm 0,961; MinTemp–Temp9am 0,902; MaxTemp–Temp9am 0,887; Temp9am–Temp3pm 0,861; MinTemp–MaxTemp 0,737; MinTemp–Temp3pm 0,709; Sunshine–Cloud3pm −0,704.
- Trung vị khi `RainTomorrow` = Yes so với No (chênh lệch / IQR): Sunshine 4,3 vs 9,4 giờ (−0,88); Humidity3pm 70 vs 47 % (0,79); Cloud3pm 7 vs 4 okta (0,60).
- Bảng chéo: nếu hôm nay mưa thì 46,4% hôm sau mưa; nếu hôm nay không mưa thì 15,2%.

## Bổ sung khi viết nhận xét notebook 01 (2026-11-21 — thanh + Claude, env `australia-weather`)
- Trạm bắt đầu sớm / muộn: Canberra 2007-11-01; Sydney 2008-02-01; Adelaide, Brisbane, Darwin, Hobart, Melbourne, Perth 2008-07-01; Katherine, Nhil, Uluru 2013-03-01.
- 182 dòng rỗng tập trung ở Newcastle (54), SalmonGums (28), Walpole (21), BadgerysCreek (21).
- **Hướng gió thiếu phần lớn do lặng gió:** `WindDir9am` thiếu 10.566, trong đó 8.745 dòng `WindSpeed9am` = 0; mọi dòng tốc độ 0 đều không có hướng. `WindDir3pm`: 1.112 / 4.228. → gán nhãn `Calm`.
- `WindGustDir` thiếu đi cùng `WindGustSpeed` (10.263 / 10.326). `Rainfall` và `RainToday` thiếu ở đúng cùng các dòng.
- **Sunshine ngừng đo:** 30 trạm có đo; 16 trạm ngừng trước 2017 — 11 trạm trong 24–29/04/2016, Adelaide / CoffsHarbour / Sale ngày 30/04/2014, Canberra 2012-11-28, Cobar 2010-07-24. Tỉ lệ thiếu `Sunshine` tăng từ ~37% (2009) lên 74% (2017) → test chia theo thời gian thiếu nhiều hơn train. Thiếu `Sunshine` không liên quan tới `RainTomorrow` (tỉ lệ Yes 22,6% khi có, 22,2% khi thiếu).
- Mây = 9 okta là mã WMO "bầu trời bị che khuất" (sương mù / bụi), không phải lỗi gõ; Sydney 2009-09-23 trùng trận bão bụi. → đổi thành NaN.
- Tốc độ gió đo bằng knot rồi đổi sang km/h: chỉ có các giá trị 0, 2, 4, 6, 7, 9, 11, 13, 15, 17, 19, 20...
- Giá trị đáng ngờ: `Evaporation` 145 mm (Williamtown 2016-12-19, cùng ngày mưa 58,2 mm), 220 ngày > 30 mm; `WindSpeed9am` 130 km/h (Newcastle 2017-01-18). `Humidity3pm` = 0 có 4 lần, đều ở Woomera.
- `Rainfall` dương nhỏ nhất 0,1 mm. Pearson `Rainfall`–`Humidity3pm` 0,26 nhưng Spearman 0,44 (Pearson đánh giá thấp vì phân bố dồn về 0).
- Baseline trên các dòng có cả `RainToday` và `RainTomorrow` (140.787): luôn đoán No → accuracy 77,8%; "mai giống hôm nay" → accuracy 76,2%, recall 46,8%, precision 46,4%.
