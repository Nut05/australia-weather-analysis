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
| Q1 | Nguyễn Nhựt Thanh | Phân tích | _TODO_ | `02_analysis.ipynb` |
| Q2 | Nguyễn Ngọc Bình | Phân tích | D1, D2, D3, D4, D5, D6 | `02_analysis_q2.ipynb` |
| Q3 | Nguyễn Nhựt Thanh | Machine learning | – | `03_ml_question.ipynb` |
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

Kaggle có hơn 850 notebook công khai dùng bộ dữ liệu này; phần lớn tập trung dự đoán `RainTomorrow`.

| Notebook | Tác giả | Nội dung chính | Câu hỏi của nhóm khác ở điểm nào |
|---|---|---|---|
| [Prog4DS-Final-Project](https://github.com/ThanhChuong12/Prog4DS-Final-Project) (đồ án CSC17104 năm 2025) | Lê Hà Thanh Chương, Võ Trần Duy Hoàng, Trần Đình Thi | 6 câu: áp suất × độ ẩm, tính mùa, biên độ nhiệt × nắng, động lực gió, so sánh cách điền thiếu, so sánh LR / RF / XGBoost theo Recall | _TODO_ |
| [Rain tomorrow – leakage-safe, explainable](https://www.kaggle.com/code/jsphyg/rain-tomorrow-leakage-safe-explainable) | Joe Young | Dự đoán `RainTomorrow`, chia dữ liệu theo thời gian | _TODO_ |
| _TODO_ | | | |

## Câu hỏi

1. **Q1 (phân tích – Thanh)** – _TODO_
2. **Q2 (phân tích – Bình)** – Những ngày thời tiết dễ gây cháy rừng (nóng ≥ 35 °C, độ ẩm lúc 3 giờ chiều ≤ 20 %, gió giật ≥ 50 km/h) thường rơi vào tháng nào, và vùng nội địa có nhiều ngày như vậy hơn ven biển là vì nội địa nóng hơn, hay vì cùng một mức nóng thì nội địa vẫn khô và gió hơn?
3. **Q3 (ML – Thanh)** – _TODO_
4. **Q4 (ML – Bình)** – Ở 16 trạm không có chậu đo bốc hơi, có thể ước lượng lượng bốc hơi mỗi ngày (mm) từ nhiệt độ, độ ẩm, gió và mưa chính xác tới đâu (kiểm tra trên các trạm có chậu đo mà mô hình chưa từng thấy), so với cách lấy trung bình của tháng đó từ các trạm khác? Yếu tố nào quyết định lượng bốc hơi?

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
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb           # Q1
│   ├── 02_analysis_q2.ipynb        # Q2
│   ├── 03_ml_question.ipynb        # Q3 + tổng kết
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

Mở thư mục `notebooks/` và chạy lần lượt `01` → `02` (`02_analysis`, `02_analysis_q2`) → `03` (`03_ml_question_q4`, rồi `03_ml_question` vì phần tổng kết nằm ở đây). Mỗi notebook tự đọc dữ liệu từ `data/raw/` (*Kernel → Restart Kernel and Run All Cells*).

## Quy trình làm việc nhóm (Git)

- Nhánh `main` luôn chạy được từ đầu đến cuối.
- Mỗi thành viên làm việc trên nhánh riêng, mở Pull Request để người còn lại review trước khi merge vào `main`.
- Trước mỗi commit notebook: *Restart Kernel and Run All Cells*.
- Commit message viết bằng tiếng Anh theo chuẩn Conventional Commits: `<type>(<scope>): <subject>`, subject viết thường, dạng mệnh lệnh, không có dấu chấm cuối.
  - Type: `feat`, `fix`, `docs`, `refactor`, `style`, `test`, `chore`.
  - Scope (tuỳ chọn): `eda`, `q1`–`q4`, `ml`, `src`, `env`, `readme`, `slides`.
  - Ví dụ: `feat(q2): add bootstrap confidence interval for seasonal rainfall`.
- Commit và Pull Request không thêm dòng `Co-Authored-By` hay chữ ký của công cụ AI.
