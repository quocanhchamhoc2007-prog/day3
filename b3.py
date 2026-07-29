inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {
        "id": "SP4",
        "ten": "Màn hình Dell 27 inch",
        "gia": 4500000,
        "danh_muc": "Thiết bị",
    },
    {
        "id": "SP5",
        "ten": "Sạc dự phòng 20000mAh",
        "gia": 350000,
        "danh_muc": "Phụ kiện",
    },
]

students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4},
]

# 1
def linear_search_filter(cart, target_category, max_price):
    result = []

    for item in cart:
        if item["gia"] <= max_price and item["danh_muc"] == target_category:
            result.append(item)
    return result
filtered = linear_search_filter(inventory, "Phụ kiện", 1000000)

print("KẾT QUẢ LỌC SẢN PHẨM (LINEAR SEARCH MULTI-CRITERIA)")
print("Danh mục tìm kiếm: Phụ kiện | Giá tối đa: 1,000,000 VNĐ")
print(f"Tìm thấy {len(filtered)} sản phẩm phù hợp:")
for item in filtered:
    print(f"  -> [{item['id']}] {item['ten']} | Giá: {item['gia']:,} VNĐ")
# b2

n = len(students)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if students[j]["gpa"] < students[j + 1]["gpa"]:
            students[j], students[j + 1] = students[j + 1], students[j]
            swapped = True
    if not swapped:
        break
print("BẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")
for i, student in enumerate(students, start=1):
    print(f"Top {i}: {student['name']} - {student['gpa']} điểm")
