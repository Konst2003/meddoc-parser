from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

from serving.app.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}


@app.get("/")
async def root():
    return {
        "service": settings.app_name,
        "status": "running",
        "environment": settings.app_env,
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format",
        )

    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")

    return {
        "status": "received",
        "filename": file.filename,
        "size_bytes": len(content),
    }
