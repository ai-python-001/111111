def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def chunk(lst, size):
    return [lst[i:i + size] for i in range(0, len(lst), size)]

def unique(lst):
    seen = set()
    return [x for x in lst if not (x in seen or seen.add(x))]

def frequency(lst):
    freq = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    return freq

def rotate(lst, n):
    if not lst:
        return lst
    n = n % len(lst)
    return lst[n:] + lst[:n]

def intersection(a, b):
    return list(set(a) & set(b))

def difference(a, b):
    return list(set(a) - set(b))


if __name__ == "__main__":
    print(flatten([1, [2, [3, 4]], 5]))
    print(chunk([1, 2, 3, 4, 5], 2))
    print(unique([1, 2, 2, 3, 3, 3]))
    print(frequency(["a", "b", "a", "c", "b", "a"]))
    print(rotate([1, 2, 3, 4, 5], 2))
