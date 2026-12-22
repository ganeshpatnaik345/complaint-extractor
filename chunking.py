from pathlib import Path


def load_chunks(folder: str = "docs") -> list[dict]:
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        heading = ""
        n = 0
        for block in text.split("\n\n"):
            block = block.strip()
            if not block:
                continue
            if block.startswith("#"):
                heading = block.lstrip("# ").strip()
                continue
            n += 1
            chunks.append({
                "id": f"{path.stem}-{n}",
                "source": path.name,
                "heading": heading,
                "text": block,
            })
    return chunks


if __name__ == "__main__":
    for chunk in load_chunks():
        print(
            chunk["id"],
            "|",
            chunk["heading"],
            "|",
            chunk["text"][:60],
        )
