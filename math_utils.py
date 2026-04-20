import math

def factorial(n):
    if n < 0:
        raise ValueError("负数无阶乘")
    return math.factorial(n)

def gcd(a, b):
    return math.gcd(a, b)

def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def primes_up_to(n):
    return [i for i in range(2, n + 1) if is_prime(i)]

def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

def clamp(value, lo, hi):
    return max(lo, min(hi, value))


if __name__ == "__main__":
    print(factorial(10))
    print(gcd(48, 18))
    print(lcm(12, 15))
    print(is_prime(97))
    print(fibonacci(10))
    print(primes_up_to(30))
