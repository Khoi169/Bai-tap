a=int(input())
b=int(input())
while b!=0:
    if a>b:
        a,b=b,a-b
    else:
        b,a=a,b-a
print(a)