e=int(input("enter your english marks: "))
m=int(input("enter your maths marks: "))
s=int(input("enter your science marks: "))

total_marks= m+e+s
average=total_marks/3

percentage=(total_marks/300)*100
grade=""
if percentage>90:
    grade='A'
elif percentage>80:
    grade="B"
elif percentage>70:
    grade="C"

print(f"total marks is {total_marks} \naverage is {average} \ngrade is {grade}")
