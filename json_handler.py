import json
from typing import Any

def loads(s):
    return json.loads(s)

def dumps(obj, indent=None, ensure_ascii=False):
    return json.dumps(obj, indent=indent, ensure_ascii=ensure_ascii)

def pretty(obj):
    return dumps(obj, indent=2)

def get_nested(obj, *keys, default=None):
    cur = obj
    for key in keys:
        if isinstance(cur, dict):
            cur = cur.get(key)
        elif isinstance(cur, list) and isinstance(key, int):
            cur = cur[key] if 0 <= key < len(cur) else None
        else:
            return default
        if cur is None:
            return default
    return cur

def set_nested(obj, keys, value):
    cur = obj
    for key in keys[:-1]:
        cur = cur.setdefault(key, {})
    cur[keys[-1]] = value

def flatten_keys(obj, prefix="", sep="."):
    items = {}
    for k, v in obj.items():
        full_key = f"{prefix}{sep}{k}" if prefix else k
        if isinstance(v, dict):
            items.update(flatten_keys(v, full_key, sep))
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
    data = {"user": {"name": "Alice", "age": 30, "address": {"city": "Beijing"}}}
    print(pretty(data))
    print(get_nested(data, "user", "address", "city"))
    print(flatten_keys(data))

    a = {"x": 1, "y": {"a": 1, "b": 2}}
    b = {"y": {"b": 99, "c": 3}, "z": 4}
    print(merge(a, b))
