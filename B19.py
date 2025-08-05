n = int(input())
m=0
for i in range(1,n+1):
    if n%i==0:
        m+=i
if m==2*n:
    print("la shh")
else:
    print("khong la shh")