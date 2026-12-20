import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.ids import charger_modele, preparer

app = FastAPI(title="NetGuard AI API")
modele, colonnes, encodeurs = charger_modele()


class Requete(BaseModel):
    connexions: list[dict]
    seuil: float = Field(0.5, ge=0, le=1)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(req: Requete):
    df = pd.DataFrame(req.connexions)
    X = preparer(df, colonnes, encodeurs)
    scores = modele.predict_proba(X)[:, 1]
    return {
        "resultats": [
            {
                "score_attaque": round(float(s), 3),
                "decision": "ATTAQUE" if s >= req.seuil else "Normal",
            }
            for s in scores
        ]
    }