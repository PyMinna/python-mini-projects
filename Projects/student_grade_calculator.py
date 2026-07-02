english = int(input("Enter your english mark: "))
maths = int(input("Enter your maths mark: "))
science = int(input("Enter your science mark: "))
social = int(input("Enter your social mark: "))
computer = int(input("Enter your computer mark: "))

total = english + maths + science + social + computer
average = total/5

if average>=90:
    grade = 'A+'
elif average>=80:
    grade = 'A'
elif average>=70:
    grade = 'B'
elif average>=60:
    grade = 'C'
elif average>=50:
    grade = 'D'
else:
    grade = 'E'


if english >= 40 and maths >= 40 and science >= 40 and social >=40 and computer >= 40:
    result = "PASS"
else:
    result = "FAIL"


print("Total mark= ",total)
print("Average= ",average)
print("Grade= ",grade)
print("Result= ",result)

