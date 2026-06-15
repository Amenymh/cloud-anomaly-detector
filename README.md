# Cloud Anomaly Detector

Système de monitoring d'infrastructure cloud avec détection d'anomalies par ML.

## Architecture
- **Collector** : Collecte métriques système (CPU, RAM, Disk) via psutil
- **Detector** : Détection d'anomalies avec Isolation Forest (Scikit-learn)
- **API** : FastAPI expose les données en temps réel
- **Dashboard** : Streamlit visualise les métriques et anomalies
- **CI/CD** : GitHub Actions pipeline automatique

## Lancer le projet

```bash
docker-compose up --build
```

## Accès
- API : http://localhost:8000/docs
- Dashboard : http://localhost:8501

## Stack technique
- Python 3.11
- Scikit-learn (Isolation Forest)
- FastAPI + Uvicorn
- Streamlit + Plotly
- Docker + Docker Compose
- GitHub Actions