def dien_tich_hinh_vuong(canh):
    if canh<=0:
        return "ERROR"
    return canh*canh
def dien_tich_hinh_chu_nhat(dai,rong):
    if dai>0 and rong>0:
        return dai*rong
    return "ERROR"
def dien_tich_hinh_tron(ban_kinh):
    if ban_kinh<=0:
        return "ERROR"
    return 3.14*ban_kinh*ban_kinh
def dien_tich_hinh_tam_giac(a,b,c):
    if a>0 and b>0 and c>0:
        s=(a+b+c)/2
        return (s*(s-a)*(s-b)*(s-c))**0.5
    return "ERROR"
print(dien_tich_hinh_tam_giac(1,2,3))