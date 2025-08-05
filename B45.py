a = int(input())
b = int(input())
a_goc=a
b_goc=b
while b!=0:
   if a>b:
       a,b=b,a-b
   else:
       b,a=a,b-a
print(a,(a_goc*b_goc)/a)
    