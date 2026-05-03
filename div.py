def div(a, b):  
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b
print(div(10, 2))  # Output: 5.0
print(div(10, 0))  # Output: Error: Division by zero is not allowed.