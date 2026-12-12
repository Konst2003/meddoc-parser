from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI(title="MedDocParser", version="0.1.0")

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}


@app.get("/")
async def root():
    return {"service": "MedDocParser", "status": "running"}


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file format")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")
    return {"status": "received", "filename": file.filename, "size_bytes": len(content)}
