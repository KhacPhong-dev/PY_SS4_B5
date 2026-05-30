users =[]
is_suscess = True
count = 1

while is_suscess:
    
    user = int(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
    count+=1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    users += [user]
    if choice =="k" or choice =="K":
        is_suscess = False
result = [i for i in users if i > 1000000]
result2 = [i for i in users if i > sum(users)/len(users)]
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {len(users)}")
print(f"Tổng doanh thu ngày hôm nay: {sum(users)}")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {len(result)}")
print(f"Tỷ lệ hóa đơn lớn đạt: {(len(result2)/len(users))*100}% trên tổng số đơn hàng.")

tong_doanh_thu = 0
tong_hoa_don = 0
hoa_don_lon = 0
khach_hang = 1

while True:
    hoa_don = int(input(f"Khách hàng {khach_hang} - Nhập giá trị hóa đơn: "))

    tong_doanh_thu += hoa_don
    tong_hoa_don += 1

    if hoa_don >= 1000000:
        hoa_don_lon += 1

    tiep_tuc = input("Có muốn nhập tiếp không? (C/K): ")

    if tiep_tuc.lower() == "k":
        break

    khach_hang += 1

if tong_hoa_don > 0:
    ty_le = (hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {tong_hoa_don} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {tong_doanh_thu:,} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {hoa_don_lon} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le:.1f}% trên tổng số đơn hàng.")