from app.services.audio_service import extract_audio

arquivo = extract_audio("teste.mp4")

print(arquivo)