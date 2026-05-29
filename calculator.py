a=int(input("enter a number: "))
print("entered number is:", a)
b=int(input("enter another number: "))
print("entered number is:", b)
operation=input("enter the operation you want to perform: ")
if operation == "+":
    print("addition of", a, "and", b, "is:", a+b)
elif operation == "-":
    print("subtraction of", a, "and", b, "is:", a-b)
elif operation == "*":
    print("multiplication of", a, "and", b, "is:", a*b)
elif operation == "/":
    try:
      print("division of", a, "and", b, "is:", a/b)
    except ZeroDivisionError:
      print("Error: you cannot divide a number by zero.")
elif operation == "%":
    print("modulus of", a, "and", b, "is:", a%b)
elif operation == "//":
    print("int division of", a, "and", b, "is:", a//b)
else:    
    print("invalid operation")