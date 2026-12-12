#questions - 1. Calculator: Make a simple calculator using +, -, *, /.

num = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

ope = ["+", "-", "*", "/"]

si = input("Enter operator (+, -, *, /): ")

if si == "+":
    ans = num + num2
    print(f"the answer is {ans}")
if si == "-":
    ans = num - num2 
    print(f"the answer is {ans}")
elif si == "*":
    ans = num * num2
    print(f"the answer is {ans}")
elif si == "/":
    ans = num / num2
    print(f"the answer is {ans}")   
else:
    print(" beyond my code")    

