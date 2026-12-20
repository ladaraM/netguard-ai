from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)
EXEMPLE = Path(__file__).resolve().parent.parent / "app" / "exemple_trafic.csv"


def test_health():
    reponse = client.get("/health")
    assert reponse.status_code == 200
    assert reponse.json() == {"status": "ok"}


def test_predict():
    df = pd.read_csv(EXEMPLE).head(3)
    reponse = client.post("/predict", json={"connexions": df.to_dict(orient="records")})
    assert reponse.status_code == 200
    resultats = reponse.json()["resultats"]
    assert len(resultats) == 3
    for r in resultats:
        assert 0 <= r["score_attaque"] <= 1
        assert r["decision"] in ("ATTAQUE", "Normal")