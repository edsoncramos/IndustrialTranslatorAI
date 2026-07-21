import os
import requests

from app.prompts.system_prompt import SYSTEM_PROMPT

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")


def translate(text: str) -> str:
    """
    Traduz um texto utilizando o Ollama local.
    """

    prompt = f"""
{SYSTEM_PROMPT}

Texto:

{text}
"""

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

    data = response.json()

    translation = data.get("response", "").strip()

    return translation