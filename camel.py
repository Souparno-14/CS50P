camel=input("camelCase: ")
snake=""
for i in camel:
    if i.isupper():
        i=i.lower()
        snake=snake+"_"+i
    else:
        snake+=i
print(f"snake_case: {snake}")
