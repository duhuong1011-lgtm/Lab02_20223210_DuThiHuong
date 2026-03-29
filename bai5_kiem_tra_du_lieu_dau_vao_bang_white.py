diem = float(input("Nhập điểm từ 0 đến 10: "))

while diem < 0 or diem > 10:
    print("Dữ liệu không hợp lệ, nhập lại.")
    diem = float(input("Nhập điểm từ 0 đến 10: "))

print("Điểm hợp lệ là:", diem)