# sal = float(input("Enter your Salary: "))
# tax = sal *(0.1, 0.2)[sal > 50000]
# print("Tax to be paid:", tax)

sal = float(input("Enter your Salary: "))
if(sal <= 50000):
    tax = sal * 0.1
else:
    tax = sal * 0.2
print("Tax to be paid:", tax)
