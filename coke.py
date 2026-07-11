price=50
amount_entered=0
while(amount_entered<50):
    print(f"Amount Due: {price}")
    insert=int(input("Insert Coin: "))
    if insert==10 or insert==25 or insert==5:
        amount_entered+=insert
        price=price-insert
    else:
        continue

print(f"Change Owed: {amount_entered-50}")
