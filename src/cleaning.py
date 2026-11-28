"""Bước làm sạch dùng chung cho mọi câu hỏi.

Cài đặt đúng "Kế hoạch tiền xử lý" ở mục 2.7 của notebook 01: chỉ gồm những sửa
chữa không phụ thuộc vào dữ liệu khác, và không điền giá trị thiếu (mỗi câu hỏi
tự quyết định cách xử lý thiếu cho các cột nó dùng).
"""
from pathlib import Path

import numpy as np
import pandas as pd


def load_raw(data_raw: Path) -> pd.DataFrame:
    """Đọc file CSV gốc, không chỉnh sửa gì."""
    return pd.read_csv(Path(data_raw) / "weatherAUS.csv")


def value_on_offset(df: pd.DataFrame, col: str, days: int) -> pd.Series:
    """Giá trị của `col` tại cùng địa điểm, ở ngày `Date + days`.

    Ghép theo ngày chứ không dịch dòng, nên khi ngày đó không có trong dữ liệu
    (ví dụ rơi vào một tháng trống) thì kết quả là NaN thay vì lấy nhầm dòng
    kế tiếp (lỗi ở mục 2.6.4 của notebook 01). Cần (Location, Date) không trùng.
    """
    other = df[["Location", "Date", col]].copy()
    other["Date"] = other["Date"] - pd.Timedelta(days=days)
    merged = df[["Location", "Date"]].merge(other, on=["Location", "Date"], how="left")
    assert len(merged) == len(df), "Có khoá (Location, Date) bị trùng"
    return pd.Series(merged[col].to_numpy(), index=df.index, name=f"{col}_{days:+d}d")


def clean_weather(df_raw: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Áp dụng các bước 1–6 của kế hoạch tiền xử lý, in số dòng / số ô thay đổi."""
    df = df_raw.copy()

    def log(msg):
        if verbose:
            print(msg)

    log(f"Ban đầu                                   : {len(df):,} dòng")

    # 1. Kiểu dữ liệu: Date -> datetime64; Yes/No -> 1/0, giữ NaN
    df["Date"] = pd.to_datetime(df["Date"], format="%Y-%m-%d")
    for col in ["RainToday", "RainTomorrow"]:
        df[col] = df[col].map({"No": 0, "Yes": 1})
    assert not df.duplicated(subset=["Location", "Date"]).any()

    # 6. (làm trước bước 2 để giữ nguyên "dòng kế tiếp" như lúc nhãn được tạo)
    # RainTomorrow -> NaN khi không có đúng ngày t+1 của cùng địa điểm
    df = df.sort_values(["Location", "Date"]).reset_index(drop=True)
    next_date = df.groupby("Location")["Date"].shift(-1)
    not_next_day = (next_date - df["Date"]).dt.days != 1
    n_label = (not_next_day & df["RainTomorrow"].notna()).sum()
    df.loc[not_next_day, "RainTomorrow"] = np.nan
    log(f"Bước 6 – RainTomorrow không có đúng ngày t+1: {n_label:,} nhãn đặt về NaN")

    # 2. Bỏ dòng không có giá trị đo nào
    measure_cols = df.columns.drop(["Date", "Location"])
    empty = df[measure_cols].isna().all(axis=1)
    df = df.loc[~empty].reset_index(drop=True)
    log(f"Bước 2 – bỏ {empty.sum():,} dòng rỗng               : còn {len(df):,} dòng")

    # 3. Lượng mây 9 okta = "bầu trời bị che khuất", không phải lượng mây
    n_cloud9 = 0
    for col in ["Cloud9am", "Cloud3pm"]:
        is9 = df[col] == 9
        n_cloud9 += is9.sum()
        df.loc[is9, col] = np.nan
    log(f"Bước 3 – mây 9 okta -> NaN                 : {n_cloud9} ô")

    # 4. Hướng gió thiếu vì lặng gió -> nhãn riêng "Calm"
    n_calm = 0
    for dir_col, speed_col in [("WindDir9am", "WindSpeed9am"), ("WindDir3pm", "WindSpeed3pm")]:
        calm = df[dir_col].isna() & (df[speed_col] == 0)
        n_calm += calm.sum()
        df.loc[calm, dir_col] = "Calm"
    log(f"Bước 4 – hướng gió thiếu khi lặng gió -> Calm: {n_calm:,} ô")

    # 5. WindSpeed9am = 130 km/h: lỗi ghi số (mục 2.3.4 của notebook 01)
    bad_wind = df["WindSpeed9am"] == 130
    df.loc[bad_wind, "WindSpeed9am"] = np.nan
    log(f"Bước 5 – WindSpeed9am = 130 km/h -> NaN     : {bad_wind.sum()} ô")

    return df
