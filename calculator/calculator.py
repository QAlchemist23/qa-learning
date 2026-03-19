def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b


print("Calculator")

a = float(input("First number: "))
b = float(input("Second number: "))

print("1 add")
print("2 subtract")
print("3 multiply")
print("4 divide")

choice = input("Choose operation: ")