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
| Thu thập & khám phá dữ liệu (`01_collection_exploration.ipynb`) | Nguyễn Nhựt Thanh; Nguyễn Ngọc Bình viết mô tả Q2, Q4 ở mục 3 |
| Bước làm sạch chung (`src/cleaning.py`) | Nguyễn Nhựt Thanh |
| Bảng trạm (`src/stations.py`) | Nguyễn Ngọc Bình |
| README, `environment.yml`, `LLM_USAGE.md` | Nguyễn Nhựt Thanh; mỗi người tự viết phần câu hỏi của mình trong README và tự ghi `LLM_USAGE.md` |
| Slides | Cả hai, mỗi người làm phần câu hỏi của mình |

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

Bộ dữ liệu có nhiều notebook công khai trên Kaggle. Nhóm đã đọc code của sáu notebook dưới đây (tải về ngày 29/11/2026) và bài mẫu năm trước của môn học, cũng dùng bộ dữ liệu này. Nhóm không dùng lại code của các bài này.

| Bài | Nội dung chính |
|---|---|
| [Logistic Regression Classifier Tutorial](https://www.kaggle.com/code/prashant111/logistic-regression-classifier-tutorial) (prashant111) | Dự đoán `RainTomorrow` bằng Logistic Regression; chia train/test ngẫu nhiên 80/20, điền trung vị và giá trị phổ biến nhất lấy từ tập train; báo accuracy và ROC-AUC |
| [Rain Prediction: ANN](https://www.kaggle.com/code/karnikakapoor/rain-prediction-ann) (karnikakapoor) | Dự đoán `RainTomorrow` bằng mạng nơ-ron; điền giá trị thiếu trên toàn bộ dữ liệu rồi mới chia train/test ngẫu nhiên |
| [Rain Prediction Models for Australia](https://www.kaggle.com/code/abdoomoh/rain-prediction-models-for-australia) (abdoomoh) | So sánh Logistic Regression, Decision Tree, Random Forest, Naive Bayes cho `RainTomorrow`; bỏ các cột thiếu nhiều, cân bằng lớp bằng SMOTE, chia ngẫu nhiên |
| [Simple binary classifiers to predict RainTomorrow](https://www.kaggle.com/code/dinushawiki/simple-binary-classifiers-to-predict-raintomorrow) (dinushawiki) | Logistic Regression, Random Forest, LightGBM và mạng nơ-ron trong `Pipeline` có `SimpleImputer`; chia ngẫu nhiên; báo ROC-AUC |
| [EDA- Australia-weather](https://www.kaggle.com/code/mahdavi1202/eda-australia-weather) (mahdavi1202) | Chỉ khám phá dữ liệu: thêm cột năm, tháng, mùa, kiểm tra dòng trùng và dữ liệu thiếu, vẽ biểu đồ một biến và nhiều biến |
| [Weather Forecasting](https://www.kaggle.com/code/alcheng10/weather-forecasting) (alcheng10) | Dự báo nhiệt độ cao nhất ở Brisbane cho 2 năm tới bằng Prophet, dùng thêm dữ liệu BoM tải riêng |


**Câu hỏi của nhóm khác các bài trên ở đâu:**

- Các notebook Kaggle ở trên, trừ bài khám phá và bài dùng Prophet, đều dự đoán `RainTomorrow`, chia train/test ngẫu nhiên và chủ yếu báo accuracy. Hai câu ML của nhóm không dự đoán `RainTomorrow`. Q3 dự đoán sương giá đêm nay và chia theo thời gian (train từ 2008 đến 2014, test từ 2015 đến 2017). Q4 ước lượng lượng bốc hơi cho các trạm không có chậu đo và chia theo trạm. Cả hai điền giá trị thiếu trong `Pipeline` chỉ học từ tập train, và dùng metric hợp với bài toán: PR-AUC cho lớp hiếm ở Q3, MAE cho bài hồi quy ở Q4.
- **Q2** (ngày thời tiết dễ cháy, so ven biển và nội địa ở cùng mức nóng), **Q3** và **Q4** không trùng với câu nào trong các bài trên. Q4 dùng chính cột `Evaporation` mà các bài trên thường bỏ đi hoặc điền giá trị.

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
    - *Cách làm:* 8 cặp trạm có chuỗi `Evaporation` giống hệt nhau (ví dụ Perth và PerthAirport), gộp lại thành 4 nhóm gồm 10 trạm, nên phép chia giữ nguyên mỗi nhóm chuỗi ở một phía (`GroupShuffleSplit` theo nhóm chuỗi: 21 nhóm gồm 25 trạm để train, 6 nhóm gồm 8 trạm để test), cross-validation `GroupKFold` theo nhóm chuỗi; ba baseline (trung bình chung, trung bình theo tháng, trung bình tháng của các trạm cùng bang); Ridge và HistGradientBoosting trong `Pipeline`; metric chính MAE (mm/ngày); phân tích lỗi trên cả 33 trạm qua dự đoán ngoài fold; permutation importance.
    - *Động lực:* nông dân và cơ quan thuỷ lợi dùng lượng bốc hơi để lập kế hoạch tưới và phân bổ nước; câu trả lời cho biết một "cảm biến ảo" từ các số đo sẵn có thay được chậu đo tới đâu, và ở loại trạm nào cần thận trọng.
    - Chi tiết: `03_ml_question_q4.ipynb`.

## Kết quả chính

1. **Áp suất tụt mạnh báo trước mưa ngày mai ở miền nam nhưng không ở miền bắc nhiệt đới (Q1). Đây là phát hiện bất ngờ nhất.** Gộp cả nước, hệ số tương quan giữa mức tụt áp suất và mưa ngày mai chỉ 0,041, tưởng như không liên quan. Khi so trong cùng trạm, cùng tháng, cùng `RainToday` và tách theo vùng mưa, ngày áp suất tụt mạnh ở vùng mưa mùa đông có mưa ngày mai 37,4%, so với 20,5% ở ngày khác (chênh 16,9 điểm phần trăm, khoảng tin cậy 95% từ 15,1 đến 18,7), và cả 23 trạm của vùng đều cùng chiều. Ở vùng mưa mùa hè thì không có dấu hiệu (chênh −1,6 điểm phần trăm, khoảng tin cậy từ −4,0 đến +0,5). Ở vùng mưa mùa đông, dấu hiệu mạnh nhất khi không khí buổi chiều đã ẩm.
2. **Ngày dễ cháy dồn vào khoảng từ tháng 10 đến tháng 3, và nội địa có nhiều hơn ven biển chủ yếu vì nóng hơn (Q2).** Ngày đạt cả ba ngưỡng có nhiều nhất vào tháng 1 (8,5% số ngày ở nội địa, 2,8% ở ven biển). Tỉ lệ cả năm ở nội địa gấp 3,87 lần ven biển, nhưng khi cho ven biển cùng phân bố nhiệt độ với nội địa thì chỉ còn gấp 1,21 lần: khoảng 86% khác biệt, tính trên thang logarit của tỉ số, là do nội địa có nhiều ngày từ 35 °C trở lên hơn. Ở cùng mức nóng, nội địa khô hơn (73% so với 41% số ngày từ 35 °C trở lên có độ ẩm buổi chiều ≤ 20%) chứ không gió hơn. Phần chênh còn lại nhạy với việc chọn trạm: lấy mẫu lại theo trạm thì khoảng tin cậy của con số 1,21 lần là từ 0,90 đến 1,75.
3. **Số đo lúc 3 giờ chiều dự đoán sương giá đêm nay tốt hơn rõ so với cách đoán đêm nay giống đêm qua (Q3).** Trên các mùa lạnh từ 2015 đến 2017, HistGradientBoosting đạt PR-AUC 0,71, so với 0,54 của cách đoán giống đêm qua và 0,22 của cách đoán ngẫu nhiên. Với cùng tỉ lệ cảnh báo đúng (khoảng 53%), mô hình báo trước được 80% số đêm sương giá thay vì 52%. Phần hơn chủ yếu ở những đêm sương giá đến sau một đêm không lạnh (48% số đêm sương giá), là những đêm cách đoán cũ bỏ lỡ hết. Thông tin quan trọng nhất là điểm sương lúc 3 giờ chiều, tính từ nhiệt độ và độ ẩm.
4. **Ước lượng được lượng bốc hơi cho các trạm không có chậu đo, nhưng đoán thấp ở vùng khô nóng (Q4).** Trên 8 trạm test (6 nhóm chuỗi bốc hơi) mà mô hình chưa từng thấy, HistGradientBoosting có sai số tuyệt đối trung bình 1,02 mm mỗi ngày, giảm khoảng 57% so với cách lấy trung bình tháng của các trạm train và 56% so với trung bình tháng của các trạm cùng bang; 60,4% số ngày sai không quá 1 mm. Ở 4 trạm khô nóng, được chấm ngoài fold, sai số gộp là 1,52 mm mỗi ngày và mô hình đoán thấp trung bình 0,72 mm, nên ước lượng cho các trạm như Uluru có thể thấp hơn thực tế. Mô hình dựa nhiều nhất vào độ khô của không khí buổi chiều hôm trước (VPD), nhiệt độ cao nhất hôm trước và mùa trong năm.
5. **Nhãn có sẵn của bộ dữ liệu có lỗi và dễ gây rò rỉ (notebook 01).** `RainTomorrow` chỉ là `RainToday` của dòng kế tiếp, và 135 nhãn bị lấy từ một ngày cách tới cả tháng, vì người tổng hợp dịch dòng qua ba tháng trống dữ liệu. `MaxTemp` kéo tới 9 giờ sáng hôm sau, còn `Evaporation` trên 30 mm là lượng cộng dồn nhiều ngày. Vì vậy nhóm lấy mọi giá trị của ngày khác bằng cách ghép theo ngày chứ không dịch dòng, và kiểm tra khoảng thời gian đo của từng cột trước khi dùng.

## Hạn chế

- **Dữ liệu:** chỉ khoảng 10 năm (từ 2007 đến 2017) ở 49 trạm phân bố không đều: cả 7 trạm của Tây Úc đều ở góc tây nam, Lãnh thổ Bắc Úc chỉ có 4 trạm. Nắng, bốc hơi và mây thiếu theo trạm và thiếu nhiều dần theo năm, nên các câu dùng những cột này chỉ đại diện cho các trạm có đo.
- **Mỗi ngày chỉ có hai lần đo,** lúc 9 giờ sáng và 3 giờ chiều. Q1 không thấy áp suất thay đổi thế nào trong các giờ còn lại, Q3 không thấy mây và gió sau 3 giờ chiều, còn Q2 phải ghép gió giật mạnh nhất trong ngày với độ ẩm lúc 3 giờ chiều dù hai thời điểm có thể khác nhau.
- **Hai câu phân tích chỉ cho quan hệ thống kê, không phải nhân quả.** Áp suất tụt là dấu hiệu của một hệ thống thời tiết đang tới chứ không gây ra mưa. Thời tiết dễ cháy cũng không có nghĩa là có cháy thật, vì dữ liệu không có thông tin về thảm thực vật hay nguồn lửa.
- **Nhiều lựa chọn do nhóm tự đặt:** ngưỡng 20% cho ngày áp suất tụt mạnh, ba ngưỡng của ngày dễ cháy, ngưỡng 2 °C cho sương giá, cách chia vùng theo mùa mưa và cách chia ven biển, nội địa theo khoảng cách 50 km. Các notebook đã kiểm tra lại kết luận khi đổi những lựa chọn này. Tuy vậy các nhóm trạm nhỏ chỉ có từ 10 đến 16 trạm nên khoảng tin cậy còn rộng, và các trạm gần nhau không phải các quan sát độc lập.
- **Hai câu ML:** tập test của Q3 chỉ gồm khoảng hai mùa đông rưỡi. Q4 không kiểm chứng trực tiếp được ở 16 trạm cần ước lượng, và tập test không có trạm khô nóng. Nhiệt độ được đo trong lều khí tượng và lượng bốc hơi đo bằng chậu chuẩn, đều khác điều kiện thật ngoài ruộng, nên áp dụng cho một nông trại cách xa trạm sẽ kém chính xác hơn.

## Hướng phát triển

- **Ghép thêm dữ liệu:**
    - toạ độ và độ cao của trạm, để chia vùng chi tiết hơn (Q1 cho thấy vùng mưa đều quanh năm gộp hai kiểu trạm: ven biển quanh Sydney và nội địa);
    - chỉ số El Niño (ENSO) và chỉ số dao động phương Nam (SOI) theo tháng, vì giai đoạn dữ liệu có cuối đợt hạn hán thiên niên kỷ và La Niña từ 2010 đến 2012;
    - số liệu của BoM sau năm 2017, để có thêm mùa cháy 2019 đến 2020 cho Q2 và thêm mùa đông cho tập test của Q3.
- **Q1:** xét chuỗi áp suất nhiều ngày (ví dụ áp suất giảm hai ngày liên tiếp) và xét cùng với hướng gió, vì ở vùng mưa mùa hè mưa có thể đến từ đối lưu chứ không đi theo front.
- **Q2:** ghép dữ liệu các vụ cháy thật và thảm thực vật để xem ngày dễ cháy có đi kèm cháy thật không, và tính chỉ số nguy cơ cháy FFDI đầy đủ thay cho bản đơn giản hoá.
- **Q3:** thêm dự báo mây và gió cho đêm nay từ mô hình thời tiết diện rộng để bắt các đêm mây tan sau front, và chọn ngưỡng cảnh báo theo chi phí thật của người trồng (chi phí chống sương giá so với thiệt hại khi bỏ sót).
- **Q4:** đưa trạm khô nóng vào tập test hoặc chia theo vùng khí hậu, và dùng bức xạ mặt trời đo từ vệ tinh thay cho số giờ nắng mà các trạm cần ước lượng không đo.

## Phản tư cá nhân

### Nguyễn Nhựt Thanh

Qua quá trình thực hiện đồ án trên bộ dữ liệu thời tiết Úc (`weatherAUS.csv`), bài học lớn nhất mà em rút ra là phần dễ sai nhất trong khoa học dữ liệu không nằm ở thuật toán hay mô hình, mà ở khâu hiểu đúng bản chất dữ liệu trước khi phân tích.

**Khi tiếp cận một bộ dữ liệu mới từ file thô ban đầu**, thay vì vội vẽ biểu đồ hay đưa ngay vào mô hình, việc đầu tiên em rút ra là phải kiểm chứng **ý nghĩa thực tế của từng cột và cấu trúc thời gian của bảng dữ liệu**, không suy đoán cảm tính theo tên cột. Chẳng hạn trong bộ dữ liệu này, nếu chỉ nhìn tên `MinTemp`, `MaxTemp` hay `RainTomorrow`, rất dễ mặc định các số liệu được ghi theo ngày lịch từ 0 giờ đến 24 giờ. Chỉ khi đối chiếu tài liệu của cơ quan khí tượng và viết phép kiểm chứng trên dữ liệu thật, em mới thấy các biến này đều tính theo mốc 9 giờ sáng: `RainTomorrow` thực chất bắt đầu từ 9 giờ sáng hôm nay (nên trùng vào thời điểm đo 3 giờ chiều cùng dòng), còn `MaxTemp` kéo dài tới tận 9 giờ sáng hôm sau (nên sẽ gây rò rỉ thông tin tương lai nếu giữ lại để dự đoán lúc 3 giờ chiều ở Q3). Bên cạnh đó, kiểm tra tính liên tục của chuỗi thời gian cũng cho thấy cả bộ dữ liệu bị khuyết hẳn ba tháng, làm 135 nhãn `RainTomorrow` gốc bị gán sai do người tổng hợp dịch dòng cơ học qua khoảng trống. Từ trải nghiệm này, với một tập dữ liệu mới, em hình thành thói quen luôn kiểm tra độ duy nhất và tính liên tục của khoá `(Location, Date)`, ưu tiên ghép dữ liệu theo ngày (`value_on_offset`) thay vì dịch dòng, và tìm hiểu nguyên nhân thiếu dữ liệu (thiếu theo trạm, ngừng đo theo thời gian hay trạng thái lặng gió) trước khi quyết định lọc hoặc điền khuyết.

**Trong khâu phân tích và mô hình hoá**, đồ án giúp em nhận ra hai sai lầm phổ biến:

- *Số liệu tổng hợp có thể che khuất hoàn toàn quy luật thật.* Ở Q1, nếu tính tương quan gộp trên cả nước giữa mức tụt áp suất trong ngày và mưa ngày mai, hệ số chỉ đạt 0,041 — rất dễ khiến người đọc tưởng hai biến không liên quan. Tuy nhiên, khi kiểm soát các yếu tố gây nhiễu (trạm, tháng, tình trạng mưa hôm nay) và tách theo chế độ mùa mưa, dấu hiệu hiện ra rõ rệt ở vùng mưa mùa đông (+16,9 điểm phần trăm) nhưng gần như bằng không ở vùng mưa mùa hè (−1,6 điểm phần trăm). Hai xu hướng khác biệt đã bù trừ nhau trong con số chung, cho thấy mọi kết luận trên dữ liệu gộp đều cần được kiểm tra lại theo từng phân nhóm.
- *Metric và baseline phải gắn với phân bố lớp và bài toán thực tế.* Ở bài toán dự đoán sương giá (Q3), lớp mục tiêu chỉ chiếm 23,8% số đêm nên accuracy rất dễ gây ngộ nhận: trên tập test, Logistic Regression có accuracy cao hơn HistGradientBoosting (0,812 so với 0,802) dù kém hơn về chất lượng cảnh báo. Việc chọn PR-AUC cùng ngưỡng quyết định tối ưu trên tập train (không chạm vào tập test), đồng thời đặt baseline là kinh nghiệm thực tế "đoán đêm nay giống đêm qua" (PR-AUC 0,54 so với 0,71 của mô hình), giúp đánh giá đúng giá trị tăng thêm mà mô hình mang lại thay vì chỉ vượt qua một mô hình đoán ngẫu nhiên.

**Về quy trình làm việc nhóm với Git và tính tái lập**, từ những xung đột thực tế khi gộp nhánh (đặc biệt là lỗi hỏng cấu trúc JSON của file `.ipynb` khi hai người cùng sửa chung một notebook), nhóm rút kinh nghiệm tách mỗi câu hỏi thành một notebook độc lập và đưa các hàm làm sạch, ghép ngày dùng chung vào `src/`. Việc làm việc trên nhánh riêng, mở Pull Request rà soát chéo và luôn chạy *Restart Kernel and Run All Cells* trước khi commit giúp kết quả của cả hai thành viên luôn khớp và tái lập được từ đầu đến cuối.

**Về cách sử dụng công cụ LLM**, em dùng Claude Code như một công cụ hỗ trợ kỹ thuật để phác thảo code xử lý, dựng khung biểu đồ và rà soát cấu trúc, câu chữ theo yêu cầu của đề. Sau khi có phần mã phác thảo, em luôn tự review các lỗi chính hiện có (như lỗi dịch dòng qua tháng trống, rò rỉ dữ liệu từ khung giờ đo hay lỗi gãy cấu trúc khi gộp nhánh), đánh giá lại xem biểu đồ đã thể hiện đúng quy luật và dễ đọc hay chưa, rồi tự chạy lại toàn bộ notebook và tự viết phần nhận xét, chốt chính kiến của bản thân dựa trên số liệu quan sát được.

### Nguyễn Ngọc Bình

Qua quá trình làm câu Q2 và Q4 trên bộ dữ liệu `weatherAUS.csv`, bài học lớn nhất của em là trước khi tin vào bất kỳ con số kết quả nào, mình phải hiểu rõ dữ liệu được đo ra sao và cách chia tập kiểm tra có bị lộ thông tin hay không.

**Khi mới bắt tay vào làm dữ liệu**, cái khó đầu tiên của em là chưa hiểu đúng khung giờ đo 9 giờ sáng hôm trước đến 9 giờ sáng hôm sau của bộ dữ liệu. Ban đầu nhìn vào một dòng, em cứ tưởng các cột đều đo trong cùng một ngày từ sáng tới tối. Tới khi làm Q4 mới biết lượng bốc hơi `Evaporation` ghi ở ngày hôm nay thực chất tính từ 9 giờ sáng hôm qua tới 9 giờ sáng hôm nay. Còn những ngày có giá trị lớn bất thường hoặc nằm ngay sau ngày bị bỏ trống lại là lượng nước cộng dồn nhiều ngày. Lúc đầu em tự viết hàm ghép dữ liệu ngày hôm trước (`add_previous_day`), sau đó bỏ để chuyển sang dùng chung hàm `value_on_offset` cho đồng bộ với cả nhóm. Ở Q2 cũng có một lỗi rất dễ mắc khi đếm chuỗi ngày khô liên tiếp (`DryStreak`): nếu lọc bỏ những ngày thiếu số đo trước rồi mới đếm thì hai ngày ở hai đầu khoảng trống sẽ bị tính nhầm thành liền nhau. Vì vậy, em phải chèn đủ các ngày lịch còn thiếu trước rồi mới đếm và lọc dữ liệu. Ngoài ra, lúc tự tra vị trí để lập bảng trạm (`src/stations.py`) và kiểm tra dữ liệu thiếu, em nhận ra nhiều trạm không bị thiếu ngẫu nhiên — chẳng hạn `Newcastle` và `Albany` không có dữ liệu gió giật trong cả giai đoạn, hay `Katherine` thiếu hơn một nửa số ngày đo độ ẩm chiều nên khi bỏ trạm này thì tỉ lệ ngày nắng nóng của vùng nội địa cũng giảm theo.

**Trong lúc phân tích và chạy mô hình**, có hai bài học khiến em nhớ nhất:

- *Không vội tin vào một con số so sánh chung.* Ở Q2, thoạt nhìn tỉ lệ ngày dễ cháy ở nội địa cao gần gấp 4 lần ven biển. Nhưng khi đặt hai vùng ở cùng mức nhiệt độ để so sánh thì khoảng cách thu hẹp lại rất nhiều (khoảng 86% khác biệt biến mất). Nghĩa là nội địa có nhiều ngày dễ cháy hơn chủ yếu vì trời nóng xảy ra thường xuyên hơn, còn khi đã nóng ngang nhau thì nội địa chỉ khô hơn chứ không có gió mạnh hơn. Thậm chí khi bỏ thử ba trạm sa mạc ở vùng trung tâm hoặc thử chọn lại nhóm trạm để kiểm tra, phần chênh lệch nhỏ còn lại cũng không còn chắc chắn. Nhờ vậy em tập được thói quen thử nhiều ngưỡng và nhiều cách chọn trạm trước khi kết luận, và luôn chỉ mô tả đúng điều dữ liệu cho thấy chứ không tự suy đoán nguyên nhân.
- *Phát hiện và sửa lỗi rò rỉ dữ liệu ở Q4.* Ban đầu em chia tập huấn luyện và tập kiểm tra theo tên trạm (`Location`), thấy sai số chạy ra khá đẹp. Nhưng khi kiểm tra chéo từng cặp trạm theo ngày, em mới phát hiện có 8 cặp trạm (như `Perth` và `PerthAirport`) có số liệu `Evaporation` giống hệt nhau dù nhiệt độ vẫn khác. Điều đó có nghĩa là vô tình để cùng một đáp án nằm ở cả hai phía huấn luyện và kiểm tra, làm điểm đánh giá tốt giả tạo. Em xử lý bằng cách gom các trạm dùng chung chuỗi số đo lại thành từng nhóm, rồi chia tập huấn luyện, kiểm tra và kiểm chứng chéo theo từng nhóm để không bị trùng nhau. Bên cạnh đó, vì tập kiểm tra không có trạm sa mạc nào, em kiểm tra thêm sai số khi mô hình phải đoán cho từng trạm khô nóng bị ẩn đi (như `Woomera`) để biết mô hình thường đoán thấp hơn thực tế khi trời quá nóng và khô.

**Về làm việc nhóm trên Git và chạy lại kết quả**, lúc đầu làm chung với Thanh cũng gặp nhiều vướng mắc: hai người sửa cùng lúc dễ đụng code và làm hỏng định dạng file notebook (`.ipynb`), thêm nữa trước đó em tự viết bước xử lý riêng nên số dòng dữ liệu lọc ra có lúc bị lệch với phần làm sạch chung. Sau đó nhóm thống nhất mỗi người làm một nhánh riêng (`binh/q2-q4`), tách mỗi câu hỏi thành một notebook riêng và đưa toàn bộ phần làm sạch, ghép ngày dùng chung vào thư mục `src/`. Nhờ cài xong môi trường conda `australia-weather` trong WSL và luôn chọn *Restart Kernel and Run All Cells* từ đầu, kết quả của cả hai mới khớp nhau hoàn toàn.

**Về cách sử dụng công cụ LLM**, em kết hợp Claude Code và Codex như đã ghi trong `LLM_USAGE.md`. Claude Code giúp em cài môi trường trên WSL, thử nhanh hướng đặt câu hỏi, viết thêm các bảng kiểm tra, biểu đồ và chừa sẵn các dòng `Kết luận` trống để em tự điền; còn Codex giúp rà lỗi ở bước lọc dữ liệu, chuẩn hoá nhiệt độ ở Q2 và hỗ trợ viết code kiểm tra các cặp trạm trùng chuỗi bốc hơi ở Q4. Với mọi kết quả công cụ tạo ra, em đều chạy lại notebook từ đầu để tự kiểm tra: chỗ nào ra con số lạ (như một chỉ số phần trăm lại vượt quá 100%) thì xem lại công thức cho hiểu nguyên nhân, chỗ nào nhận xét nhắc tới số liệu nhưng chưa có ô code tính trực tiếp (như ở `Katherine`) thì bỏ bớt, rồi tự viết phần kết luận dựa trên đúng bảng số liệu mình quan sát được.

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
