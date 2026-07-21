from pathlib import Path
import subprocess
import os
import shutil
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]

VIDEOS_DIR = BASE_DIR / "videos"
AUDIO_DIR = BASE_DIR / "audio"

# Procura automaticamente o ffmpeg
FFMPEG = shutil.which("ffmpeg")

# Caso não encontre, usa o caminho informado no .env
if FFMPEG is None:
    FFMPEG = os.getenv("FFMPEG_PATH")

# Se ainda não encontrou, gera erro
if not FFMPEG:
    raise Exception(
        "FFmpeg não encontrado. Configure FFMPEG_PATH no arquivo .env"
    )


def extract_audio(video_name: str) -> str:
    """
    Extrai o áudio de um vídeo MP4 para WAV (16kHz mono),
    formato ideal para Whisper.
    """

    video_path = VIDEOS_DIR / video_name

    if not video_path.exists():
        raise FileNotFoundError(
            f"Vídeo não encontrado:\n{video_path}"
        )

    AUDIO_DIR.mkdir(exist_ok=True)

    audio_name = Path(video_name).stem + ".wav"

    audio_path = AUDIO_DIR / audio_name

    command = [
        FFMPEG,
        "-y",
        "-i",
        str(video_path),
        "-ar",
        "16000",
        "-ac",
        "1",
        str(audio_path),
    ]

    print("\nExtraindo áudio...\n")

    subprocess.run(command, check=True)

    print("\nÁudio criado com sucesso!\n")

    return str(audio_path)