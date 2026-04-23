import pandas as pd

def load_flight_data(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()
    print("Dataset Loaded:", df.shape)
    return df