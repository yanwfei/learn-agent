from dotenv import load_dotenv
import os
import json
from openai import OpenAI
from pathlib import Path


load_dotenv()
os.getenv("API_KEY")
api_key = os.getenv("API_KEY")



def send_messages(messages):
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=messages,
        tools=tools
    )
    return response.choices[0].message

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
)

def add(a, b):
    return a + b

tools = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "get two numbers sum",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a","b"]
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_directory",
            "description": "list files and dirs in path",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"}
                },
                "required": ["path"]
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "read the file of path",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"}
                },
                "required": ["path"]
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Append content to the end of a file. This function DOES NOT overwrite or replace the existing file content. If the file does not exist, it will be created.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["path", "content"]
            },
        }
    },
]

def list_directory(path="."):
    try:
        directory = Path(path)

        if not directory.exists():
            return f"Error: Directory {directory} does not exist"

        if not directory.is_dir():
            return f"Error: Directory {directory} is not a directory"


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
        # 自动创建父目录
        file.parent.mkdir(parents=True, exist_ok=True)

        # a 模式：不存在则创建，存在则追加
        with file.open("a", encoding="utf-8") as f:
            f.write(content)
        return f"Success: File {file} written"
    except Exception as e:
        return f"Error: {e}"

tool_map={
    "list_directory": list_directory,
    "read_file": read_file,
    "write_file": write_file,
    "add" : add
}
messages = [{"role": "system", "content": "You are a work assistant, who is talented in solve compute files. You can use"
                                          +"tools to help user."}]

# 帮我找到当前目录下的配置文件并把deepseek的base_url写进去
while (True):
    user_input = input("请输入内容> ")
    messages.append({"role": "user", "content": user_input})
    message = send_messages(messages)
    print(message.content)
    messages.append(message)
    if message.tool_calls:
        while message.tool_calls is not None:
            print(f"AI想要使用工具：{message.tool_calls[0].function.name}")
            tool = message.tool_calls[0]
            f = tool_map[tool.function.name]
            args = json.loads(tool.function.arguments)
            tool_call = f(**args)
            print(f"工具执行结果：{tool_call}")
            messages.append({"role": "tool", "tool_call_id": tool.id, "content": tool_call})
            message = send_messages(messages)
            messages.append(message)

    # tool = message.tool_calls[0]
    # messages.append(message)
    # f = tool_map[tool.function.name]
    # args = json.loads(tool.function.arguments)
    # tool_result = f(**args)
    # messages.append({"role": "tool", "tool_call_id": tool.id, "content": str(tool_result)})
    # message = send_messages(messages)