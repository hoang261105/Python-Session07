import pandas as pd
# Khởi tạo data frame với dictionary
user_data = {
    'name': ["Nguyễn Văn A", "Lê Văn B", "Phạm Văn C"],
    "age": [10, 20, 30],
    "address": ["Hà Nội", "Hà Nam cũ", "Tây Ninh"]
}

myList = pd.DataFrame([
    [10, 20, 30, 40],
    [50, 40, 10, 30],
    [10, 41, 80, 100]
], index=["a", "b", "c"])

# In ra dữ liệu
df = pd.DataFrame(user_data)
print(df)

# Truy cập vào 1 cột
print("Cột name trong data frame")
print(df["name"])
print("Cột age trong data frame")
print(df["age"])

# Truy cập vào nhiều cột
print("Cột name, age trong data frame")
print(df[["name", "age"]])

# Truy cập vào 1 dòng
# print(myList.iloc[0])
# print(myList.loc[1])

# Thao tác liên quan đến thêm mới cột / dòng
user_data["email"] = ["nva@gmail.com", "lvb@gmail.com", "pvc@gmail.com"]
print("User data sau khi thêm vào: ")
print(user_data)

# Thao tác sửa dữ liệu trong data frame
myList.at['a', 2] = 100
print("My list sau khi cập nhật")
print(myList)
# Thao tác xóa hàng / cột
myList.drop(0, axis=1, inplace=True)
print("MyList sau khi xóa cột:")
print(myList)

myList.drop("a", axis=0, inplace=True)
print("MyList sau khi xóa hàng:")
print(myList)
