import pandas as pd
import numpy as np

def detect_anomalies_zscore(df, thresh=3):
    df = df.copy()
    mean_val = df['value'].mean()
    std_val = df['value'].std()
    df['z_score'] = (df['value'] - mean_val) / std_val
    df['anomaly'] = df['z_score'].abs() > thresh
    return df
