from pathlib import Path

import pymupdf
from docx import Document

SUPPORTED_EXTESIONS = {".pdf", ".txt", ".docx", ".md"}


def load_document(file_path: str) -> list[dict]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() not in SUPPORTED_EXTESIONS:
        raise ValueError(f"Unsupported file format: {path.suffix}")

    if path.suffix.lower() == ".pdf":
        return load_pdf(path)

    if path.suffix.lower() == ".docx":
        return load_docx(path)

    return load_text(path)


def load_pdf(path: Path) -> list[dict]:
    documents = []

    with pymupdf.open(path) as pdf:
        for page_number in range(pdf.page_count):
            page = pdf.load_page(page_number)
            raw_text = page.get_text("text")
            text = raw_text if isinstance(raw_text, str) else str(raw_text)

            if text.strip():
                documents.append(
                    {
                        "text": text,
                        "metadata": {"source": path.name, "page": page_number + 1},
                    }
                )

    return documents


def load_docx(path: Path) -> list[dict]:
    document = Document(str(path))

    text = "\n".join(
        paragraph.text for paragraph in document.paragraphs if paragraph.text.strip()
    )

    return [
        {
            "text": text,
            "metadata": {
                "source": path.name,
            },
        }
    ]


def load_text(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")

    return [
        {
            "text": text,
            "metadata": {
                "source": path.name,
            },
        }
    ]
