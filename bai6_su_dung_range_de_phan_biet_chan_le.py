# Bài 6: Sử dụng range() để in dãy số từ 1 đến 20 và phân loại chẵn/lẻ

print("Danh sách số từ 1 đến 20 và phân loại chẵn/lẻ:\n")

for i in range(1, 21):
    if i % 2 == 0:
        print(i, "- số chẵn")
    else:
        print(i, "- số lẻ")