def get_nested(obj, *keys, default=None):
    cur = obj
    for key in keys:
        if isinstance(cur, dict):
            cur = cur.get(key)
        else:
            return default
        if cur is None:
            return default
    return cur

def flatten_dict(obj, prefix="", sep="."):
    items = {}
    for k, v in obj.items():
        full_key = f"{prefix}{sep}{k}" if prefix else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, full_key, sep))
        else:
            items[full_key] = v
    return items

def merge(base, override):
    result = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(result.get(k), dict):
            result[k] = merge(result[k], v)
        else:
            result[k] = v
    return result

if __name__ == "__main__":
    data = {"a": {"b": {"c": 42}}}
    print(get_nested(data, "a", "b", "c"))
    print(flatten_dict(data))
    print(merge({"x": 1, "y": {"a": 1}}, {"y": {"b": 2}, "z": 3}))
