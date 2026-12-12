from fastapi.testclient import TestClient

from serving.app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "MedDocParser"
    assert "status" in data


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_upload_valid_image():
    content = b"fake image content"
    files = {"file": ("test_document.jpg", content, "image/jpeg")}

    response = client.post("/documents/upload", files=files)

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "received"
    assert data["filename"] == "test_document.jpg"
    assert data["size_bytes"] == len(content)


def test_upload_unsupported_format():
    content = b"some data"
    files = {"file": ("document.txt", content, "text/plain")}

    response = client.post("/documents/upload", files=files)

    assert response.status_code == 400
    assert "Unsupported file format" in response.json()["detail"]


def test_upload_empty_file():
    files = {"file": ("empty.jpg", b"", "image/jpeg")}

    response = client.post("/documents/upload", files=files)

    assert response.status_code == 400
    assert "Empty file" in response.json()["detail"]


def test_upload_response_schema():
    files = {"file": ("document.pdf", b"test content", "application/pdf")}

    response = client.post("/documents/upload", files=files)

    assert response.status_code == 200

    data = response.json()

    assert set(data.keys()) == {
        "status",
        "filename",
        "size_bytes",
    }
    assert isinstance(data["status"], str)
    assert isinstance(data["filename"], str)
    assert isinstance(data["size_bytes"], int)


def test_upload_missing_file():
    response = client.post("/documents/upload")

    assert response.status_code == 422
