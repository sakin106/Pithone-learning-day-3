a = int(input("Enter your age: "))
print("Your Age is: ",a)
#Condistions

if(a>18):
    print("You can Drive")
else:
    print("You can't Drive")

print(a>18)
print(a<=18)
print(a==18)
print(a!=18)

#practice
apple = 400
budget = 350
if(apple<=budget):
    print("I can Buy 1KG")
elif(budget>=200):
    print("Can Bye half KG")
else:
    print("I can't Buy")

num = int(input("Enter the value: "))
if(0<=num):
    print("Number is zero")
elif(0>num):
    print("Number is Negative")
else:
    print("Number is Positive")