import inflect
p=inflect.engine()

names=[]

while True:
    try:
        name=input()
        names.append(name)
    except:
        break

print(f"Adieu, adieu, to {p.join(names)}")

