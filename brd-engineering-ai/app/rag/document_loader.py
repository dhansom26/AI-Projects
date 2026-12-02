from pathlib import Path
import csv

#knowledge base contains different file types: Markdown, TXT, CSV

SUPPORTED_EXTENSIONS = {".md", ".txt", ".csv"}

def _read_csv_as_text(path: Path) -> str:
    """Convert CSV rows into readable key: value text for embedding."""
    lines = []
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row_number, row in enumerate(reader, start=1):
            parts = [f"{key}: {value}" for key, value in row.items() if value]
            lines.append(f"Record {row_number}\n" + "\n".join(parts))
    return "\n\n".join(lines)

def load_documents(knowledge_base_dir: str = "knowledge_base") -> list[dict]:
    """
    Load Markdown, TXT and CSV files.
    Each returned item has text and metadata.
    """
    root = Path(knowledge_base_dir)
    if not root.exists():
        raise FileNotFoundError(
            f"Knowledge-base folder not found: {root.resolve()}"
        )

    documents = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        if path.suffix.lower() == ".csv":
            content = _read_csv_as_text(path)
        else:
            content = path.read_text(encoding="utf-8")

        content = content.strip()
        if not content:
            continue

        relative_path = path.relative_to(root).as_posix()
        source_type = path.parent.name

        documents.append({
            "text": content,
            "metadata": {
                "source_file": relative_path,
                "source_type": source_type,
                "file_name": path.name,
            }
        })

    if not documents:
        raise ValueError(f"No supported documents found under {root.resolve()}")

    return documents
