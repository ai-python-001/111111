import re

def is_email(s):
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", s))

def is_phone(s):
    return bool(re.match(r"^1[3-9]\d{9}$", s))

def is_strong_password(s):
    if len(s) < 8:
        return False
    return (any(c.isupper() for c in s) and
            any(c.islower() for c in s) and
            any(c.isdigit() for c in s))

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

if __name__ == "__main__":
    print(is_email("user@example.com"))
    print(is_phone("13812345678"))
    print(is_strong_password("Abc12345"))
    print(is_number("3.14"))
