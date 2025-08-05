n = int(input())
if n == 0:
    nhi_phan="0"
else:
    nhi_phan=""
    while n>0:
       nhi_phan +=str(n%2)
       n//=2
print(nhi_phan)
