from fastapi import FastAPI, HTTPException
from app.schemas import NetworkTrafficData, PredictionResponse
from app.ml.model import sentinel_model

app = FastAPI(
    title="SentinelAI: Dynamic Malware & Anomaly Detection API",
    description="API for detecting network intrusions and anomalies using Machine Learning.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """Health check endpoint."""
    return {"status": "SentinelAI API is running."}

@app.post("/predict", response_model=PredictionResponse)
def predict_anomaly(data: NetworkTrafficData):
    """
    Predicts whether a given network traffic profile is Benign or Malicious.
    """
    try:
        # Convert Pydantic model to dictionary
        input_data = data.model_dump()
        
        # Get prediction and probability from our ML model
        prediction, probability = sentinel_model.predict(input_data)
        
        return PredictionResponse(
            prediction=prediction,
            malicious_probability=probability
        )
    except ValueError as e:
        # Handle cases where model is not yet trained
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        # Generic error handler
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
