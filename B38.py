n = int(input())
max_num=int(input())
for i in range(2,n+1):
    num = int(input())
    if num > max_num:
        max_num = num
print(max_num)
