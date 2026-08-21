from operation import add, subtract, multiply

print("Simple Calculator")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Add:", add(num1, num2))
print("Subtract:", subtract(num1, num2))
print("Multiply:", multiply(num1, num2))
