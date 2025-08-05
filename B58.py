def kiem_tra_nguyen_to(n):
    if n<2:
        return False
    elif n==2:
        return True
    else:
        for i in range(3,int(n**0.5)+1):
            if n%i==0:
                return False
            return True
        