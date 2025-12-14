
import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess(df):
    df = df.copy()
    df = pd.get_dummies(df, drop_first=True)
    return df
