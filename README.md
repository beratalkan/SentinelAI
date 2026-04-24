# 🛡️ SentinelAI: Dynamic Malware & Anomaly Detection System

![SentinelAI Banner](https://img.shields.io/badge/SentinelAI-Cybersecurity-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?logo=scikit-learn&logoColor=white)

Welcome to **SentinelAI**, an advanced machine learning-based intrusion detection system designed to monitor network traffic and classify behaviors as `Benign` or `Malicious`. 

Built with modern software engineering and AI practices, SentinelAI leverages **Scikit-Learn** for robust predictive modeling and **FastAPI** for low-latency, production-ready inference serving.

---

## 🎯 Project Overview

In the modern threat landscape, rule-based security systems often fall short against zero-day attacks and sophisticated polymorphic malware. **SentinelAI** tackles this by utilizing statistical machine learning to detect anomalies based on raw network flow statistics rather than hardcoded signatures.

### Key Features
* **Random Forest / Gradient Boosting Models**: Utilizes state-of-the-art ensemble learning methods for high-accuracy tabular data classification.
* **Robust Data Preprocessing**: Incorporates automated feature scaling and handling of network packet metrics.
* **High-Performance API Layer**: Served via FastAPI, providing asynchronous capabilities and interactive OpenAPI (Swagger) documentation out-of-the-box.
* **Modular Architecture**: Clean, scalable separation of concerns (API, ML pipelines, Schemas).

---

## 🏗️ Architecture & Project Structure

The project is structured following industry standards for ML deployment:

```text
SentinelAI/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI application entry point
│   ├── schemas.py         # Pydantic data validation models
│   └── ml/
│       ├── __init__.py
│       └── model.py       # ML Model inference class and preprocessing logic
├── data/                  # Directory for raw and processed datasets
├── models/                # Saved artifacts (Random Forest .pkl, Scaler .pkl)
├── train.py               # ML training pipeline script
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

---

## 🔬 Machine Learning Pipeline

### 1. Dataset
SentinelAI is designed to work with structured Network Intrusion datasets (e.g., NSL-KDD, CICIDS2017). The features include connection duration, byte transfer rates, flag error rates, and connection frequencies.

### 2. Preprocessing & Scaling
* **Feature Scaling:** Network metrics have varying scales (e.g., `src_bytes` vs `serror_rate`). We use `StandardScaler` to normalize features (zero mean, unit variance) to improve model convergence and stability.
* **Train/Test Split:** Standard 80/20 stratified splits ensure the model is evaluated on unseen data, preventing data leakage.

### 3. Training & Evaluation
We utilize the **Random Forest Classifier** due to its inherent resistance to overfitting and robust performance on multi-dimensional tabular datasets. The training pipeline logs Accuracy, Precision, Recall, and F1-Scores.

---

## 🚀 Getting Started

### Prerequisites
* Python 3.9+
* pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/SentinelAI.git
   cd SentinelAI
   ```

2. **Create a virtual environment (Recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate  
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

1. **Train the Model**
   Before running the API, you must train the model and generate the `.pkl` artifacts.
   ```bash
   python train.py
   ```
   *Note: This will output model metrics to your terminal and save `random_forest_model.pkl` and `scaler.pkl` in the `models/` directory.*

2. **Start the API Server**
   ```bash
   uvicorn app.main:app --reload
   ```
   The API will now be running at `http://127.0.0.1:8000`.

---

## 📡 API Testing & Usage

FastAPI automatically generates an interactive documentation page. You can access it by navigating to `http://127.0.0.1:8000/docs` in your browser.

Alternatively, you can test the `/predict` endpoint using `curl`:

### Example Request (Benign Traffic)
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "duration": 0.5,
  "src_bytes": 450,
  "dst_bytes": 2100,
  "wrong_fragment": 0,
  "urgent": 0,
  "count": 4,
  "srv_count": 5,
  "serror_rate": 0.0,
  "rerror_rate": 0.0,
  "same_srv_rate": 1.0,
  "diff_srv_rate": 0.0
}'
```

### Example Response
```json
{
  "prediction": "Benign",
  "malicious_probability": 0.024
}
```

### Example Request (Malicious Traffic - e.g., DoS Attack)
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "duration": 5.2,
  "src_bytes": 10500,
  "dst_bytes": 100,
  "wrong_fragment": 1,
  "urgent": 0,
  "count": 250,
  "srv_count": 250,
  "serror_rate": 0.95,
  "rerror_rate": 0.8,
  "same_srv_rate": 0.05,
  "diff_srv_rate": 0.9
}'
```

### Example Response
```json
{
  "prediction": "Malicious",
  "malicious_probability": 0.985
}
```

---

## 👨‍💻 Author

**Your Name**  
*Computer Engineering Student & Cybersecurity Enthusiast*
* [LinkedIn](https://linkedin.com/in/yourprofile)
* [GitHub](https://github.com/yourusername)

> *"In the era of dynamic threats, adaptive defenses are not optional; they are essential."*

---
