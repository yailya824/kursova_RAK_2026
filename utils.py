
import pandas as pd

def load_logs(file):
    df = pd.read_csv(file)
    df.columns = [c.lower() for c in df.columns]
    return df
