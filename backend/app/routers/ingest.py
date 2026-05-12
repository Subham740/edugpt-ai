from io import BytesIO

from fastapi import APIRouter, File, HTTPException, UploadFile
from pypdf import PdfReader

from app.services.rag import store

router = APIRouter(tags=["ingest"])


@router.post("/ingest")
async def ingest(file: UploadFile = File(...)) -> dict:
    content = await file.read()
    filename = file.filename or "document"
    if filename.lower().endswith(".pdf"):
        reader = PdfReader(BytesIO(content))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise HTTPException(status_code=415, detail="Upload a PDF or UTF-8 text/markdown file.") from exc
    if not text.strip():
        raise HTTPException(status_code=422, detail="No searchable text could be extracted from this document.")
    document_id = store.add_document(filename, text)
    return {"document_id": document_id, "filename": filename, "offline_indexed": True}
