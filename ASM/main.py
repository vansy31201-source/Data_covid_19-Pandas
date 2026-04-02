import pandas as pd
from pathlib import Path

def read_csv_df(file_path: str, sep=',', date_cols: list[str] = ['ObservationDate', 'Last Update']) -> pd.DataFrame:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy file: {path}")
    
    return pd.read_csv(path, sep=sep, parse_dates=date_cols)

def phan_loai(ca_nhiem):
    if ca_nhiem < 10000:
        return "Thấp"
    elif ca_nhiem < 100000:
        return "Trung bình"
    elif ca_nhiem < 1000000:
        return "Cao"
    else:
        return "Nguy hiểm"
