def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s.isalnum() and s[0:2].isalpha() and (len(s)>=2 and len(s)<=6):
        if s.isalpha():
            return True
        else:
            for i in range(len(s)):
                if s[i]=="1"or s[i]=="2"or s[i]=="3"or s[i]=="4"or s[i]=="5"or s[i]=="6"or s[i]=="7"or s[i]=="8"or s[i]=="9":
                    first = i
                    break
                elif s[i]=="0":
                    return False
                else:
                    continue

            if s[len(s)-1:first-1:-1].isdigit():
                    return True
    else:
         return False



main()

# plate="CS50"
# x=plate[0:2].isalpha()
# print(x)
