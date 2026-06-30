import os
from pathlib import Path
def list_directory(path="."):
    try:
        directory = Path(path)

        if not directory.is_dir():
            return f"Error: Directory {directory} is not a directory"
        if not directory.exists():
            return f"Error: Directory {directory} does not exist"

        items = []

        for item in sorted(directory.iterdir()):
            if item.is_dir():
                items.append(f"[DIR] {item.name}")
            if item.is_file():
                items.append(f"[FILE] {item.name}")

        if len(items) == 0:
            return f"Directory {directory} contains no files"

        return "\n".join(items)

    except Exception as e:
        return f"Error: {e}"

def read_file(path:str) -> str:
    try:
        file = Path(path)

        if not file.exists():
            return f"Error: File {file} does not exist"

        if not file.is_file():
            return f"Error: File {file} is not a file"

        return file.read_text(encoding="utf-8")
    except Exception as e:
        return f"Error: {e}"

def write_file(path:str, content:str) -> str:
    try:
        file = Path(path)
        if not file.exists():
            return f"Error: File {file} does not exist"
        if not file.is_file():
            return f"Error: File {file} is not a file"
        with file.open("a", encoding="utf-8") as f:
            f.write(content)
        return f"Success: File {file} written"
    except Exception as e:
        return f"Error: {e}"



print(write_file("main.py", "b"))