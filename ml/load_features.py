import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_features():
    df = pd.read_csv("results/user_features.csv")

    # Guardamos columnas informativas
    meta = df[["user_id", "time_window"]]

    # Features numéricas
    X = df.drop(columns=["user_id", "time_window"])

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, meta
