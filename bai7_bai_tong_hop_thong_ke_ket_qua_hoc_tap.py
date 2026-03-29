
# Danh sách dữ liệu
ten = ["A", "B", "C", "D"]
diem = [7.5, 8.0, 6.5, 9.0]

# Khởi tạo biến
tong = 0
dem_dat = 0

# In danh sách sinh viên và điểm, tính tổng và đếm điểm đạt
print("Danh sách sinh viên và điểm số:")
for i in range(len(ten)):
    print(ten[i], "-", diem[i])
    
    tong += diem[i]                    # tích lũy tổng điểm
    
    if diem[i] >= 5:
        dem_dat += 1                   # đếm sinh viên đạt

# Tính các giá trị thống kê
dtb = tong / len(diem)
max_diem = max(diem)
vi_tri = diem.index(max_diem)          # vị trí của điểm cao nhất

# In kết quả
print("\n=== KẾT QUẢ THỐNG KÊ ===")
print("Điểm trung bình:", round(dtb, 2))
print("Sinh viên có điểm cao nhất:", ten[vi_tri], "(", max_diem, "điểm)")
print("Số sinh viên đạt (>= 5):", dem_dat)

# Kết luận chất lượng lớp
print("\nKết luận:")
if dtb >= 8:
    print("Lớp học tốt")
elif dtb >= 6.5:
    print("Lớp học khá")
else:
    print("Cần cải thiện")