def flatten(lst):
    result = []
    for item in lst:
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

if __name__ == "__main__":
    print(flatten([1, [2, [3, 4]], 5]))
    print(chunk([1, 2, 3, 4, 5], 2))
    print(unique([1, 2, 2, 3, 3]))
    print(frequency(["a", "b", "a", "c"]))
