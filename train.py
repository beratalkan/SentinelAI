"""
SentinelAI Model Training Script

This script simulates the training of a Random Forest Classifier on a network intrusion dataset 
(like NSL-KDD or a synthetic equivalent).
It covers:
1. Data Generation / Loading (Synthetic for demonstration)
2. Data Preprocessing (Splitting)
3. Feature Scaling
4. Model Training
5. Model Evaluation
6. Saving the Model and Scaler artifacts
"""

import os
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score

# Configuration
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "random_forest_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")
RANDOM_STATE = 42

def generate_synthetic_data(num_samples=1000):
    """
    Generates synthetic network traffic data for demonstration purposes.
    In a real-world scenario, you would load a dataset like NSL-KDD using pd.read_csv().
    """
    print("Generating synthetic dataset...")
    np.random.seed(RANDOM_STATE)
    
    # Benign data characteristics
    benign_data = {
        'duration': np.random.exponential(scale=2.0, size=num_samples // 2),
        'src_bytes': np.random.normal(loc=500, scale=100, size=num_samples // 2),
        'dst_bytes': np.random.normal(loc=2000, scale=500, size=num_samples // 2),
        'wrong_fragment': np.zeros(num_samples // 2),
        'urgent': np.zeros(num_samples // 2),
        'count': np.random.poisson(lam=5, size=num_samples // 2),
        'srv_count': np.random.poisson(lam=5, size=num_samples // 2),
        'serror_rate': np.random.uniform(0, 0.1, size=num_samples // 2),
        'rerror_rate': np.random.uniform(0, 0.1, size=num_samples // 2),
        'same_srv_rate': np.random.uniform(0.9, 1.0, size=num_samples // 2),
        'diff_srv_rate': np.random.uniform(0, 0.1, size=num_samples // 2),
        'label': np.zeros(num_samples // 2) # 0 = Benign
    }
    
    # Malicious data characteristics
    malicious_data = {
        'duration': np.random.exponential(scale=10.0, size=num_samples // 2),
        'src_bytes': np.random.normal(loc=5000, scale=2000, size=num_samples // 2),
        'dst_bytes': np.random.normal(loc=500, scale=200, size=num_samples // 2),
        'wrong_fragment': np.random.poisson(lam=0.5, size=num_samples // 2),
        'urgent': np.random.poisson(lam=0.1, size=num_samples // 2),
        'count': np.random.poisson(lam=150, size=num_samples // 2), # High connection count (e.g., DoS)
        'srv_count': np.random.poisson(lam=150, size=num_samples // 2),
        'serror_rate': np.random.uniform(0.8, 1.0, size=num_samples // 2),
        'rerror_rate': np.random.uniform(0.5, 1.0, size=num_samples // 2),
        'same_srv_rate': np.random.uniform(0, 0.2, size=num_samples // 2),
        'diff_srv_rate': np.random.uniform(0.8, 1.0, size=num_samples // 2),
        'label': np.ones(num_samples // 2) # 1 = Malicious
    }
    
    df_benign = pd.DataFrame(benign_data)
    df_malicious = pd.DataFrame(malicious_data)
    
    df = pd.concat([df_benign, df_malicious], ignore_index=True)
    
    # Ensure no negative bytes
    df['src_bytes'] = df['src_bytes'].clip(lower=0)
    df['dst_bytes'] = df['dst_bytes'].clip(lower=0)
    
    # Shuffle dataset
    df = df.sample(frac=1, random_state=RANDOM_STATE).reset_index(drop=True)
    return df

def main():
    print("=== SentinelAI Model Training Pipeline ===")
    
    # 1. Load Data
    df = generate_synthetic_data(num_samples=2000)
    
    X = df.drop('label', axis=1)
    y = df['label']
    
    # 2. Preprocessing: Train-Test Split
    print("\nSplitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)
    
    # 3. Feature Scaling
    # Machine learning algorithms perform better when numerical features are scaled to a standard range
    print("Applying StandardScaler to features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 4. Model Training
    print("\nTraining Random Forest Classifier...")
    # Random Forest is highly effective for tabular data and less prone to overfitting
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=RANDOM_STATE, n_jobs=-1)
    model.fit(X_train_scaled, y_train)
    
    # 5. Model Evaluation
    print("\nEvaluating model on test data...")
    y_pred = model.predict(X_test_scaled)
    
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {accuracy:.4f}\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["Benign", "Malicious"]))
    
    # 6. Save Model and Scaler
    print("\nSaving model artifacts...")
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    
    print(f"Model saved to: {MODEL_PATH}")
    print(f"Scaler saved to: {SCALER_PATH}")
    print("\nPipeline execution completed successfully.")

if __name__ == "__main__":
    main()
