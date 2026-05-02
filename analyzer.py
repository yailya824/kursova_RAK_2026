
import pandas as pd
from sklearn.ensemble import IsolationForest

def analyze_logs(df: pd.DataFrame):
    # агрегація
    stats = df.groupby("user").agg(
        requests_count=("user", "count"),
        failed_logins=("status", lambda x: (x == "fail").sum()),
        unique_ips=("ip", "nunique")
    ).reset_index()

    # ML модель
    model = IsolationForest(contamination=0.1, random_state=42)
    features = stats[["requests_count", "failed_logins", "unique_ips"]]
    stats["anomaly"] = model.fit_predict(features)

    anomalies = stats[stats["anomaly"] == -1]

    return stats, anomalies
