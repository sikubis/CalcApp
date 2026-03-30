def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

def main():
    print("Combined Calculator")
    print(f"Add: {add(10, 5)}")
    print(f"Sub: {subtract(10, 5)}")
    print(f"Mul: {multiply(10, 5)}")
    print(f"Div: {divide(10, 5)}")

if __name__ == "__main__":
    main()
