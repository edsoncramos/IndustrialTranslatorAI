def write_srt(subtitles, output_file):

    with open(output_file, "w", encoding="utf-8") as f:

        for subtitle in subtitles:

            f.write(f"{subtitle['id']}\n")
            f.write(f"{subtitle['time']}\n")
            f.write(f"{subtitle['text']}\n\n")

    print(f"Arquivo salvo em: {output_file}")