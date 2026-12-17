[17/12, 12:12 pm] ARYAN: def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Example usage
num = int(input("Enter a number: "))
print(f"The factorial of {num} is {factorial(num)}")
[17/12, 12:12 pm] ARYAN: # Default rate is set to 5% and time to 1 year
def simple_interest(principal, rate=5.0, time=1):
    si = (principal * rate * time) / 100
    return si

# Example usage
print("Simple Interest (using defaults):", simple_interest(1000))
print("Simple Interest (custom values):", simple_interest(1000, 7.5, 3))
[17/12, 12:12 pm] ARYAN: square = lambda x: x ** 2

# Example usage
num = float(input("Enter a number to square: "))
print(f"The square of {num} is {square(num)}")
[17/12, 12:12 pm] ARYAN: def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b
[17/12, 12:12 pm] ARYAN: import mymath

x = 20
y = 5

print("Addition:", mymath.add(x, y))
print("Subtraction:", mymath.subtract(x, y))
print("Multiplication:", mymath.multiply(x, y))
print("Division:", mymath.divide(x, y))