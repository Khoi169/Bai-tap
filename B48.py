so_can_doan=64
dem=0
while True:
    doan=int(input())
    dem+=1
    if doan==so_can_doan:
        print(f"chinh xac!Ban da doan dung sau {dem} lan")
    elif doan<so_can_doan:
        print("Lon hon")
    else:
        print("Nho hon")