# NetGuard AI

AI-powered network intrusion detection system (IDS) built with Python, XGBoost, Streamlit and FastAPI.

## Problem

How can malicious network traffic be detected automatically with Machine Learning?
NetGuard AI classifies network connections as **normal** or **attack**, displays alerts in a web app and exposes the model through a REST API.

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
82,332 training and 175,341 test connections, 42 features, 9 attack categories.
The data is not included in this repository. Place `unsw_train.csv` and `unsw_test.csv` in `data/`.
Check the dataset's license and terms of use before reuse.

## Results

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Decision Tree | 0.896 | 0.982 | 0.863 | 0.919 |
| Random Forest | 0.901 | 0.988 | 0.864 | 0.922 |
| XGBoost | 0.902 | 0.988 | 0.866 | 0.923 |

XGBoost performs best, but the three models are close.
When it raises an alert, it is right 99% of the time (very few false alarms).
The main limitation is recall (about 0.87): roughly 13% of attacks are missed.
The dataset is also imbalanced, with rare classes such as Worms and Shellcode.

![Class distribution](results/repartition_classes.png)

## Demo

### Streamlit app

![App screenshot](docs/app_screenshot.png)

The alert threshold can be adjusted in the sidebar: a lower threshold detects more attacks
but raises more false alarms.

Demo video: _link to add_

### REST API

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

### Run the Streamlit app

```bash
streamlit run app/app.py
```

### Run the API

```bash
uvicorn app.api:app --reload
```

### Run with Docker

```bash
docker build -t netguard-ai .
docker run -p 8000:8000 netguard-ai
```

The API is then available at `http://127.0.0.1:8000/docs`.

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

- [x] Binary classification (normal / attack)
- [x] Streamlit app with adjustable threshold
- [x] FastAPI REST API
- [x] Automated tests
- [x] Dockerfile
- [ ] Improve recall (threshold tuning, hyperparameters)
- [ ] Confusion matrix and per-attack-type classification
- [ ] Validation on a second dataset (CIC-IDS2017)

## License

MIT
Demo video: [Watch the demo on YouTube](https://youtu.be/PujkWW_nLdY)