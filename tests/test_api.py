from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_summary():
    response = client.post("/summaries", json={"text": "This is a long test sentence for summarization"})
    assert response.status_code == 201
