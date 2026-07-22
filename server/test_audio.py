from app.services.audio_service import extract_audio

print("=" * 50)
print("Iniciando extração de áudio...")
print("=" * 50)

arquivo = extract_audio("aula01.mp4")

print("=" * 50)
print("Áudio extraído com sucesso!")
print(f"Arquivo gerado: {arquivo}")
print("=" * 50)