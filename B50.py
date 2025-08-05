n = int(input())
tong_diem=0
for i in range(1,n+1):
    diem=float(input(f"diem mon {i} la: "))
    tong_diem+=diem
    diem_tb=tong_diem/n
if diem_tb >= 9:
    print("Xuat xac")
elif 8 <= diem_tb <9:
    print("Gioi")
elif 6.5 <= diem_tb <8:
    print("Kha")
elif 5 <= diem_tb <6.5:
    print("Trung binh")
else:
    print("Yeu")
            