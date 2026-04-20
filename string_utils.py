def reverse(s):
    return s[::-1]

def is_palindrome(s):
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

def count_words(s):
    return len(s.split())

def capitalize_words(s):
    return " ".join(word.capitalize() for word in s.split())

def remove_duplicates(s):
    seen = set()
    result = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            result.append(ch)
    return "".join(result)

def truncate(s, max_len, suffix="..."):
    if len(s) <= max_len:
        return s
    return s[:max_len - len(suffix)] + suffix


if __name__ == "__main__":
    print(reverse("hello"))
    print(is_palindrome("racecar"))
    print(count_words("hello world foo"))
    print(capitalize_words("hello world"))
    print(truncate("this is a long string", 10))
