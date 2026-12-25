from ddgs import DDGS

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