import pandas as pd
import os

def load_dataset(dataset_name="kaggle_data.txt"):
    file_path = os.path.join("data", dataset_name)
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found")
    return pd.read_csv(file_path)

def preprocess_dataset(df):
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    if not numeric_cols:
        raise ValueError("No numeric column found for anomaly detection")
    
    value_col = numeric_cols[0]  # pick first numeric col (e.g., duration, src_bytes, etc.)
    
    # Always generate a synthetic "time" column
    df_final = pd.DataFrame({
        "time": range(len(df)),     # sequence 0,1,2,3...
        "value": df[value_col]
    })
    
    return df_final, value_col
