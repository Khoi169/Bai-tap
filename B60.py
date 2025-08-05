def dem_tu(chuoi):
    if not chuoi or not chuoi.strip():
        return 0
    so_tu=chuoi.strip().split()
    return (len(so_tu))
def dao_nguoc_chuoi(chuoi):
    return chuoi[::-1]
def kiem_tra_palindrome(chuoi):
    if str(chuoi)==str(chuoi[::-1]):
        return True
    return False
def chuan_hoa_ten(ten):
    if not ten:
        return False
    cac_tu=ten.strip().split()
    chuan_hoa=(tu.capitalize() for tu in cac_tu)
    return"".join(cac_tu_chuan_hoa)
print(dao_nguoc_chuoi())