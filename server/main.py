from app.services.audio_service import extract_audio
from app.services.transcription_service import transcribe_audio
from app.services.subtitle_service import translate_srt


VIDEO = "aula01.mp4"


def main():

    print("=" * 60)
    print("INDUSTRIAL TRANSLATOR AI")
    print("=" * 60)

    print("\n1. Extraindo áudio...")
    extract_audio(VIDEO)

    print("\n2. Gerando legendas...")
    transcribe_audio("aula01.wav")

    print("\n3. Traduzindo...")
    translate_srt("aula01.srt")

    print("\nProcesso concluído.")


if __name__ == "__main__":
    main()