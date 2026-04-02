# LOAD FILE:
## CSV:
```python
pd.read_csv(
    "data.csv",
    sep=",",           # dấu phân cách
    header=0,          # dòng tiêu đề
    names=["A","B"],   # đặt tên cột
    index_col=0,       # cột làm index
    usecols=["A","B"], # chỉ đọc cột cần thiết
    dtype={"A": int},
    parse_dates=["date"],
    encoding="utf-8",
    na_values=["NA","?"],
    thousands=",",
    decimal=".",
    skiprows=1,
    nrows=1000
)
```
- CSV lớn:
```python
for chunk in pd.read_csv("big.csv", chunksize=10000):
    process(chunk)
```

- Chỉ đọc những cột cần thiết
```python
pd.read_csv("data.csv", usecols=["A","B"])
```

## EXCEL:
```python
pd.read_excel("file.xlsx")
```

- Tùy chọn phổ biến
```python
pd.read_excel(
    "file.xlsx",
    sheet_name="Sheet1",
    usecols="A:C",
    skiprows=2,
    dtype={"A": str}
)
```
- Đọc nhiều Sheet
```python
pd.read_excel("file.xlsx", sheet_name=None)
```

## JSON
```python
pd.read_json("data.json")
```

- JSON line
```python
pd.read_json("data.json", lines=True)
```

- Từ API
```pythong
pd.read_json("https://api.example.com/data")
```

## XML
```python
pd.read_xml("data.xml")
```

## HTML
```python
tables = pd.read_html("https://example.com")
df = tables[0]
```

## HDF5
```python
pd.read_hdf("data.h5", key="df")
```

## DATABASE
```python
import sqlite3
conn = sqlite3.connect("db.sqlite")
pd.read_sql("SELECT * FROM table", conn)
```

--------------------
TRONG ĐỀ ÔN TẬP
- Sử dụng câu truy vấn này để xem tên cột có trong file db
```python
con = sqlite3.connect("DAT205_Ontap_LuongThuong.db")
tables = pd.read_sql("""
            SELECT name 
            FROM sqlite_master 
            WHERE type='table'
""", con)

print(tables)

df = pd.read_sql("SELECT * FROM LuongThuong", con)
df
```
## Đọc file theo kiểu Chunk
```python
# Cú pháp chuẩn
pd.read_csv("file.csv", chunksize=10000)

# Ví dụ cơ bản
for chunk in pd.read_csv("employees.csv", chunksize=1000):
    print(chunk.shape)

# Kiểm tra dữ liệu trả về
chunks = pd.read_csv("employees.csv", chunksize=1000)
type(chunks)
```
### Xữ lý dữ liệu theo Chunk
```python
# Tổng lương toàn bộ file lớn
total_salary = 0

for chunk in pd.read_csv("employees.csv", chunksize=10000):
    total_salary += chunk["Salary"].sum()

print(total_salary)

# Lọc dữ liệu lớn
result = []

for chunk in pd.read_csv("employees.csv", chunksize=10000):
    filtered = chunk[chunk["Salary"] > 5000]
    result.append(filtered)

df_result = pd.concat(result, ignore_index=True)

# Groupby theo Chunk
from collections import defaultdict

salary_by_dept = defaultdict(float)

for chunk in pd.read_csv("employees.csv", chunksize=10000):
    grouped = chunk.groupby("Department")["Salary"].sum()
    for dept, value in grouped.items():
        salary_by_dept[dept] += value
```
# Lưu file
## CSV
```python
# lưu file cơ bản
df.to_csv("data.csv", index=False)
# Lưu file chi tiết
df.to_csv(
    "data.csv",
    sep=",",
    encoding="utf-8",
    index=False,
    na_rep="NA",
    float_format="%.2f",
    columns=["ID", "Salary"]
)
```
## EXCEL
```python
df.to_excel("data.xlsx", index=False)
# Lưu nhiều sheet
with pd.ExcelWriter("report.xlsx") as writer:
    df1.to_excel(writer, sheet_name="Employee", index=False)
    df2.to_excel(writer, sheet_name="Salary", index=False)
```
## JSON
```python
df.to_json("data.json")
```
## HTML
```python
df.to_json("data.json")
```
## XML
```python
df.to_html("table.html")
```
## HDF5
```python
df.to_hdf("data.h5", key="df", mode="w")
```
## DATABASES
```python
import sqlite3

con = sqlite3.connect("database.db")

df.to_sql(
    "table_name",
    con,
    index=False,
    if_exists="replace"
)
```
## Lưu dữ liệu theo kiểu Chunk
```python
for i, chunk in enumerate(pd.read_csv("employees.csv", chunksize=10000)):
    chunk.to_csv("output.csv", mode="a", index=False, header=(i == 0))
```
![alt text](image-3.png)