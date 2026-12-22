<div align="center">

# 🛡️ NetGuard AI

**AI-powered network intrusion detection system**

![Python](https://img.shields.io/badge/python-3-blue)
![XGBoost](https://img.shields.io/badge/model-XGBoost-orange)
![Streamlit](https://img.shields.io/badge/app-Streamlit-ff4b4b)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688)
![License](https://img.shields.io/badge/license-MIT-green)

[🎥 Demo video](https://youtu.be/PujkWW_nLdY) · [📊 Results](#results) · [🚀 Installation](#installation)

![App screenshot](docs/app_screenshot.png)

</div>

---

## Contents

1. [Problem](#problem)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Dataset](#dataset)
5. [Results](#results)
6. [REST API](#rest-api)
7. [Installation](#installation)
8. [Tests](#tests)
9. [Project structure](#project-structure)
10. [Limitations and next steps](#limitations-and-next-steps)
11. [Author](#author)

## Problem

How can malicious network traffic be detected automatically with Machine Learning?
NetGuard AI classifies network connections as **normal** or **attack**, displays alerts in a web app
and exposes the model through a REST API.

## Features

- Supervised detection of attacks with XGBoost
- Comparison of three models: Decision Tree, Random Forest, XGBoost
- Streamlit web app with an adjustable alert threshold
- Attack score between 0 and 1 for each connection
- FastAPI REST API with interactive documentation
- Automated tests with pytest
- Dockerfile for the API

## Architecture

```
CSV of network connections
        |
        v
Preprocessing (encoding of proto / service / state)
        |
        v
XGBoost model  -->  attack score (0 to 1)
        |
        +--> Streamlit app (alerts, adjustable threshold)
        +--> FastAPI REST API (/predict)
```

## Dataset

[UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset):
175,341 training and 82,332 test connections, 42 features, 9 attack categories.
The data is not included in this repository. Place `unsw_train.csv` and `unsw_test.csv` in `data/`.
Check the dataset's license and terms of use before reuse.

The dataset is imbalanced: Normal and Generic dominate, while Worms, Shellcode, Backdoor and Analysis are rare.

![Class distribution](results/repartition_classes.png)

## Results

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Decision Tree | 0.865 | 0.825 | 0.957 | 0.886 |
| Random Forest | 0.873 | 0.820 | 0.985 | 0.895 |
| XGBoost | 0.872 | 0.821 | 0.981 | 0.894 |

The three models perform almost identically (F1 between 0.886 and 0.895). Random Forest is
marginally ahead; XGBoost is used in the app and the API.

On the official UNSW-NB15 test set (82,332 connections), at the default threshold of 0.5,
XGBoost detects 98% of attacks (recall 0.98), but about 26% of normal connections are flagged
by mistake (precision 0.82).

![Confusion matrix](results/matrice_confusion.png)

The precision/recall curve shows that raising the alert threshold to about 0.9 balances
both metrics (about 0.92 each), at the cost of a few more missed attacks.

![Precision and recall vs threshold](results/precision_recall_seuil.png)

The model relies mostly on one feature, `sttl` (the source time-to-live).

![Feature importance](results/importance_variables.png)

## Demo

[Watch the demo on YouTube](https://youtu.be/PujkWW_nLdY)

The alert threshold can be adjusted in the sidebar: a lower threshold detects more attacks
but raises more false alarms.

## REST API

Interactive documentation is available at `http://127.0.0.1:8000/docs`.

| Endpoint | Description |
|---|---|
| `GET /health` | Service status |
| `POST /predict` | Returns an attack score and a decision for each connection |

Example request body:

```json
{
  "connexions": [{ "proto": "tcp", "service": "http", "state": "FIN", "dur": 0.5, "sbytes": 400 }],
  "seuil": 0.5
}
```

Missing features are filled with empty values, so for reliable results send all the dataset columns
(see `app/exemple_trafic.csv` for a full example).

## Installation

```bash
git clone https://github.com/ladaraM/netguard-ai.git
cd netguard-ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements-dev.txt
```

Run the Streamlit app:

```bash
streamlit run app/app.py
```

Run the API:

```bash
uvicorn app.api:app --reload
```

Run with Docker (the Dockerfile has not been tested on my machine yet):

```bash
docker build -t netguard-ai .
docker run -p 8000:8000 netguard-ai
```

## Tests

```bash
python -m pytest
```

## Project structure

- `notebooks/`: data exploration and model training
- `src/`: shared code (model loading, preprocessing)
- `app/`: Streamlit application and FastAPI API
- `models/`: trained model and encoders
- `tests/`: automated tests
- `results/`: metrics and charts
- `docs/`: screenshots

## Limitations and next steps

The model depends heavily on `sttl`, which partly reflects how the dataset was generated,
so results may not transfer to real network traffic.

- [x] Binary classification (normal / attack)
- [x] Comparison of three models
- [x] Streamlit app with adjustable threshold
- [x] FastAPI REST API
- [x] Automated tests
- [x] Dockerfile
- [ ] Classification by attack type (9 classes)
- [ ] Test the Docker build
- [ ] Validation on a second dataset (CIC-IDS2017)
- [ ] Live packet capture

## Author

**Ndeye ladara Sembene**, Computer Science student (Bachelor), specialized in networks and artificial intelligence.
GitHub: [ladaraM](https://github.com/ladaraM)

## Ethical use

This tool is for educational purposes. It must only be used on networks you are authorized to monitor.

## License

MIT
