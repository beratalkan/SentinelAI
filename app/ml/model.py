import joblib
import os
import pandas as pd
from typing import Dict, Any, Tuple

# Path to the saved model and scaler
MODEL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "models")
MODEL_PATH = os.path.join(MODEL_DIR, "random_forest_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")

class SentinelModel:
    def __init__(self):
        self.model = None
        self.scaler = None
        self._load_model()

    def _load_model(self):
        """Loads the pre-trained model and scaler from disk."""
        if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
            self.model = joblib.load(MODEL_PATH)
            self.scaler = joblib.load(SCALER_PATH)
        else:
            print("Warning: Model or Scaler not found. Please run train.py first.")
            # We don't raise an exception immediately to allow the FastAPI app to start,
            # but inference will fail until the model is trained.

    def preprocess(self, data: Dict[str, Any]) -> pd.DataFrame:
        """Preprocesses the incoming API data."""
        # Convert the dictionary to a pandas DataFrame
        df = pd.DataFrame([data])
        
        # Scale features using the loaded scaler
        if self.scaler is not None:
            scaled_features = self.scaler.transform(df)
            return scaled_features
        else:
            raise ValueError("Scaler is not loaded.")

    def predict(self, data: Dict[str, Any]) -> Tuple[str, float]:
        """Predicts whether the network traffic is malicious or benign."""
        if self.model is None:
            raise ValueError("Model is not loaded. Please train the model.")

        processed_data = self.preprocess(data)
        
        # Predict probability
        probabilities = self.model.predict_proba(processed_data)[0]
        
        # Assuming class 0 is Benign and class 1 is Malicious
        malicious_prob = probabilities[1]
        
        # Determine prediction based on a 0.5 threshold
        prediction_label = "Malicious" if malicious_prob >= 0.5 else "Benign"
        
        return prediction_label, float(malicious_prob)

sentinel_model = SentinelModel()
