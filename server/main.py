from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

from app.services.ollama_service import translate

load_dotenv()

app = FastAPI(
    title="Industrial Translator AI",
    version="2.0.0"
)


class TranslationRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "status": "online",
        "version": "2.0.0"
    }


@app.get("/health")
def health():
    return {
        "server": "ok"
    }


@app.post("/translate")
def translate_text(req: TranslationRequest):

    try:

        result = translate(req.text)

        return {
            "success": True,
            "translation": result
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }