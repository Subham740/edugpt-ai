from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.document_loader import extract_text
from app.services.rag import store

router = APIRouter(tags=["ingest"])


@router.post("/ingest")
async def ingest(file: UploadFile = File(...)) -> dict:
    content = await file.read()
    filename = file.filename or "document"
    try:
        text = extract_text(filename, content)
    except ValueError as exc:
        raise HTTPException(status_code=415, detail=str(exc)) from exc
    if not text.strip():
        raise HTTPException(status_code=422, detail="No searchable text could be extracted from this document.")
    document_id = store.add_document(filename, text)
    return {"document_id": document_id, "filename": filename, "offline_indexed": True}
