from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, HTTPException, UploadFile

from rag_knowledge_assistant.services.ingestion_service import ingest_document

router = APIRouter()

UPLOAD_DIR = Path("src/uploads")
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt", ".md"}


@router.post("/documents/upload")
async def upload_document(file: UploadFile):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=500,
            detail="Unsupported file format. Supported formats: PDF, DOCX, TXT, MD.",
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    filename = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / filename

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty.",
            )

        file_path.write_bytes(content)

        ingestion_result = ingest_document(str(file_path))

        return {
            "message": "Document uploaded and ingested successfully.",
            "original_filename": file.filename,
            **ingestion_result,
        }

    except ValueError as exc:
        file_path.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except Exception as exc:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=500,
            detail="Document upload or ingestion failed.",
        ) from exc

    finally:
        await file.close()
