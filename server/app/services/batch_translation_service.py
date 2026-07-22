from app.services.ollama_service import translate


def translate_batch(subtitles):

    texto = ""

    for item in subtitles:
        texto += item["text"] + "\n"

    prompt = f"""
Traduza cada linha para português.

REGRAS:

- Não explique.
- Não numere.
- Não pule linhas.
- Mantenha exatamente a mesma quantidade de linhas.

Texto:

{texto}
"""

    resposta = translate(prompt)

    linhas = resposta.split("\n")

    return [linha.strip() for linha in linhas if linha.strip()]