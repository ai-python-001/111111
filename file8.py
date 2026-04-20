def mean(data):
    return sum(data) / len(data)

def median(data):
    s = sorted(data)
    n = len(s)
    mid = n // 2
    return (s[mid - 1] + s[mid]) / 2 if n % 2 == 0 else s[mid]

def std_dev(data):
    m = mean(data)
    return (sum((x - m) ** 2 for x in data) / len(data)) ** 0.5

def normalize(data):
    lo, hi = min(data), max(data)
    if lo == hi:
        return [0.0] * len(data)
    return [(x - lo) / (hi - lo) for x in data]

if __name__ == "__main__":
    data = [4, 8, 15, 16, 23, 42]
    print(mean(data))
    print(median(data))
    print(std_dev(data))
    print(normalize(data))
