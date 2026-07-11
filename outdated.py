months=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date=input("Date: ")
    try:
        month,day,year=date.split("/")
        if (int(day)<=31 and int(day)>=1) and (int(month)>=1 and int(month)<=12):
            break
        
    except:
        try:
            old_month,joint=date.split(" ",1)
            for i in range(len(months)):
                if old_month==months[i]:
                    month=i+1
            joint=joint.strip()
            day,year=joint.split(",")
            if (int(day)<=31 and int(day)>=1) and (int(month)>=1 and int(month)<=12):
                break
            else:
                pass
        except:
            pass

print(f"{year}-{int(month):02}-{int(day):02}")



