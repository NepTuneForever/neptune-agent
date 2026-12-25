import httpx
from neptune.tools import *
from neptune.SYSTEM_PROMPT import SYSTEM_PROMPT

FUNCOES = {
    "web-search": web_search,
    "write-file": write_file,
    "read-file": read_file,
    "list-files": list_files,
    "get_current_directory": get_current_directory,
    "search-files": search_files,
}

TOOLS = [

    {
        "type": "function",
        "function": {
            "name": "search-files",
            "description": "Procura arquivos no computador pelas extensões. Para jogos de emuladores, utilize extensões de ROMs e arquivos compactados.",
            "parameters": {
                "type": "object",
                "properties": {
                    "extensions": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Extensões dos arquivos procurados, incluindo o ponto."
                    }
                },
                "required": ["extensions"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_current_directory",
            "description": "Descobre o diretório atual de execução do Neptune.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },

    # Web-Search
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
            },
        },
    },

    # List-Files
    {
        "type": "function",
        "function": {
            "name": "list-files",
            "description": "Listar Arquivos de um repositorio.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"}
                },
                "required": ["path"]
            },
        },
    },

    # Read-Files
    {
        "type": "function",
        "function": {
            "name": "read-file",
            "description": "Listar Arquivos de um repositorio.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"}
                },
                "required": ["path"]
            }
        }
    },

    # Write-Files
    {
        "type": "function",
        "function": {
            "name": "write-file",
            "description": "Cria ou modifica arquivos no computador. Recebe o caminho e o conteúdo que será escrito.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["path", "content"]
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

        for call in tool_calls:

            name = call["function"]["name"]
            args = call["function"]["arguments"]

            print("Tool chamada!: " + call["function"]["name"])
            print("ARGUMENTOS:", args)

            func = FUNCOES[name]

            resultado = func(**args)

            messages.append({
                "role": "tool",
                "tool_name": name,
                "content": str(resultado)
            })