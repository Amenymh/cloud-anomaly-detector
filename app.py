from fastapi import FastAPI
from collector import collect_metrics
from detector import AnomalyDetector
import time

app = FastAPI(title="Cloud Anomaly Detector API")
detector = AnomalyDetector()

@app.get("/")
def root():
    return {"message": "Cloud Anomaly Detector API is running"}

@app.get("/metrics")
def get_metrics():
    """Retourne les métriques système actuelles"""
    metrics = collect_metrics()
    detector.add_metrics(metrics)
    detector.train()
    prediction = detector.predict(metrics)
    
    return {
        "metrics": metrics,
        "prediction": prediction
    }

@app.get("/history")
def get_history():
    """Retourne l'historique des métriques"""
    return {
        "count": len(detector.history),
        "is_trained": detector.is_trained
    }

@app.get("/health")
def health():
    return {"status": "healthy"}