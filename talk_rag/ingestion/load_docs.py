import json
from pathlib import Path
from llama_index.core import Document

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data"


def load_documents():
    documents = []

    for file_path in DATA_PATH.rglob("*.json"):

        with open(file_path, "r", encoding="utf-8") as f:
            talk = json.load(f)

        if "body" not in talk:
            continue

        body_text = "\n\n".join(talk["body"][3:])

        metadata = {
            "speaker": talk.get("speaker") or "Unknown Speaker",
            "title": talk.get("title") or "Untitled",
            "link": talk.get("link") or "",
            "sorting": talk.get("sorting") or "",
            "source_file": str(file_path),
            "year": None,
            "month": None,
        }

        link = metadata["link"]
        if link:
            try:
                parts = link.split("/")
                metadata["year"] = int(parts[5]) if len(parts) > 5 else None
                metadata["month"] = int(parts[6]) if len(parts) > 6 else None
            except Exception:
                pass

        metadata = {k: v for k, v in metadata.items() if v is not None}

        documents.append(
            Document(text=body_text, metadata=metadata)
        )

    return documents