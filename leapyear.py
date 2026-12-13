year=int(input("ENTER YEAR: "))

if (year %4 ==0 and year%100!=0) or year % 400==0:
    print("ITS A LEAP YEAR")
else:
    print("ITS NOT A LEAP YEAR")