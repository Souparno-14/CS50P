import random


def main():
    level=get_level()
    correct=0
    for i in range(10):
        list_of_numbers=generate_integer(level)
        sum=0
        for j in range(len(list_of_numbers)):
            sum+=list_of_numbers[j]
        answer=int(input(f"{list_of_numbers[0]} + {list_of_numbers[1]} = "))
        if answer==sum:
            correct+=1
            continue
        else:
            print("EEE")
            answer=int(input(f"{list_of_numbers[0]} + {list_of_numbers[1]} = "))
            if answer==sum:
                correct+=1
                continue
            else:
                print("EEE")
                answer=int(input(f"{list_of_numbers[0]} + {list_of_numbers[1]} = "))
                if answer==sum:
                    correct+=1
                    continue
                else:
                     print(f"{list_of_numbers[0]} + {list_of_numbers[1]} = {sum}")

    print(f"Your score is {correct}")




def get_level():
    while True:
        try:
            val=int(input("Enter the level: "))
            if val>=1 and val<=3:
                return val
            else:
                continue
        except:
            continue


def generate_integer(level):
    if level==1:
        numbers=[]
        numbers.append(random.randint(0,9))
        numbers.append(random.randint(0,9))
        return numbers
    elif level==2:
        numbers=[]
        numbers.append(random.randint(10,99))
        numbers.append(random.randint(10,99))
        return numbers
    elif level==3:
        numbers=[]
        numbers.append(random.randint(100,999))
        numbers.append(random.randint(100,999))
        return numbers



if __name__ == "__main__":
    main()
