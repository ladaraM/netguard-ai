from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent.parent

st.set_page_config(page_title="NetGuard AI", page_icon="🛡️", layout="wide")


@st.cache_resource
def charger():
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


modele, colonnes, encodeurs = charger()

st.title("🛡️ NetGuard AI")
st.write("Détection d'intrusions réseau par Machine Learning (XGBoost, UNSW-NB15).")

seuil = st.sidebar.slider("Seuil d'alerte", 0.05, 0.95, 0.50, 0.05)
st.sidebar.caption(
    "Plus le seuil est bas, plus on détecte d'attaques, "
    "mais plus il y a de fausses alertes."
)

fichier = st.file_uploader("Chargez un fichier CSV de connexions réseau", type="csv")
if fichier is None:
    exemple = BASE / "app" / "exemple_trafic.csv"
    if exemple.exists():
        st.info("Aucun fichier chargé : utilisation du fichier d'exemple.")
        fichier = exemple

if fichier is not None:
    df = pd.read_csv(fichier)
    X = preparer(df, colonnes, encodeurs)
    score = modele.predict_proba(X)[:, 1]

    resultat = df.copy()
    resultat["score_attaque"] = score.round(3)
    resultat["decision"] = ["ATTAQUE" if s >= seuil else "Normal" for s in score]

    nb_attaques = int((resultat["decision"] == "ATTAQUE").sum())
    c1, c2, c3 = st.columns(3)
    c1.metric("Connexions analysées", len(resultat))
    c2.metric("Alertes", nb_attaques)
    c3.metric("Part d'alertes", f"{nb_attaques / len(resultat):.0%}")

    st.subheader("Alertes détectées")
    alertes = resultat[resultat["decision"] == "ATTAQUE"].sort_values(
        "score_attaque", ascending=False
    )
    colonnes_vue = [c for c in ["proto", "service", "state", "dur", "sbytes",
                                "dbytes", "score_attaque", "decision"]
                    if c in alertes.columns]
    st.dataframe(alertes[colonnes_vue], use_container_width=True)