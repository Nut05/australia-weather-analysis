"""Thông tin các trạm đo trong weatherAUS.csv: bang / vùng lãnh thổ của từng trạm.

Bộ dữ liệu gốc không có cột bang hay toạ độ, nên bảng này được lập tay theo vị trí
địa lý của 49 địa điểm (có thể đối chiếu danh sách trạm của BoM:
http://www.bom.gov.au/climate/data/stations/). Dùng cho Q2 (bang, vùng ven biển / nội địa)
và Q4 (phân tích lỗi theo bang).
"""

import pandas as pd

STATION_STATE = {
    # New South Wales
    "Albury": "NSW", "BadgerysCreek": "NSW", "Cobar": "NSW", "CoffsHarbour": "NSW",
    "Moree": "NSW", "Newcastle": "NSW", "NorahHead": "NSW", "Penrith": "NSW",
    "Richmond": "NSW", "Sydney": "NSW", "SydneyAirport": "NSW", "WaggaWagga": "NSW",
    "Williamtown": "NSW", "Wollongong": "NSW",
    # Australian Capital Territory
    "Canberra": "ACT", "Tuggeranong": "ACT", "MountGinini": "ACT",
    # Victoria
    "Ballarat": "VIC", "Bendigo": "VIC", "Dartmoor": "VIC", "Melbourne": "VIC",
    "MelbourneAirport": "VIC", "Mildura": "VIC", "Nhil": "VIC", "Portland": "VIC",
    "Sale": "VIC", "Watsonia": "VIC",
    # Queensland
    "Brisbane": "QLD", "Cairns": "QLD", "GoldCoast": "QLD", "Townsville": "QLD",
    # South Australia
    "Adelaide": "SA", "MountGambier": "SA", "Nuriootpa": "SA", "Woomera": "SA",
    # Western Australia (cả 7 trạm đều ở góc Tây Nam bang WA)
    "Albany": "WA", "PearceRAAF": "WA", "Perth": "WA", "PerthAirport": "WA",
    "SalmonGums": "WA", "Walpole": "WA", "Witchcliffe": "WA",
    # Tasmania
    "Hobart": "TAS", "Launceston": "TAS",
    # Northern Territory
    "AliceSprings": "NT", "Darwin": "NT", "Katherine": "NT", "Uluru": "NT",
    # Lãnh thổ hải ngoại trên Thái Bình Dương, cách đất liền ~1.400 km
    "NorfolkIsland": "Norfolk",
}


# Vùng ven biển / nội địa (dùng cho Q2). Quy ước: trạm cách bờ biển hơn ~50 km là nội địa.
# Khoảng cách lấy xấp xỉ theo bản đồ, nên có 4 trạm "ranh giới" (30–60 km) được tách riêng
# để kiểm tra độ vững: bản chính xếp chúng vào ven biển.
INLAND = {
    "Albury", "Cobar", "Moree", "WaggaWagga",              # NSW
    "Canberra", "Tuggeranong", "MountGinini",              # ACT
    "Ballarat", "Bendigo", "Mildura", "Nhil",              # VIC
    "Nuriootpa", "Woomera",                                # SA
    "AliceSprings", "Uluru", "Katherine",                  # NT
    "SalmonGums",                                          # WA
}
BORDERLINE = {"BadgerysCreek", "Penrith", "Richmond", "PearceRAAF"}


def station_table():
    """Trả về DataFrame 49 dòng: Location, State, Zone ("Nội địa" / "Ven biển"), Borderline."""
    df = pd.DataFrame(list(STATION_STATE.items()), columns=["Location", "State"])
    df["Zone"] = df["Location"].map(lambda x: "Nội địa" if x in INLAND else "Ven biển")
    df["Borderline"] = df["Location"].isin(BORDERLINE)
    return df
