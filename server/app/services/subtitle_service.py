import time

from app.utils.srt_parser import read_srt
from app.utils.srt_writer import write_srt
from app.services.ollama_service import translate_batch


BATCH_SIZE = 20


def translate_srt(file_path):

    inicio_tempo = time.time()

    subtitles = read_srt(file_path)

    total = len(subtitles)

    total_lotes = (total + BATCH_SIZE - 1) // BATCH_SIZE

    print("=" * 70)
    print(f"Total de legendas : {total}")
    print(f"Tamanho do lote   : {BATCH_SIZE}")
    print(f"Total de lotes    : {total_lotes}")
    print("=" * 70)

    for lote, inicio in enumerate(range(0, total, BATCH_SIZE), start=1):

        fim = min(inicio + BATCH_SIZE, total)

        bloco = subtitles[inicio:fim]

        textos = [item["text"] for item in bloco]

        progresso = int((fim / total) * 100)

        print()
        print("=" * 70)
        print(f"Lote {lote}/{total_lotes}")
        print(f"Legendas {inicio+1} até {fim}")
        print(f"Progresso: {progresso}%")
        print("=" * 70)

        traducoes = translate_batch(textos)

        # Segurança caso o modelo responda menos linhas
        if len(traducoes) != len(bloco):

            print("\nATENÇÃO")
            print(f"Esperado : {len(bloco)}")
            print(f"Recebido : {len(traducoes)}")
            print("Completando automaticamente...\n")

            while len(traducoes) < len(bloco):
                indice = len(traducoes)
                traducoes.append(bloco[indice]["text"])

            traducoes = traducoes[:len(bloco)]

        for legenda, traducao in zip(bloco, traducoes):

            original = legenda["text"]

            print("-" * 60)
            print("Original:")
            print(original)
            print()

            print("Tradução:")
            print(traducao)

            legenda["text"] = traducao

    output_file = "output/aula01_pt.srt"

    print()
    print("=" * 70)
    print("Salvando arquivo...")
    print("=" * 70)

    write_srt(subtitles, output_file)

    tempo_total = time.time() - inicio_tempo

    print()
    print("=" * 70)
    print("TRADUÇÃO CONCLUÍDA")
    print("=" * 70)
    print(f"Arquivo : {output_file}")
    print(f"Tempo   : {tempo_total:.1f} segundos")
    print("=" * 70)

    return output_file