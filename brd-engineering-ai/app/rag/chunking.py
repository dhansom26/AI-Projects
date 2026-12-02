import re

def split_into_chunks(text: str, max_chars: int = 1200,
                      overlap_paragraphs: int = 1) -> list[str]:
    """
    Split a document by paragraphs, packing paragraphs up to max_chars.
    Repeats the last paragraph(s) in the next chunk to preserve context.
    """
    if max_chars < 200:
        raise ValueError("max_chars should be at least 200")

    paragraphs = [
        re.sub(r"\s+", " ", part).strip()
        for part in re.split(r"\n\s*\n", text)
        if part.strip()
    ]

    if not paragraphs:
        return []

    chunks = []
    current = []

    for paragraph in paragraphs:
        candidate = "\n\n".join(current + [paragraph])

        if current and len(candidate) > max_chars:
            chunks.append("\n\n".join(current))

            overlap = current[-overlap_paragraphs:] if overlap_paragraphs > 0 else []
            current = overlap[:]

            # A single paragraph can itself exceed max_chars; retain it as one chunk.
            if len("\n\n".join(current + [paragraph])) > max_chars and current:
                current = [paragraph]
            else:
                current.append(paragraph)
        else:
            current.append(paragraph)

    if current:
        final_chunk = "\n\n".join(current)
        if not chunks or final_chunk != chunks[-1]:
            chunks.append(final_chunk)

    return chunks

def create_chunks(documents: list[dict], max_chars: int = 1200) -> list[dict]:
    """Turn loaded documents into chunks while retaining source metadata."""
    chunk_records = []

    for document in documents:
        chunks = split_into_chunks(document["text"], max_chars=max_chars)
        for index, chunk_text in enumerate(chunks):
            metadata = dict(document["metadata"])
            metadata["chunk_index"] = index
            chunk_records.append({
                "text": chunk_text,
                "metadata": metadata,
            })

    return chunk_records
