n = int(input())
tong = 0
temp = n
while temp>0:
    chu_so=temp%10
    tong = tong + chu_so
    temp = temp//10
print(tong)