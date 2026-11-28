# Australia Weather Analysis

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa CNTT, Trường ĐH Khoa học Tự nhiên – ĐHQG-HCM.

## Thành viên – Nhóm Jolibee

| Họ tên | MSSV | GitHub |
|---|---|---|
| Nguyễn Nhựt Thanh | 23120198 | [Nut05](https://github.com/Nut05) |
| Nguyễn Ngọc Bình | 23120218 | [nngoccbinnh1902](https://github.com/nngoccbinnh1902) |

## Phân công

Nhóm 2 người → 4 câu hỏi: 2 câu phân tích và 2 câu machine learning. Mỗi thành viên phụ trách 1 câu phân tích và 1 câu ML.

| Câu hỏi | Người phụ trách | Loại | Tiêu chí (D1–D6) | Notebook |
|---|---|---|---|---|
| Q1 | Nguyễn Nhựt Thanh | Phân tích | D3, D4, D5, D6 | `02_analysis_q1.ipynb` |
| Q2 | Nguyễn Ngọc Bình | Phân tích | D1, D2, D3, D4, D5, D6 | `02_analysis_q2.ipynb` |
| Q3 | Nguyễn Nhựt Thanh | Machine learning | – | `03_ml_question_q3.ipynb` |
| Q4 | Nguyễn Ngọc Bình | Machine learning | – | `03_ml_question_q4.ipynb` |

| Công việc chung | Người phụ trách |
|---|---|
| Thu thập & khám phá dữ liệu (`01_collection_exploration.ipynb`) | _TODO_ |
| README, `environment.yml`, `LLM_USAGE.md` | _TODO_ |
| Slides | _TODO_ |

## Dữ liệu

| | |
|---|---|
| **Tên** | Rain in Australia (`weatherAUS.csv`) |
| **Nguồn** | Kaggle – <https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package> |
| **Đơn vị thu thập gốc** | Australian Bureau of Meteorology (BoM) – <http://www.bom.gov.au/climate/data> |
| **Người tổng hợp** | Graham Williams (dự án Rattle); Joe Young đăng lên Kaggle (cập nhật lần cuối 11/12/2020) |
| **License** | Kaggle ghi "Other (specified in description)": *Copyright Commonwealth of Australia 2010, Bureau of Meteorology*. BoM cho phép dự án `rattle` dùng dữ liệu với điều kiện ghi nguồn; theo [trang Copyright của BoM](https://www.bom.gov.au/copyright) (truy cập 21/11/2026), nội dung không gắn CC BY chỉ được dùng cho cá nhân / trong tổ chức, không phân phối lại, không thương mại. Nhóm dùng cho học tập, **không commit dữ liệu** vào repo và ghi nguồn: *"Data source: Australian Bureau of Meteorology (www.bom.gov.au), © Bureau of Meteorology, via the rattle package and Kaggle."* |
| **Kích thước** | 145.460 dòng × 23 cột (~14 MB) |
| **Phạm vi** | Quan sát thời tiết hằng ngày tại 49 địa điểm ở Úc, từ 01/11/2007 đến 25/06/2017 |
| **Một dòng** | Quan sát thời tiết của một địa điểm trong một ngày |

### Dữ liệu bổ sung

| | |
|---|---|
| **Bảng trạm** | `src/stations.py`: bang / vùng lãnh thổ của 49 trạm và nhãn ven biển / nội địa (trạm cách bờ biển hơn khoảng 50 km là nội địa), nhóm lập tay theo vị trí địa lý. Dùng cho Q2 (ghép theo `Location`) và Q4 (phân tích lỗi theo bang) |

### Các notebook công khai liên quan


## Câu hỏi

1. **Q1 (phân tích – Thanh)** – Áp suất tụt mạnh trong ngày có báo trước mưa ngày mai không? Dấu hiệu này mạnh yếu ra sao theo độ ẩm buổi chiều, và có khác nhau giữa nơi có mùa mưa vào mùa hè (như Darwin), nơi có mùa mưa vào mùa đông (như Perth) và nơi không có mùa mưa rõ rệt (như Sydney) không?
    - *Đo bằng gì:* ngày áp suất tụt mạnh là ngày có mức tụt áp suất từ 9 giờ sáng đến 3 giờ chiều nằm trong nhóm 20% lớn nhất của cùng trạm, cùng tháng trong năm; mưa ngày mai là mưa trên 1 mm trong khoảng từ 9 giờ sáng ngày mai đến 9 giờ sáng ngày kia (không dùng `RainTomorrow` vì khoảng thời gian của nó trùng với số đo 3 giờ chiều); độ mạnh của dấu hiệu là chênh lệch tỉ lệ mưa (tính bằng điểm phần trăm) giữa ngày áp suất tụt mạnh và ngày khác, so trong cùng trạm, cùng tháng, cùng `RainToday`, kèm khoảng tin cậy 95%.
    - *Tiêu chí:* D3 (mức tụt áp suất so với mức bình thường của cùng trạm, cùng tháng; nhãn mưa đúng ngày hôm sau), D4 (so trong cùng trạm, cùng tháng, cùng `RainToday`; tách theo `Humidity3pm` và vùng mưa), D5 (bootstrap theo trạm), D6 (so với `RainTomorrow`, đổi ngưỡng 10% / 20% / 30%, so thang điểm phần trăm với thang tỉ lệ).
    - *Động lực:* nông dân, người đi biển, người tổ chức việc ngoài trời thường xem áp suất tụt là dấu hiệu sắp mưa; câu trả lời cho biết dấu hiệu này đáng tin tới đâu và ở vùng nào thì không nên dựa vào.
    - Chi tiết: `02_analysis_q1.ipynb`; mô tả câu hỏi ở `01_collection_exploration.ipynb`, mục 3.1.1.
2. **Q2 (phân tích – Bình)** – Những ngày thời tiết dễ gây cháy rừng (nóng ≥ 35 °C, độ ẩm lúc 3 giờ chiều ≤ 20 %, gió giật ≥ 50 km/h) thường rơi vào tháng nào, và vùng nội địa có nhiều ngày như vậy hơn ven biển là vì nội địa nóng hơn, hay vì cùng một mức nóng thì nội địa vẫn khô và gió hơn?
    - *Đo bằng gì:* "ngày dễ cháy" là ngày đạt cùng lúc ba ngưỡng trên; ven biển / nội địa theo bảng trạm `src/stations.py` (trạm cách bờ biển hơn khoảng 50 km là nội địa); dùng tỉ lệ ngày dễ cháy (không dùng số ngày, vì các trạm bắt đầu đo vào những năm khác nhau); so hai vùng bằng risk ratio (nội địa / ven biển) và chênh lệch điểm %, kèm khoảng tin cậy 95%; "cùng mức nóng" là so trong từng khoảng nhiệt độ và chuẩn hoá trực tiếp theo phân bố nhiệt độ của nội địa.
    - *Tiêu chí:* D1 (ghép bảng trạm theo `Location`, kiểm tra số dòng và khoá không khớp), D2 (số ngày khô liên tiếp trên chuỗi ngày đầy đủ, pivot trạm × tháng), D3 (`FireDay`, `DryStreak`, `FFDI`, `FireYear`, khoảng nhiệt độ), D4 (so trong cùng khoảng nhiệt độ, chuẩn hoá trực tiếp theo nhiệt độ), D5 (bootstrap theo khối năm mùa cháy và theo trạm), D6 (8 lựa chọn khác: ngưỡng, cách chia vùng, bỏ trạm nhiệt đới, FFDI, giai đoạn, chỉ tháng 10–3; thêm kiểm tra bỏ 3 trạm vùng trung tâm).
    - *Động lực:* lực lượng cứu hoả và chính quyền địa phương cần biết tháng nào thường có cả nắng nóng, độ ẩm thấp và gió giật mạnh để bố trí lịch trực và cân nhắc hạn chế đốt lửa ngoài trời; so hai vùng ở cùng mức nhiệt cho biết khi nào ven biển cũng cần được chú ý trong các đợt cảnh báo nắng nóng.
    - Chi tiết: `02_analysis_q2.ipynb`; mô tả câu hỏi ở `01_collection_exploration.ipynb`, mục 3.1.2.
3. **Q3 (ML – Thanh)** – Lúc 3 giờ chiều, dựa vào thời tiết trong ngày, dự đoán được đêm nay có sương giá hay không (nhiệt độ thấp nhất ≤ 2 °C) ở các trạm hay có sương giá trong mùa lạnh chính xác tới đâu, so với cách đoán đêm nay giống đêm qua?
    - *Bài toán:* nhãn là `MinTemp` của ngày hôm sau ≤ 2 °C (ghép theo ngày); phạm vi từ tháng 5 đến tháng 9 ở 19 trạm có ≥ 10% đêm sương giá trong giai đoạn train; bỏ những ngày đã ≤ 2 °C trước 3 giờ chiều. Loại `MaxTemp`, `Sunshine`, `WindGust*`, `RainTomorrow` vì rò rỉ dữ liệu.
    - *Cách làm:* chia theo thời gian (train từ 2008 đến 2014, test từ 2015 đến 2017), cross-validation cửa sổ mở rộng theo năm; baseline lớp đa số và cách đoán giống đêm qua; Logistic Regression và HistGradientBoosting trong `Pipeline`; metric chính PR-AUC.
    - *Động lực:* người trồng trọt phải quyết định từ chiều có chống sương giá cho đêm nay hay không; câu trả lời cho biết số đo lúc 3 giờ chiều giúp được bao nhiêu so với kinh nghiệm nhìn đêm qua.
    - Chi tiết: `03_ml_question_q3.ipynb`.
4. **Q4 (ML – Bình)** – Ở 16 trạm không có chậu đo bốc hơi, có thể ước lượng lượng bốc hơi mỗi ngày (mm) từ nhiệt độ, độ ẩm, gió và mưa chính xác tới đâu (kiểm tra trên các trạm có chậu đo mà mô hình chưa từng thấy), so với cách lấy trung bình của tháng đó từ các trạm khác? Mô hình dựa vào những yếu tố thời tiết nào nhiều nhất?
    - *Bài toán:* hồi quy `Evaporation` (mm, 24 giờ đến 9 giờ sáng ngày *t*) từ số đo lúc 9 giờ sáng ngày *t* và số đo của ngày *t − 1* (ghép theo ngày), cùng các biến dẫn xuất VPD, biên độ nhiệt và tháng; chỉ dùng thiết bị mà các trạm cần ước lượng có (loại `Sunshine`, mây, áp suất); bỏ giá trị > 30 mm và những ngày sau một ngày không đo, vì đó là lượng cộng dồn nhiều ngày.
    - *Cách làm:* chia theo trạm (`GroupShuffleSplit`: 26 trạm train, 7 trạm test), cross-validation `GroupKFold` theo trạm; ba baseline (trung bình chung, trung bình theo tháng, trung bình tháng của các trạm cùng bang); Ridge và HistGradientBoosting trong `Pipeline`; metric chính MAE (mm/ngày); phân tích lỗi trên cả 33 trạm qua dự đoán ngoài fold; permutation importance.
    - *Động lực:* nông dân và cơ quan thuỷ lợi dùng lượng bốc hơi để lập kế hoạch tưới và phân bổ nước; câu trả lời cho biết một "cảm biến ảo" từ các số đo sẵn có thay được chậu đo tới đâu, và ở loại trạm nào cần thận trọng.
    - Chi tiết: `03_ml_question_q4.ipynb`.

## Kết quả chính

_TODO: 3–5 phát hiện quan trọng nhất, nhấn mạnh phát hiện bất ngờ nhất._

## Hạn chế

_TODO: hạn chế của dữ liệu, phương pháp và phạm vi._

## Hướng phát triển

_TODO: câu hỏi, dữ liệu hoặc phương pháp sẽ bổ sung nếu có thêm thời gian._

## Phản tư cá nhân

### Nguyễn Nhựt Thanh

_TODO: khó khăn gặp phải và cách vượt qua; điều đã học; cách đã dùng công cụ LLM._

### Nguyễn Ngọc Bình

_TODO: khó khăn gặp phải và cách vượt qua; điều đã học; cách đã dùng công cụ LLM._

## Cấu trúc thư mục

```
australia-weather-analysis/
├── README.md
├── environment.yml           # môi trường conda
├── LLM_USAGE.md              # nhật ký sử dụng công cụ LLM
├── data/
│   ├── raw/                  # dữ liệu gốc (không commit)
│   └── processed/            # dữ liệu đã xử lý (không commit)
├── src/                      # các module Python dùng lại
│   ├── cleaning.py           # bước làm sạch chung (kế hoạch ở mục 2.7 notebook 01)
│   └── stations.py           # bảng trạm: bang, ven biển / nội địa
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis_q1.ipynb        # Q1
│   ├── 02_analysis_q2.ipynb        # Q2
│   ├── 03_ml_question_q3.ipynb     # Q3
│   └── 03_ml_question_q4.ipynb     # Q4
└── slides.pdf
```

## Cách chạy

Các lệnh dưới đây chạy trong terminal Linux (Ubuntu / WSL) đã cài conda.

**1. Tạo môi trường**

```bash
conda env create -f environment.yml
conda activate australia-weather
```

**2. Tải dữ liệu** vào `data/raw/`

```bash
curl -L -o data/raw/weather.zip https://www.kaggle.com/api/v1/datasets/download/jsphyg/weather-dataset-rattle-package
unzip -o data/raw/weather.zip -d data/raw && rm data/raw/weather.zip
wc -l data/raw/weatherAUS.csv   # kỳ vọng: 145461 (gồm 1 dòng tiêu đề)
```

Nếu `curl` trả về file rỗng (Kaggle từ chối `curl` 7.81 của Ubuntu 22.04), thêm `-A "curl/8.10.0"` vào lệnh tải Kaggle. Nếu máy chưa có `unzip`, dùng `python3 -m zipfile -e data/raw/weather.zip data/raw`.

Hoặc tải thủ công từ trang Kaggle ở trên và giải nén `weatherAUS.csv` vào `data/raw/`.

**3. Chạy notebook theo thứ tự**

```bash
jupyter lab
```

Mở thư mục `notebooks/` và chạy lần lượt `01` → `02` (`02_analysis_q1`, `02_analysis_q2`) → `03` (`03_ml_question_q3`, `03_ml_question_q4`). Mỗi notebook tự đọc dữ liệu từ `data/raw/` (*Kernel → Restart Kernel and Run All Cells*).

## Quy trình làm việc nhóm (Git)

- Nhánh `main` luôn chạy được từ đầu đến cuối.
- Mỗi thành viên làm việc trên nhánh riêng, mở Pull Request để người còn lại review trước khi merge vào `main`.
- Trước mỗi commit notebook: *Restart Kernel and Run All Cells*.
- Commit message viết bằng tiếng Anh theo chuẩn Conventional Commits: `<type>(<scope>): <subject>`, subject viết thường, dạng mệnh lệnh, không có dấu chấm cuối.
  - Type: `feat`, `fix`, `docs`, `refactor`, `style`, `test`, `chore`.
  - Scope (tuỳ chọn): `eda`, `q1`–`q4`, `ml`, `src`, `env`, `readme`, `slides`.
  - Ví dụ: `feat(q2): add bootstrap confidence interval for seasonal rainfall`.
- Commit và Pull Request không thêm dòng `Co-Authored-By` hay chữ ký của công cụ AI.
