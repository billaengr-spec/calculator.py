def add(x,y):
    return x+y
def multiply(x,y):
    return x*y
def division(x,y):
    if y!=0: 
      return x/y
def add(x,y):
    return x+y

print("select operation")
print("1.addition")
print("2.subtract")
print("3.multiply")
print("4.division")


choice=input("enter choice(1/2/3/4):")

num1=float(input("enter the first number:"))
num2=float(input("enter the second number:"))

if choice=="1":
    print(f"result:{num1}+{num2}={add(num1,num2)}")
elif choice=="2":    
    print(f"result:{num1}-{num2}={subtract(num1,num2)}")
elif choice=="3":
    print(f"result:{num1}*{num2}={multiply(num1,num2)}")
elif choice=="4":    
    print(f"result:{num1}/{num2}={division(num1,num2)}")

else:
    print("invalid operation! please try again")    

        