diem_cc = 8.5
diem_gk = 7.0
diem_ck = 8.5

he_so_cc= 0.1
he_so_gk=0.3
he_so_ck=0.6
diem_tk = diem_cc*he_so_cc + diem_gk*he_so_gk + diem_ck*he_so_ck

tong_ket = diem_tk
if tong_ket >=8.0:
    xep_loai = "Gioi"
elif tong_ket >=6.5:
    xep_loai = "Kha"    
elif tong_ket >=5.0:
    xep_loai = "Trung Binh"
else:    xep_loai = "Yeu"
print("IN RA MAN HINH KET QUA")
print ("diem_ck: ", diem_ck)
print("diem giua ky: ",diem_gk)
print("diem cuoi ky:", diem_ck)
print("Diem tong ket:", diem_tk)
print("Xep loai:", xep_loai)