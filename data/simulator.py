import pandas as pd

def load_txt_data(file_path="data/kaggle_data.txt", sep=","):
    """Load Kaggle dataset from TXT file"""
    df = pd.read_csv(file_path, sep=sep)
    return df
