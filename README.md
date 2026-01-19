# Security Analytics Platform with SQL and Deep Learning

This project implements a security analytics platform that combines relational
databases (SQL) with deep learning to detect anomalous user behavior. The system
follows a realistic SIEM/UEBA-style architecture, where raw security logs are
stored in a database, transformed into behavioral features using SQL, and
analyzed using unsupervised deep learning models.

The project emphasizes interpretability, reproducibility, and realistic security
assumptions.

---

## Problem Description

Modern security monitoring systems generate large volumes of authentication and
access logs. Detecting malicious behavior within these logs is challenging due
to the lack of labeled attack data and the variability of legitimate user
behavior.

This project addresses the problem by modeling **user behavior over time** and
detecting deviations from normal patterns using an unsupervised learning
approach.

---

## System Architecture

The platform follows a hybrid architecture:

User Events
↓
SQL Database (Logs)
↓
SQL Feature Engineering
↓
Deep Learning (Autoencoder)
↓
Anomaly Scores & Alerts


This architecture reflects how modern security analytics and SIEM platforms
operate in practice.

---

## Database Design

The system uses a relational SQLite database with the following core tables:

- **users**: user identities and metadata
- **devices**: devices and IP addresses associated with users
- **auth_logs**: authentication events with timestamps and outcomes

Each authentication event represents a concrete interaction between a user and
the system.

---

## Feature Engineering with SQL

User behavior is aggregated using SQL queries over fixed time windows (hourly).
For each user and time window, the following features are computed:

- Total number of events
- Number of failed logins
- Number of successful logins
- Number of distinct devices used
- Failure ratio (failed / total attempts)

These features provide an interpretable summary of user behavior suitable for
machine learning.

---

## Deep Learning Methodology

### Model
- Fully connected autoencoder
- Encoder learns a compact representation of normal user behavior
- Decoder reconstructs the original feature vector

### Training
- Unsupervised learning (no attack labels required)
- Loss function: Mean Squared Error (reconstruction loss)
- Optimizer: Adam
- The model is trained to reconstruct normal behavior patterns

### Anomaly Detection
- Reconstruction error is computed for each user-time window
- A percentile-based threshold (95th percentile) is used
- Samples exceeding the threshold are flagged as anomalous

---

## Experimental Results

- The autoencoder converges smoothly, indicating stable learning of behavioral
  patterns
- A small number of anomalies are detected, corresponding to users with:
  - multiple consecutive failed logins
  - abnormal access times
  - high failure ratios

This behavior aligns with realistic security expectations, where only a limited
subset of user activity should trigger alerts.

---

## Conclusions

This project demonstrates how SQL and deep learning can be effectively combined
to build a practical security analytics system. By leveraging SQL for feature
engineering and an autoencoder for anomaly detection, the platform identifies
suspicious user behavior without requiring labeled attack data.

The results show that behavioral modeling provides a strong foundation for
security monitoring and can serve as a baseline for more advanced systems,
including temporal models and multivariate anomaly detection.




---

## Reproducibility

To reproduce the full pipeline:

```bash
python data/init_db.py
python ml/extract_features.py
python -m ml.train_autoencoder
python -m ml.detect_anomalies

Technologies Used

SQL (SQLite)

Python

Pandas

PyTorch

Scikit-learn

Unsupervised Deep Learning

Security Analytics / UEBA

Author

Carlos Navarro
M.Sc. Artificial Intelligence
Polytechnic University of Madrid

