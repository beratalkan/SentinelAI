from pydantic import BaseModel, Field

class NetworkTrafficData(BaseModel):
    duration: float = Field(..., description="Length of the connection")
    src_bytes: int = Field(..., description="Number of data bytes sent from source to destination")
    dst_bytes: int = Field(..., description="Number of data bytes sent from destination to source")
    wrong_fragment: int = Field(..., description="Number of wrong fragments")
    urgent: int = Field(..., description="Number of urgent packets")
    count: int = Field(..., description="Number of connections to the same host as the current connection in the past two seconds")
    srv_count: int = Field(..., description="Number of connections to the same service as the current connection in the past two seconds")
    serror_rate: float = Field(..., description="Percentage of connections that have SYN errors")
    rerror_rate: float = Field(..., description="Percentage of connections that have REJ errors")
    same_srv_rate: float = Field(..., description="Percentage of connections to the same service")
    diff_srv_rate: float = Field(..., description="Percentage of connections to different services")
    
class PredictionResponse(BaseModel):
    prediction: str = Field(..., description="Benign or Malicious")
    malicious_probability: float = Field(..., description="Probability of being malicious (0.0 to 1.0)")
