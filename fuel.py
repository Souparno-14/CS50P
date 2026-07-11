while True:
    try:
        fraction=input("Fraction: ")
        x,y=fraction.split("/")
        f=int(x)/int(y)
        if f>1 or f<0:
            pass
        else:
            break
    except (ZeroDivisionError,ValueError) :
        pass


if f<0.99 and f>0.01:
    print(f"{int(round(f*100,0))}%")

elif f<=0.01:
    print("E")

else:
    print("F")


