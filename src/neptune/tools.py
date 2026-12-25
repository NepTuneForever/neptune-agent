from ddgs import DDGS
import os

WORKSPACE = os.path.expanduser("~")

def search_files(extensions):

    ignorar = [
        r"c:\windows",
        r"c:\program files",
        r"c:\program files (x86)",
        r"c:\programdata",
        r"c:\$recycle.bin",
        r"c:\system volume information"
    ]

    extensoes = [
        ext.lower() for ext in extensions
        if ext.lower() not in [".zip", ".7z", ".rar"]
    ]

    resultados = []

    for raiz, pastas, arquivos in os.walk("C:\\"):

        pastas[:] = [
            p for p in pastas
            if os.path.join(raiz, p).lower() not in ignorar
            and p.lower() != "appdata"
        ]

        encontrados = [
            arquivo for arquivo in arquivos
            if os.path.splitext(arquivo)[1].lower() in extensoes
        ]

        if encontrados:
            resultados.append((len(encontrados), raiz, encontrados))

    resultados.sort(reverse=True)

    resposta = ""

    for quantidade, pasta, arquivos in resultados[:15]:

        resposta += "\n[POSSÍVEL PASTA DE JOGOS]\n"
        resposta += "Caminho: " + pasta + "\n"
        resposta += "Quantidade de ROMs: " + str(quantidade) + "\n"

        for arquivo in arquivos[:10]:
            resposta += "- " + arquivo + "\n"

    return resposta if resposta else "Nenhum jogo encontrado."


def get_current_directory():
    return os.getcwd()


def list_files(path="."):

    caminho = os.path.abspath(os.path.join(WORKSPACE, path))

    try:
        arquivos = os.listdir(caminho)

        resposta = "Diretório: " + caminho + "\n\n"

        for arquivo in arquivos:
            endereco = os.path.join(caminho, arquivo)

            if os.path.isdir(endereco):
                resposta += "[PASTA] " + arquivo + "\n"
            else:
                resposta += "[ARQUIVO] " + arquivo + "\n"

        return resposta

    except (FileNotFoundError, NotADirectoryError):
        return "Caminho inválido: " + caminho

    except PermissionError:
        return "Sem permissão: " + caminho


def read_file(path: str):
    arquivo = open(path, "r")

    content = arquivo.read()

    arquivo.close()

    return content

def write_file(path: str, content: str):

    caminho = os.path.join(WORKSPACE, path)

    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(content)

    return "Arquivo salvo com sucesso: " + caminho

def web_search(query : str)->str:
    print("Pesquisa solicitada:", query)
    resultados = DDGS(timeout=25).text(
        query,
        region="br-pt",
        max_results=5
    )

    if not resultados:
        return "Nenhum resultado foi encontrado"

    resposta = ""

    for resultado in resultados:
        titulo = resultado["title"]
        url = resultado["href"]
        descricao = resultado["body"]

        resposta += "Titulo: " + titulo + "\n"
        resposta += "URL: " + url + "\n"
        resposta += "Descrição: " + descricao + "\n\n"

    return resposta