

def add(a,b):
    return a + b

def sub(a,b):
    return a-b

def mul(a,b):
    return a * b

def divide(a,b):
    if b != 0:
        return a/b
    else:
        return " Error! ZeroDivisionError"

print("Basic Calculator!")
print("1. Addition Of Two Numbers")
print("2. Subtraction Of Two Numbers")
print("3. Multiplication Of Two Numbers")
print("4. Division Of Two Numbers")

choice = int(input("Enter Choice (1/2/3/4) : "))

num1 = float(input("Enter first Value: "))
num2 = float(input("Enter Second Value: "))

if choice ==1:
    print(f"{num1} + {num2} = {add(num1,num2)}")
elif choice == 2 :
    print(f"{num1} - {num2} = {sub(num1,num2)}")
elif choice == 3:
    print(f"{num1} X {num2} = {mul(num1,num2)}")
elif choice == 4:
    print(f"{num1} / {num2} = {divide(num1,num2)}")
else:
    print("Please Enter Valid Choice")