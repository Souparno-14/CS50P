import random

while True:
    try:
        n=int(input("Level: "))
        if n>1:
            break
        else:
            continue
    except ValueError:
        continue

answer=random.randint(1,n)

while True:
    try:
        guess=int(input("Guess: "))
        if guess>answer:
            print("Too large!")
        elif guess<answer:
            print("Too small!")
        else:
            print("Just right!")
            break
    except ValueError:
        continue


