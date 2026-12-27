import io
import json
from urllib.error import URLError

import pytest
from fastapi.testclient import TestClient
from ai import classify as service

client = TestClient(service.app)

def mock_ollama(monkeypatch, output):
    raw = json.dumps({"response": output}).encode()
    monkeypatch.setattr(
        service, "urlopen",
        lambda *args, **kwargs: io.BytesIO(raw)
    )

@pytest.mark.parametrize("sector", list(service.SECTORS))
def test_valid_sectors(monkeypatch, sector):
    mock_ollama(monkeypatch, json.dumps({"sector": sector}))
    response = client.post("/classify", json={"title": "Research title"})
    assert response.status_code == 200
    assert response.json() == {"sector": sector}

@pytest.mark.parametrize("body", [
    {}, {"title": ""}, {"title": "  "},
    {"title": None}, {"title": 123},
    {"title": "Research", "abstract": 123},
])
def test_invalid_request(body):
    assert client.post("/classify", json=body).status_code == 422

@pytest.mark.parametrize("output", [
    "not json", "[]", "{}",
    '{"sector":"UNCLASSIFIED"}',
    '{"sector":"S99"}',
    '{"sector":123}',
    '{"sector":"S01","extra":true}',
])
def test_invalid_model_output(monkeypatch, output):
    mock_ollama(monkeypatch, output)
    assert client.post("/classify", json={"title":"Research"}).status_code == 502

def test_ollama_unavailable(monkeypatch):
    def unavailable(*args, **kwargs):
        raise URLError("unavailable")
    monkeypatch.setattr(service, "urlopen", unavailable)
    assert client.post("/classify", json={"title":"Research"}).status_code == 503

def test_arabic_abstract(monkeypatch):
    mock_ollama(monkeypatch, '{"sector":"S01"}')
    response = client.post("/classify", json={
        "title": "معالجة المياه",
        "abstract": "دراسة إعادة استخدام المياه"
    })
    assert response.status_code == 200
    assert response.json() == {"sector":"S01"}
