import httpx
from neptune.tools import *
from neptune.SYSTEM_PROMPT import SYSTEM_PROMPT

FUNCOES = {
    "web-search": web_search,
}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web-search",
            "description": "Fazer uma pesquisa na internet.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    }
]

def generate(prompt: str, think: bool = False):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt}
    ]

    while True:

        response = httpx.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "huihui_ai/qwen3-abliterated:8b",
                "messages": messages,
                "tools": TOOLS,
                "think": think,
                "stream": False
            },
            timeout=120
        )

        message = response.json()["message"]

        messages.append(message)

        tool_calls = message.get("tool_calls")

        if not tool_calls:
            return message["content"]

        print("Tool chamada!")

        for call in tool_calls:

            name = call["function"]["name"]
            args = call["function"]["arguments"]

            func = FUNCOES[name]

            resultado = func(**args)

            messages.append({
                "role": "tool",
                "tool_name": name,
                "content": str(resultado)
            })