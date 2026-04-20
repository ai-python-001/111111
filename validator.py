import re

def is_email(s):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    return bool(re.match(pattern, s))

def is_phone_cn(s):
    return bool(re.match(r"^1[3-9]\d{9}$", s))

def is_url(s):
    pattern = r"^https?://[\w\-]+(\.[\w\-]+)+([\w\-\._~:/?#\[\]@!$&'()*+,;=%]*)$"
    return bool(re.match(pattern, s))

def is_integer_str(s):
    try:
        int(s)
        return True
    except ValueError:
        return False

def is_float_str(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def is_strong_password(s):
    if len(s) < 8:
        return False
    has_upper = any(c.isupper() for c in s)
    has_lower = any(c.islower() for c in s)
    has_digit = any(c.isdigit() for c in s)
    has_special = any(not c.isalnum() for c in s)
    return has_upper and has_lower and has_digit and has_special

def in_range(value, lo, hi):
    return lo <= value <= hi


if __name__ == "__main__":
    print(is_email("user@example.com"))
    print(is_phone_cn("13812345678"))
    print(is_strong_password("Abc@1234"))
    print(is_strong_password("weak"))
    print(in_range(5, 1, 10))
