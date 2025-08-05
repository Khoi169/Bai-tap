a = float(input())
b = float(input())
phep_toan = input()
if phep_toan=="+":
    print(a+b)
elif phep_toan=="-":
    print(a-b)
elif phep_toan=="*":
    print(a*b)
else:
    if b==0:
        print("ERROR")
    else:
        print(a/b)
