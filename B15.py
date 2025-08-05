n = int(input())
if n<2:
    print("Khong la snt")
else:
    for i in range(2, int(n**0.5) + 1):
        if n%i==0:
            print("Khong la snt")
        else:
            print("la snt")