# MedDocParser

Сервис обработки медицинских документов.

## Установка
pip install -r requirements.txt

## Запуск
uvicorn serving.app.main:app --reload

## API
- GET /health
- POST /documents/upload
