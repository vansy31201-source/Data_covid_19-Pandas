# Trùng lập

## Kiểm tra trùng lập
- TÌm dòng trùng nhau
```python
df[df.duplicate()]
```

- Hiển thị bảng gốc và bảng trùng
```python
df[df.duplicate(keep=False)]
```

- Kiểm tra số lượng trùng
```python
df.duplicate().sum()
```

- Tìm theo cột cụ thể
```python
# 1 cột
df[df.duplicate(subset="employee_id")]
# Nhiều cột
df[df.duplicate(subset=["employee_id", "Salary"])]
```

## Xóa dòng trùng
- Xóa toàn bộ
```python
df = df.drop_duplicate()
```

- Xóa theo cột
```python
df = df.drop_duplicate(subset="emloyee_id")
```

- Reset index sau khi xóa
```python
df = df.drop_duplicates().reset_index(drop=True)
```

## Tìm nhóm dữ liệu bị trùng
```python
df.groupby(
    df.columns.tolist())
    .size().reset_index(name="count")
# Các dòng có count > 1 là trùng.
```

## Tìm dòng trùng trong 1 cột
```python
df["employees_id"].duplicate().sum()
```

## Xem rõ các dòng trùng
```python
dup_df = df[df.duplicated(
    subset=["ID", "Salary", "Hệ số"],
    keep=False
)]

dup_df.sort_values(["ID", "Salary", "Hệ số"])
```
# Lọc dữ liệu
## Lọc cơ bản
```python
df[df["Salary"] > 5000]
```

## Toán tử so sánh
- "==" : bằng nhau
- "<" : Nhỏ hơn
- ">" : Lớn hơn
- "!=" : khác
- "&" : AND
- "|" : OR
- "~" : NOT

## Lọc theo danh sách giá trị
```python
df[df["ID"].isin(["PK0140", "PK0469"])]
```
## Lọc không thuộc danh sách
```python
df[~df["ID"].isin(["PK0140", "PK0469"])]
```
## Lọc theo chuỗi
```python
# Chứa chuỗi
df[df["ID"].str.contains("PK")]

# Chuỗi bắt đầu bằng 
df[df["ID"].str.startswith("DN")]

# Kết thức bằng 
df[df["ID"].str.endswith("40")]

# Không phân biệt chữ hoa chữ thường
df[df["ID"].str.contains("pk", case=False)]
```
## Lọc khoảng giữa giá trị
```python
df[df["Salary"].between(5000, 8000)]

# Giống như
(df["Salary"] >= 5000) & (df["Salary"] <= 8000)
```
## Lọc giá trị thiếu
```python
# Giá trị Null
df[df["Salary"].isna()]

# Giá trị không Null
df[df["Salary"].notna()]
```
## Lọc theo index
```python
df.loc[10:20]

# Lọc theo vị trí
df.iloc[0:5]

# Lọc theo điều kiện index
df[df.index > 100]
```

## Lọc cột thay vì dòng
```python
# Chọn cột cụ thể
df[["ID", "Salary"]]
```
## Lọc theo nhóm
```python
# Lọc để tìm duplicate
df.groupby("ID").filter(lambda x: len(x) > 1)
# Lọc theo nhóm thống kê
df.groupby("ID").filter(lambda x: x["Salary"].mean() > 6000)
```

## Sử dụng hàm để lọc
```python
def high_salary(row):
    return row["Salary"] > 5000 and row["Hệ số"] > 1

df[df.apply(high_salary, axis=1)]
```
## Lọc theo giá trị lớn nhất/nhỏ nhất
```python
# lớn nhất Top N
df.nlargest(5, "Salary")
# Nhỏ nhất Top N
df.nsmallest(5, "Salary")
```
## Lọc điều kiện thời gian
```python
# Lọc theo ngày cụ thể
df[df["date"] >= "2024-01-01"]
# Lọc theo năm
df[df["date"].dt.year == 2024]
```

## Lọc kết hợp nhiều bước
```python
filtered = (
    df[df["Salary"] > 5000]
    .query("`Hệ số` >= 1")
    .drop_duplicates()
)
```

## Cách lọc theo điều kiện
```python
# Dấu ngã lấy những cái không phải là Null và 0
df = df[~(df["Bonus"].isna() | (df["Bonus"] == 0))]
```
# Merge
## Inner, Right, left, outer Join
```python
pd.merge(
    left = df1
    , right = df2
    , on="ID"
    , how="inner" # Đổi thành Right, left, outer
)
```
- Merge nhiều cột
```python
pd.merge(
    df1,
    df2,
    on=["ID", "Department"],
    how="inner"
)
# Merge theo tên cột tùy ý
pd.merge(
    df1,
    df2,
    left_on="employee_id",
    right_on="ID"
)
```
- Merge theo index
```python
pd.merge(
    df1
    , df2
    , left_index=True
    , right_index=True)

# Cột với index
pd.merge(
    df1
    , df2
    , left_index=True
    , right_index=True)
```
## Xử lý cột trùng tên sau merge
```python
# Đặt tên cho dữ liệu ở bảng nào
pd.merge(
    df1
    , df2
    , on="ID"
    , suffixes=("_left", "_right"))
# Xem nguồn dòng sau khi merge
pd.merge(
    df1
    , df2
    , on="ID"
    , how="outer"
    , indicator=True)
```
# Chuỗi ký tự
## Loại bỏ khoảng trắng, viết hoa, viết thường
```python
# Loại bỏ khoảng trắng
df["col"] = df["col"].str.strip()
# Viết hoa
df["Tên cột"] = df["Tên cột"].str.upper()
# Viết thường
df["Tên cột"] = df["Tên cột"].str.lower()
```
## Lấy chuỗi theo vị trí
```python
df["col"].str[index]
df["col"].str[start:end]
```
## Lấy theo dấu phân cách
```python
df["col"].str.split(",").str[1]
```
## Lấy phần giữa 2 ký tự (regex)
```python
df["col"].str.extract(r"A(.*?)B")
```
## Lấy phần sau dấu và trước dấu
```python
# Sau dấu
df["col"].str.split(",").str[1]
# Trước dấu
df["col"].str.split(".").str[0]
```
## Tách thành nhiều cột
```python
df[["A", "B"]] = df["col"].str.split(",", expand=True)
```
## Kiểm tra chứa chuỗi
```python
df[df["col"].str.contains("abc", na=False)]
```
## Thay thế ký tự
```python
df["col"].str.replace(" ", "_")
```
## Một số Regex cơ bản
![alt text](image.png)
## Template dùng .str trong bài ôn
```python
df["new"] = (
    df["col"]
    .astype(str)
    .str.strip()
    .str.split(",").str[1]
    .str.split(".").str[0]
)
```
## Template dùng regex
```python
df["new"] = (
    df["col"]
    .str.extract(r",\s*([^\.]+)\.")
    .str.strip()
)
```
## Template dùng apply
```python
def extract(text):
    try:
        return text.split(",")[1].split(".")[0].strip()
    except:
        return None

df["new"] = df["col"].apply(extract)
```
# Fill dữ liệu
## .loc
```python
# Cú pháp
df.loc[điều_kiện, "cột_mới"] = df["cột_nguồn"]
# Fill khi bonus bị thiếu hoặc bằng 0
df.loc[df["Bonus"].isna(), "Bonus_new"] = df["Salary"] # Sửa isna() thành == 0
# Fill nhiều điều kiện
df.loc[
    (df["Bonus"].isna()) | (df["Bonus"] == 0),
    "Bonus_new"
] = df["Salary"]
```
## Fill điều kiện theo nhóm
```python
df["Salary_filled"] = df["Salary"].fillna(
    df.groupby("Department")["Salary"].transform("mean")
)
```
## Fill trong bài ôn tập
```python
df.loc[df["Title"].isin(["Miss", "Mrs"]), "Gender"] = "Female"

# Tạo cột mới hoàn chỉnh xóa dữ liệu cột cũ
df["Gender"] = None
df.loc[df["Title"].isin(["Miss", "Mrs"]), "Gender"] = "Female"
df.loc[df["Title"].isin(["Mr"]), "Gender"] = "Male"
```

## Cách dùng Mapping
```python
gender_map = {
    "Miss": "Female",
    "Mrs": "Female",
    "Mr": "Male"
}

df["Gender"] = df["Title"].map(gender_map)
```
## Cách dùng hàm và aplly
```python
def get_gender(title):
    if title in ["Miss", "Mrs"]:
        return "Female"
    if title == "Mr":
        return "Male"
    return None

df["Gender"] = df["Title"].apply(get_gender)
```
## Fill dữ liệu Nan
```python
df.loc[df["Gender"] == "Female", "Department"] = (
    df.loc[df["Gender"] == "Female", "Department"].fillna("HR")
)

df.loc[df["Gender"] != "Female", "Department"] = (
    df.loc[df["Gender"] != "Female", "Department"].fillna("Sales")
)
# Cách ngắn hơn
df.loc[(df["Gender"] == "Female") & (df["Department"].isna()),"Department"] = "HR"

df.loc[(df["Gender"] != "Female") & (df["Department"].isna()),"Department"] = "Sales"

# Tóm tắt tư duy
df.loc[điều_kiện & giá_trị_nan, "cột"] = giá_trị_fill
```
# Xử lý cột ngày tháng
## Chuyển đổi sang ngày tháng
```python
# Chuyển từ string sang datetime
df["Date"] = pd.to_datetime(df["Date"])

# Fomat cụ thể 
df["Date"] = pd.to_datetime(df["Date"], format="%Y-%m-%d")

# Xử lý parse
df["Date"] = pd.to_datetime(df["Date"], format="%Y-%m-%d")
```
## Tạo cột thời gian từ nhiều cột
```python
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
```
## Trích xuất thành phần thời gian
```python
df["year"] = df["Date"].dt.year
df["month"] = df["Date"].dt.month
df["day"] = df["Date"].dt.day
df["hour"] = df["Date"].dt.hour
df["minute"] = df["Date"].dt.minute
df["second"] = df["Date"].dt.second

# Thành phần nâng cao
df["weekday"] = df["Date"].dt.weekday      # 0=Mon
df["day_name"] = df["Date"].dt.day_name()
df["quarter"] = df["Date"].dt.quarter
df["week"] = df["Date"].dt.isocalendar().week
```
## Lọc dữ liệu theo thời gian
```python
# Lọc theo khoảng
df[(df["Date"] >= "2024-01-01") & (df["Date"] < "2025-01-01")]

# Lọc theo năm/ tháng
df[df["Date"].dt.year == 2024]
df[df["Date"].dt.month == 6]

# Lọc theo ngày trong tuần
df[df["Date"].dt.weekday < 5]   # ngày làm việc
```
## Định dạng hiển thị thời gian
```python
df["Date_str"] = df["Date"].dt.strftime("%d-%m-%Y")
```
![alt text](image-1.png)

## Công trừ thời gian
```python
df["Duration"] = df["End"] - df["Start"]

df["Next_week"] = df["Date"] + pd.Timedelta(days=7)
df["Minus_3h"] = df["Date"] - pd.Timedelta(hours=3)
```

## Resample (Tổng hợp theo mốc thời gian)
```python
# Bắt buột phải set index cột date
df = df.set_index("Date")

# Tổng hợp theo tháng
df.resample("M").sum()

# Tổng hợp theo ngày
df.resample("D").mean()
```
![alt text](image-2.png)

## Xử lý missing datetime (NaT)
```python
df["Date"].isna()
df["Date"].fillna(pd.Timestamp("2024-01-01"))
df = df.dropna(subset=["Date"])
```
## Tạo thời gian
```python
# Tạo khoảng thời gian
pd.date_range(start="2024-01-01", end="2024-12-31", freq="D")

# Tạo ngày giờ hiện tại
pd.Timestamp.now()

# Lấy ngày hiện tại không lấy giờ
pd.Timestamp.now().normalize() # Hoặc date()

# Lấy ngày hiện tại có timezone
pd.Timestamp.now(tz="Asia/Ho_Chi_Minh")

# Dùng để tính số ngày tồn kho
today = pd.Timestamp.now().normalize()

df["days_diff"] = (today - df["Date"]).dt.days
```
# Groupby
## Các phép tổng hợp quan trọng
```python
df.groupby("Department")["Salary"].agg("mean")
df.groupby("Department")["Salary"].agg("sum")
df.groupby("Department")["Salary"].agg("max")
df.groupby("Department")["Salary"].agg("min")
df.groupby("Department")["Salary"].agg("count")
df.groupby("Department")["Salary"].agg("median")
df.groupby("Department")["Salary"].agg("std")

# Nhiều phép cùng lúc
df.groupby("Department")["Salary"].agg(["mean", "max", "min", "count"])

# Nhiều cột
df.groupby("Department").agg({
    "Salary": "mean",
    "Bonus": "sum"
})

# Group theo nhiều cột
df.groupby(["Department", "Gender"])["Salary"].mean()
```

## Quan trọng
```python
# Thống kê theo nhóm rồi gán lại
df["dept_avg"] = df.groupby("Department")["Salary"].transform("mean")

# Loc theo điều kiện nhóm
df[df["Salary"] > df.groupby("Department")["Salary"].transform("mean")]

# Fillna theo nhóm
df["Salary"] = df["Salary"].fillna(
    df.groupby("Department")["Salary"].transform("median")
)
```
## Transform (Giữ nguyên số dòng)
```python
df["max_salary"] = df.groupby("Department")["Salary"].transform("max")
```

## Apply (tùy biến hoàn toàn)
```python
df.groupby("Department").apply(lambda x: x.nlargest(2, "Salary"))
```

## Agg (Tổng hợp nhiều phép tính)
```python
df.groupby("Department")["Salary"].agg(["mean", "max", "min"])
```
## Nhiều cột nhiều phép tính
```python
df.groupby("Department").agg({"Salary": ["mean", "max"],"Bonus": "sum"})
```
## Đặt tên cho cột mới
```python
df.groupby("Department").agg(
    avg_salary=("Salary", "mean"),
    total_bonus=("Bonus", "sum")
)
```
# Pivot & Crosstab
## Cú pháp
```python
df.pivot(index="Department", columns="Gender", values="Salary")

# Ví dụ cơ bản
pd.pivot_table(
    df,
    index="Department",
    columns="Gender",
    values="Salary",
    aggfunc="mean"
)
```
## Các hàm tổng hợp
```python
aggfunc="sum"
aggfunc="mean"
aggfunc="count"
aggfunc="max"
aggfunc="min"

# Hoặc nhiều hàm
aggfunc=["mean", "max"]
```
## Fill_value - Thay NaN
```python
pd.pivot_table(..., fill_value=0)
```
## Margins & margins_name - Thêm cột tổng cộng
```python
pd.pivot_table(..., fill_value=0)
# đổi tên tổng
pd.pivot_table(..., margins=True, margins_name="Total")

# Tham số dropna và sort
dropna=False

sort=False
```
## Pivot nhiều chiều
```python
# Nhiều index
pd.pivot_table(
    df,
    index=["Department", "Gender"],
    values="Salary",
    aggfunc="mean"
)

# Nhiều cols
pd.pivot_table(
    df,
    index=["Department", "Gender"],
    values="Salary",
    aggfunc="mean"
)

# Nhiều Values
pd.pivot_table(
    df,
    index="Department",
    values=["Salary", "Bonus"],
    aggfunc="mean"
)
```
## Crosstab
```python
# Cú pháp
pd.crosstab(row, column)

# Ví dụ
pd.crosstab(df["Department"], df["Gender"])
```
## crosstab nâng cao
```python
pd.crosstab(df["Department"], df["Gender"], normalize=True)
# Theo hàng
normalize="index"

# theo cột
normalize="cols"

# Crosstab có tổng
pd.crosstab(df["Department"], df["Gender"], margins=True)
```
## Crosstab với agg
```python
pd.crosstab(
    df["Department"],
    df["Gender"],
    values=df["Salary"],
    aggfunc="mean"
)
```
## Pattern giải thực tế
```python
# Trung bình lương theo phòng và giới tính
pd.pivot_table(df, index="Department", columns="Gender", values="Salary", aggfunc="mean")

# Tổng lương theo phòng
pd.pivot_table(df, index="Department", values="Salary", aggfunc="sum")

# Tỷ lệ nhân viên theo phòng
pd.crosstab(df["Department"], df["Gender"], normalize="index")

# Báo cáo excel đầy đủ
pd.pivot_table(
    df,
    index="Department",
    columns="Gender",
    values="Salary",
    aggfunc=["mean", "sum", "count"],
    margins=True
)

# Tùy chọn cột theo agg
pd.pivot_table(
    df,
    index=["Department", "Gender"],
    values=["Age", "Salary"],
    aggfunc={
        "Age": "mean",
        "Salary": "sum"
    }
).round(2)
```
# Hàm làm tròn
## Phân biệt apply và pipe
- DataFame.apply()
    - Pandas gọi hàm cho từng cột
    - input = Series
    - dùng khi xữ lý từng cột

- DataFrame.pipe()
    - df.pipe(func)
    - input = DataFrame

