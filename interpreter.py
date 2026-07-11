expression=input("Expression: ")
expression.strip()
x,y,z=expression.split(" ")
x=int(x)
z=int(z)
if y=="+":
    print(float(x+z))
elif y=="-":
    print(float(x-z))
elif y=="*":
    print(float(x*z))
else:
    if z!=0:
        print(float(x/z))
    else:
        print(f"{x} can't be divided by 0")
