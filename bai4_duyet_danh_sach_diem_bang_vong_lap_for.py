# Danh sách điểm
diem = [7.5, 8.0, 4.5, 6.0, 9.0, 5.5, 3.5]

# Khởi tạo các biến
tong = 0
dem_dat = 0

print("Các điểm:")
for x in diem:
    print(x)
    tong += x                    
    if x >= 5:
        dem_dat += 1             

# Tính điểm trung bình
dtb = tong / len(diem)

# In kết quả
print("\nĐiểm trung bình:", dtb)
print("Điểm lớn nhất:", max(diem))
print("Số điểm đạt (từ 5 trở lên):", dem_dat)