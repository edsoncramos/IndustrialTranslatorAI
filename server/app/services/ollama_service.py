import os
import requests

from app.prompts.system_prompt import SYSTEM_PROMPT

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")


def _send_prompt(prompt: str) -> str:

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,
                "top_p": 0.9
            }
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()


def translate(text: str) -> str:
    """
    Traduz uma única frase.
    """

    prompt = f"""
{SYSTEM_PROMPT}

Texto:

{text}
"""

    return _send_prompt(prompt)


def translate_batch(texts: list[str]) -> list[str]:
    """
    Traduz várias legendas em uma única chamada.
    """

    bloco = ""

    for i, texto in enumerate(texts, start=1):
        bloco += f"{i}. {texto}\n"

    prompt = f"""
{SYSTEM_PROMPT}

Você receberá várias legendas.

Regras:

- traduza todas
- mantenha exatamente a mesma ordem
- devolva somente as traduções
- uma tradução por linha
- não numere
- não explique nada

Legendas:

{bloco}
"""

    resposta = _send_prompt(prompt)

    linhas = [
        linha.strip()
        for linha in resposta.split("\n")
        if linha.strip()
    ]

    return linhas