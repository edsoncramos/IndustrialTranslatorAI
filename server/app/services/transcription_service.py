import subprocess
import os


def transcribe_audio(audio_file):

    audio_path = os.path.join("audio", audio_file)

    comando = [
        "venv/Scripts/whisper.exe",
        audio_path,
        "--model", "base",
        "--language", "Chinese",
        "--output_dir", "subtitles"
    ]

    print("=" * 60)
    print("Iniciando transcrição...")
    print("=" * 60)

    subprocess.run(comando, check=True)

    print("=" * 60)
    print("Transcrição concluída!")
    print("=" * 60)

    return os.path.join(
        "subtitles",
        audio_file.replace(".wav", ".srt")
    )