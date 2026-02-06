age = int(input("Enter your age : "))
if(age > 18):
    print("You can vote :")
elif(age == 18): 
    print("You are eligible for vote :")
elif(age < 10):
    print("You can vote for child :")       
else:
    print("you cannot vote :")    