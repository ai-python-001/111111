def mean(data):
    if not data:
        raise ValueError("数据为空")
    return sum(data) / len(data)

def median(data):
    if not data:
        raise ValueError("数据为空")
    s = sorted(data)
    n = len(s)
    mid = n // 2
    return (s[mid - 1] + s[mid]) / 2 if n % 2 == 0 else s[mid]

def variance(data, population=True):
    if not data:
        raise ValueError("数据为空")
    m = mean(data)
    denom = len(data) if population else len(data) - 1
    return sum((x - m) ** 2 for x in data) / denom

def std_dev(data, population=True):
    return variance(data, population) ** 0.5

def normalize(data):
    lo, hi = min(data), max(data)
    if lo == hi:
        return [0.0] * len(data)
    return [(x - lo) / (hi - lo) for x in data]

def group_by(records, key):
    groups = {}
    for record in records:
        k = record[key]
        groups.setdefault(k, []).append(record)
    return groups

def pivot(records, row_key, col_key, val_key):
    result = {}
    for r in records:
        row = r[row_key]
        col = r[col_key]
        result.setdefault(row, {})[col] = r[val_key]
    return result


if __name__ == "__main__":
    data = [4, 8, 15, 16, 23, 42]
    print(mean(data))
    print(median(data))
    print(std_dev(data))
    print(normalize(data))
