from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import pandas as pd
import joblib

app = FastAPI(title="Aircraft Health Monitoring API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Load Model
# -------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "model" / "aircraft_health_model.pkl"

model = joblib.load(MODEL_PATH)


# -------------------------
# Request Schema
# -------------------------

class EngineData(BaseModel):
    cycle: int
    op_setting_1: float
    op_setting_2: float
    op_setting_3: float
    sensor_2: float
    sensor_3: float
    sensor_4: float
    sensor_7: float
    sensor_8: float
    sensor_9: float
    sensor_11: float
    sensor_12: float
    sensor_13: float
    sensor_14: float
    sensor_15: float
    sensor_17: float
    sensor_20: float
    sensor_21: float


# -------------------------
# Home
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Aircraft Health Monitoring API is Running!"
    }


# -------------------------
# Prediction
# -------------------------

@app.post("/predict")
def predict(data: EngineData):

    df = pd.DataFrame([data.dict()])

    prediction = model.predict(df)[0]

    if prediction > 50:
        status = "Healthy"

    elif prediction > 20:
        status = "Maintenance Soon"

    else:
        status = "Critical"

    return {
        "predicted_rul": round(float(prediction), 2),
        "health_status": status
    }