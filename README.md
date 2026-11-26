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
| Q1 | Nguyễn Nhựt Thanh | Phân tích | D3, D4, D5, D6 | `02_q1_analysis.ipynb` → gộp vào `02_analysis.ipynb` |
| Q2 | Nguyễn Ngọc Bình | Phân tích | _TODO_ | `02_q2_analysis.ipynb` → gộp vào `02_analysis.ipynb` |
| Q3 | Nguyễn Nhựt Thanh | Machine learning | – | `03_q3_ml.ipynb` → gộp vào `03_ml_question.ipynb` |
| Q4 | Nguyễn Ngọc Bình | Machine learning | – | `03_ml_question.ipynb` |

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

### Các notebook công khai liên quan


## Câu hỏi

1. **Q1 (phân tích – Thanh)** – Áp suất tụt mạnh trong ngày có báo trước mưa ngày mai không, và dấu hiệu này mạnh yếu ra sao khi trời khô hay ẩm, ở vùng mưa mùa hè, mưa đều quanh năm hay mưa mùa đông?
    - *Đo bằng gì:* "sụt áp mạnh" là ngày có mức tụt áp suất 9 giờ sáng → 3 giờ chiều nằm trong nhóm 20% lớn nhất của cùng trạm, cùng tháng trong năm; "mưa ngày mai" là mưa > 1 mm từ 9 giờ sáng ngày mai → 9 giờ sáng ngày kia (không dùng `RainTomorrow` vì khoảng thời gian của nó trùng với số đo 3 giờ chiều); độ mạnh của dấu hiệu là chênh lệch tỉ lệ mưa (điểm %) giữa ngày sụt áp mạnh và ngày khác, so trong cùng trạm, cùng tháng, cùng `RainToday`, kèm khoảng tin cậy 95%.
    - *Tiêu chí:* D3 (mức tụt áp so với bình thường của trạm–tháng, nhãn mưa đúng ngày hôm sau), D4 (so trong cùng trạm–tháng–`RainToday`, tách theo `Humidity3pm` và vùng mưa), D5 (bootstrap theo trạm), D6 (so với `RainTomorrow`, đổi ngưỡng 10% / 20% / 30%, so thang điểm % với thang tỉ lệ).
    - *Động lực:* nông dân, người đi biển, người tổ chức việc ngoài trời thường xem "áp suất tụt" là dấu hiệu sắp mưa; câu trả lời cho biết dấu hiệu này đáng tin tới đâu và ở vùng nào thì không nên dựa vào.
    - Chi tiết: `01_collection_exploration.ipynb`, mục 3.1.
2. **Q2 (phân tích – Bình)** – _TODO_
3. **Q3 (ML – Thanh)** – Lúc 3 giờ chiều, dựa vào thời tiết trong ngày, dự đoán được đêm nay có sương giá hay không (nhiệt độ thấp nhất ≤ 2 °C) ở các trạm hay có sương giá trong mùa lạnh chính xác tới đâu, so với cách đoán "đêm nay giống đêm qua"?
    - *Bài toán:* nhãn là `MinTemp` của ngày hôm sau ≤ 2 °C (ghép theo ngày); phạm vi tháng 5–9 ở 19 trạm có ≥ 10% đêm sương giá trong giai đoạn train; bỏ những ngày đã ≤ 2 °C trước 3 giờ chiều. Loại `MaxTemp`, `Sunshine`, `WindGust*`, `RainTomorrow` vì rò rỉ dữ liệu.
    - *Cách làm:* chia theo thời gian (train 2008–2014, test 2015–2017), cross-validation cửa sổ mở rộng theo năm; baseline lớp đa số và "giống đêm qua"; Logistic Regression và HistGradientBoosting trong `Pipeline`; metric chính PR-AUC.
    - *Động lực:* người trồng trọt phải quyết định từ chiều có chống sương giá cho đêm nay hay không; câu trả lời cho biết số đo lúc 3 giờ chiều giúp được bao nhiêu so với kinh nghiệm nhìn đêm qua.
    - Chi tiết: `03_q3_ml.ipynb`.
4. **Q4 (ML – Bình)** – _TODO_

## Kết quả chính

_TODO: 3–5 phát hiện quan trọng nhất (điền sau khi phân tích xong)._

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
│   └── cleaning.py           # bước làm sạch chung (kế hoạch ở mục 2.7 notebook 01)
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb
│   ├── 02_q1_analysis.ipynb  # bản làm việc riêng của Q1, sẽ gộp vào 02_analysis
│   ├── 02_q2_analysis.ipynb  # bản làm việc riêng của Q2, sẽ gộp vào 02_analysis
│   ├── 03_ml_question.ipynb
│   └── 03_q3_ml.ipynb        # bản làm việc riêng của Q3, sẽ gộp vào 03_ml_question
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

Hoặc tải thủ công từ trang Kaggle ở trên và giải nén `weatherAUS.csv` vào `data/raw/`.

**3. Chạy notebook theo thứ tự**

```bash
jupyter lab
```

Mở thư mục `notebooks/` và chạy lần lượt `01` → `02` → `03` (mỗi notebook: *Kernel → Restart Kernel and Run All Cells*).

## Quy trình làm việc nhóm (Git)

- Nhánh `main` luôn chạy được từ đầu đến cuối.
- Mỗi thành viên làm việc trên nhánh riêng, mở Pull Request để người còn lại review trước khi merge vào `main`.
- Trước mỗi commit notebook: *Restart Kernel and Run All Cells*.
- Commit message viết bằng tiếng Anh theo chuẩn Conventional Commits: `<type>(<scope>): <subject>`, subject viết thường, dạng mệnh lệnh, không có dấu chấm cuối.
  - Type: `feat`, `fix`, `docs`, `refactor`, `style`, `test`, `chore`.
  - Scope (tuỳ chọn): `eda`, `q1`–`q4`, `ml`, `src`, `env`, `readme`, `slides`.
  - Ví dụ: `feat(q2): add bootstrap confidence interval for seasonal rainfall`.
- Commit và Pull Request không thêm dòng `Co-Authored-By` hay chữ ký của công cụ AI.
