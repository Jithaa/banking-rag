from pathlib import Path


def split_into_chunks(text, size=100, overlap=20):
    words = text.split()
    chunks = []
    for start in range(0, len(words), size - overlap):
        chunk = " ".join(words[start : start + size])
        chunks.append(chunk)
    return chunks


if __name__ == "__main__":
    text = Path("data/neft_faq.txt").read_text()
    chunks = split_into_chunks(text)
    print(f"{len(text.split())} words, {len(chunks)} chunks")
    print(chunks[0])
    print("---")
    print(chunks[1])