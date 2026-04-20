def reverse(s):
    return s[::-1]

def is_palindrome(s):
    return s == s[::-1]

def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")

def upper_words(s):
    return " ".join(w.upper() for w in s.split())

if __name__ == "__main__":
    print(reverse("hello"))
    print(is_palindrome("racecar"))
    print(count_vowels("hello world"))
    print(upper_words("hello world"))
