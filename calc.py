def add(a,b):
    sum = a+b
    return add

def subtract(a,b):
    return a-b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
