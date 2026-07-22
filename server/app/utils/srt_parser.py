import re


def read_srt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    blocks = re.split(r"\n\s*\n", content)

    subtitles = []

    for block in blocks:

        lines = block.splitlines()

        if len(lines) < 3:
            continue

        subtitles.append({
            "id": int(lines[0]),
            "time": lines[1],
            "text": "\n".join(lines[2:])
        })

    return subtitles