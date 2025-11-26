import pandas as pd

# Khởi tạo từ list
myList = [10, 20, 30, 40, 50]
series = pd.Series(myList)

print(f"{series}")

# Tạo index với chỉ số tùy chỉnh
seriesCusomeIndex = pd.Series(myList, index=['a', 'b', 'c', 'd', 'e'])
print(f"{seriesCusomeIndex}")

# Khởi tạo series từ dictionary
seriesDictionary = pd.Series({"name": "Nguyễn Văn A", "gender": "Nam"})
print("Series với dictionary")
print(seriesDictionary)

# Các thao tác cơ bản trong series
# 1. Thao tác lấy dữ liệu thông qua vị trí
print(f"Giá trị tại vị trí 1 trong list: {series[0]}")
print(f"Giá trị tại vị trí 1 trong seriesIndex: {seriesCusomeIndex["b"]}")

# 2. Thêm phần tử vào trong series
seriesCusomeIndex["f"] = 60
print(f"SeriseCusomeIndex sau khi thêm: {seriesCusomeIndex}")

# 3. Thao tác cập nhật phần tử
seriesCusomeIndex["f"] = 80
print(f"SeriseCusomeIndex sau khi cập nhật: {seriesCusomeIndex}")

# 4. Thao tác xóa phần tử khỏi series
del seriesCusomeIndex["f"]
print("SeriesCusomeIndex sau khi xóa: ")
print(seriesCusomeIndex)

# Xử lý dữ liệu thiếu
s = pd.Series([1, 2, 3, None, 10])
print(f"s có phải là dữ liệu thiếu không? {s.isnull()}")

s_filled = s.fillna(-1)
print("s sau khi đã fill")
print(f"{s_filled}")

print("s_filled sau khi nhân với 2")
print(s_filled * 2)