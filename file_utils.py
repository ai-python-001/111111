import os
import json
import shutil

def read_text(path, encoding="utf-8"):
    with open(path, "r", encoding=encoding) as f:
        return f.read()

def write_text(path, content, encoding="utf-8"):
    with open(path, "w", encoding=encoding) as f:
        f.write(content)

def read_lines(path, encoding="utf-8"):
    with open(path, "r", encoding=encoding) as f:
        return [line.rstrip("\n") for line in f]

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path, data, indent=2):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)

def file_exists(path):
    return os.path.isfile(path)

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def file_size(path):
    return os.path.getsize(path)

def copy_file(src, dst):
    shutil.copy2(src, dst)

def list_files(directory, ext=None):
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    if ext:
        files = [f for f in files if f.endswith(ext)]
    return sorted(files)


if __name__ == "__main__":
    write_text("/tmp/test_file_utils.txt", "hello\nworld\n")
    print(read_lines("/tmp/test_file_utils.txt"))
    print(file_size("/tmp/test_file_utils.txt"))
