import torch
import numpy as np
import pandas as pd

from ml.load_features import load_features
from ml.autoencoder import AutoEncoder

def main():
    X, meta = load_features()

    model = AutoEncoder(input_dim=X.shape[1])
    model.load_state_dict(torch.load("results/autoencoder.pth"))
    model.eval()

    X_tensor = torch.tensor(X, dtype=torch.float32)

    with torch.no_grad():
        recon = model(X_tensor)
        errors = torch.mean((recon - X_tensor) ** 2, dim=1).numpy()

    threshold = np.percentile(errors, 95)

    results = meta.copy()
    results["reconstruction_error"] = errors
    results["anomaly"] = errors > threshold

    results.to_csv("results/anomaly_scores.csv", index=False)

    print("Anomaly detection completed.")
    print(f"Threshold: {threshold:.4f}")
    print(f"Detected anomalies: {results['anomaly'].sum()}")

if __name__ == "__main__":
    main()
