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

def power(base, exp):
    return base ** exp

def modulo(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a % b


if __name__ == "__main__":
    print(add(3, 5))
    print(subtract(10, 4))
    print(multiply(6, 7))
    print(divide(20, 4))
    print(power(2, 10))
