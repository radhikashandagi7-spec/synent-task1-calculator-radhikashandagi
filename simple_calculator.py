print("Simple Calculator")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("1 for Addition")
print("2 for Subtraction")
print("3 for Multiplication")
print("4 for Division")

operation=input("Enter operation: ")

if operation == "1":
    print("Result:", num1 + num2)

elif operation == "2":
    print("Result:", num1 - num2)

elif operation == "3":
    print("Result:", num1 * num2)

elif operation == "4":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operation")