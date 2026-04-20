def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

if __name__ == "__main__":
    print(add(1, 2))
    print(subtract(10, 3))
    print(multiply(4, 5))
    print(divide(10, 2))
