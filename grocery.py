grocery={}


while True:
    try:
        item=input()
        if item not in grocery:
            grocery[item]=1
        else:
            grocery[item]+=1

    except EOFError:
        break

grocery_list=sorted(grocery)

for i in grocery_list:
    print(f"{grocery[i]} {i.upper()}")


