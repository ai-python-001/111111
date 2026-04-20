import json
import os

def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_text(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def file_exists(path):
    return os.path.isfile(path)

if __name__ == "__main__":
    write_text("/tmp/test6.txt", "hello file6")
    print(read_text("/tmp/test6.txt"))
    write_json("/tmp/test6.json", {"key": "value"})
    print(read_json("/tmp/test6.json"))
