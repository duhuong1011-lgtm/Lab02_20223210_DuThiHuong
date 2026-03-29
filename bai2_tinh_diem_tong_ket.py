#khai báo điểm
from ast import In


diem_cc = 8.5                # điểm chuyên cần
diem_gk = 7.0                # điểm giữa kỳ 
diem_ck = 6.5                # điểm cuối kỳ
#khai báo hệ số
he_so_cc = 0.1              # hệ số chuyên cần
he_so_gk = 0.3              # hệ số giữa kỳ
he_so_ck = 0.6              # hệ số cuối kỳ
#tính điểm tổng kết
diem_tk = diem_cc * he_so_cc + diem_gk * he_so_gk + diem_ck * he_so_ck
#in kết quả ra màn hình
print("In Ket Qua" )    

print("Diem tong ket:", diem_tk)

