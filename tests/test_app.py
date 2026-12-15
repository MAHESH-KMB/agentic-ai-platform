from fastapi.testclient import TestClient
from app import main
from app.tools import summarize_numbers
import pytest

def test_statistics():
    assert summarize_numbers([10,20,30]) == {"count":3,"sum":60,"mean":20,"median":20,"min":10,"max":30}

def test_invalid_statistics():
    with pytest.raises(ValueError):
        summarize_numbers([])

def test_health():
    assert TestClient(main.app).get("/health").json() == {"status":"ok"}

def test_missing_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert TestClient(main.app).post("/run",json={"request":"data report"}).status_code == 503

def test_workflow(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY","test-only")
    monkeypatch.setattr(main,"generate",lambda instructions,prompt:"Mock response")
    response=TestClient(main.app).post("/run",json={"request":"data report","values":[1,2,3]})
    assert response.status_code == 200
    assert response.json()["statistics"]["mean"] == 2
    assert response.json()["route"] == "analytics"
