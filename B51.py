a = float(input())
b = float(input())
c = float(input())
d = b**2 - 4*a*c
if a==0:
    if b==0:
        if c==0:
            print(f"phuong trinh co vo so nghiem")
        else:
            print(f"phuong trinh vo nghiem")
    else:
        print(-c/b)
else:
    if d>0:
        x1=(-b + d**0.5)/(2*a)
        x2=(-b - d**0.5)/(2*a)
        print(f"phuong trinh co hai nghiem pb x1={x1}, x2={x2}")
    elif d==0:
        print(f"phuong trinh co nghiem kep x1=x2=-b/2a")
    else:
        print(f"phuong trinh vo nghiem")