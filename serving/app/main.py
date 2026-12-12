import logging
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

from serving.app.config import settings
from serving.app.logging_config import setup_logging

setup_logging()
logger = logging.getLogger("meddoc_parser")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}


@app.get("/")
async def root():
    logger.info("Главная страница сервиса запрошена")
    return {
        "service": settings.app_name,
        "status": "running",
        "environment": settings.app_env,
    }


@app.get("/health")
async def health():
    logger.info("Проверка состояния сервиса")
    return {"status": "ok"}


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        logger.warning(
            "Отклонён файл с неподдерживаемым расширением: %s",
            file.filename,
        )
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format",
        )

    content = await file.read()

    if not content:
        logger.warning(
            "Отклонён пустой файл: %s",
            file.filename,
        )
        raise HTTPException(status_code=400, detail="Empty file")

    logger.info(
        "Файл успешно принят: filename=%s, size_bytes=%d",
        file.filename,
        len(content),
    )

    return {
        "status": "received",
        "filename": file.filename,
        "size_bytes": len(content),
    }
