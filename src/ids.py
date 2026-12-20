from pathlib import Path

import joblib

BASE = Path(__file__).resolve().parent.parent


def charger_modele():
    modele = joblib.load(BASE / "models" / "xgboost_ids.joblib")
    colonnes = joblib.load(BASE / "models" / "colonnes.joblib")
    encodeurs = joblib.load(BASE / "models" / "encodeurs.joblib")
    return modele, colonnes, encodeurs


def preparer(df, colonnes, encodeurs):
    X = df.reindex(columns=colonnes).copy()
    for col, enc in encodeurs.items():
        table = {v: i for i, v in enumerate(enc.classes_)}
        X[col] = X[col].map(table).fillna(-1).astype(int)
    return X