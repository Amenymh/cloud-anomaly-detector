import numpy as np
from sklearn.ensemble import IsolationForest
import pandas as pd

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(
            contamination=0.1,  # 10% des données considérées comme anomalies
            random_state=42
        )
        self.is_trained = False
        self.history = []

    def add_metrics(self, metrics: dict):
        """Ajoute une métrique à l'historique"""
        self.history.append([
            metrics["cpu_percent"],
            metrics["ram_percent"],
            metrics["disk_percent"]
        ])

    def train(self):
        """Entraîne le modèle sur l'historique"""
        if len(self.history) < 10:
            return False
        X = np.array(self.history)
        self.model.fit(X)
        self.is_trained = True
        return True

    def predict(self, metrics: dict):
        """Prédit si une métrique est une anomalie"""
        if not self.is_trained:
            return {"anomaly": False, "score": 0, "status": "collecting"}
        
        X = np.array([[
            metrics["cpu_percent"],
            metrics["ram_percent"],
            metrics["disk_percent"]
        ]])
        
        prediction = self.model.predict(X)[0]
        score = self.model.score_samples(X)[0]