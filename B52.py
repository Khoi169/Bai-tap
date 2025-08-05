a = float(input())
b = float(input())
c = float(input())
d = float(input())
e = float(input())
f = float(input())
D=a*e - b*d
Dx=c*e - b*f
Dy=a*f - c*d
if D!=0:
    x=Dx/D
    y=Dy/D
    print(f"hpt có nghiệm x={x}, y={y}")
elif Dx==Dy==0:
    print(f"hpt có vô số nghiệm")
else:
    print(f"hpt vô nghiệm")
    