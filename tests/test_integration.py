from fastapi.testclient import TestClient

from serving.app.main import app


def test_document_upload_integration():
    client = TestClient(app)

    content = b"medical document test content"
    files = {"file": ("medical_document.pdf", content, "application/pdf")}

    response = client.post("/documents/upload", files=files)

    assert response.status_code == 200

    data = response.json()

    assert data == {
        "status": "received",
        "filename": "medical_document.pdf",
        "size_bytes": len(content),
    }
