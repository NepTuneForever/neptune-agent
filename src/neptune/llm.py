import httpx
from neptune.tools import *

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


def generate(prompt: str, think: bool):
    if not think:
        think = False

    messages = [
        {
            "role": "system",
            "content": "Quando receber resultados de pesquisas, interprete as informações e responda ao usuário de forma natural. Não apenas copie os resultados."
        },
        {"role": "user", "content": prompt}
    ]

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

    if message.get("tool_calls"):
        print("Tool chamada!")

        messages.append(message)

        call = message["tool_calls"][0]

        func = FUNCOES[call["function"]["name"]]
        args = call["function"]["arguments"]

        resultado = func(**args)

        messages.append({
            "role": "tool",
            "tool_name": call["function"]["name"],
            "content": str(resultado)
        })

        response = httpx.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "huihui_ai/qwen3-abliterated:8b",
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        return response.json()["message"]["content"]

    return message["content"]