import torch
from torch.utils.data import DataLoader, TensorDataset
from torch.optim import Adam
from torch.nn import MSELoss

from ml.load_features import load_features
from ml.autoencoder import AutoEncoder

def main():
    X, _ = load_features()

    X_tensor = torch.tensor(X, dtype=torch.float32)
    dataset = TensorDataset(X_tensor)
    loader = DataLoader(dataset, batch_size=32, shuffle=True)

    model = AutoEncoder(input_dim=X.shape[1])
    optimizer = Adam(model.parameters(), lr=1e-3)
    criterion = MSELoss()

    epochs = 50
    for epoch in range(epochs):
        total_loss = 0.0
        for (x,) in loader:
            optimizer.zero_grad()
            recon = model(x)
            loss = criterion(recon, x)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

        print(f"Epoch {epoch+1}/{epochs} | Loss: {total_loss:.4f}")

    torch.save(model.state_dict(), "results/autoencoder.pth")
    print("Autoencoder trained and saved.")

if __name__ == "__main__":
    main()
