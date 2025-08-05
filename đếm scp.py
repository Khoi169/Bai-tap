L=int(input())
R=int(input())
count=0
for i in range(L,R+1):
    if i**0.5==int(i**0.5):
        count+=1
        print(count)