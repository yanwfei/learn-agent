from dotenv import load_dotenv
import os
import json
from openai import OpenAI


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
]
tool_map={
    "add" : add
}
messages = [{"role": "user", "content": "What's the sum of 543 and 987?"}]
message = send_messages(messages)
print()
print(f"User>\t {messages[0]['content']}")

tool = message.tool_calls[0]
messages.append(message)
f = tool_map[tool.function.name]
args = json.loads(tool.function.arguments)
tool_result = f(**args)
messages.append({"role": "tool", "tool_call_id": tool.id, "content": str(tool_result)})
message = send_messages(messages)
print(f"Model>\t {message.content}")