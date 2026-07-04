from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split

# -----------------------------
# Paths
# -----------------------------

BASE_DIR = Path(__file__).resolve().parents[3]

DATA_PATH = BASE_DIR / "dataset" / "NASA_CMAPSS" / "processed_FD001.csv"

MODEL_DIR = BASE_DIR / "model"

MODEL_PATH = MODEL_DIR / "aircraft_health_model.pkl"

# -----------------------------
# Load Dataset
# -----------------------------

print("Loading processed dataset...")

df = pd.read_csv(DATA_PATH)

# -----------------------------
# Features and Target
# -----------------------------

X = df.drop(columns=["RUL"])

X = X.drop(columns=["engine_id"])

y = df["RUL"]

# -----------------------------
# Train Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples :", len(X_test))

# -----------------------------
# Model
# -----------------------------

print("\nTraining Random Forest...")

model = RandomForestRegressor(
    n_estimators=150,
    random_state=42,
    n_jobs=-1,
)

model.fit(X_train, y_train)

# -----------------------------
# Prediction
# -----------------------------

predictions = model.predict(X_test)

# -----------------------------
# Metrics
# -----------------------------

mae = mean_absolute_error(y_test, predictions)

mse = mean_squared_error(y_test, predictions)

rmse = mse ** 0.5

r2 = r2_score(y_test, predictions)

print("\n========== MODEL RESULTS ==========")

print(f"MAE  : {mae:.2f}")

print(f"RMSE : {rmse:.2f}")

print(f"R²   : {r2:.4f}")

# -----------------------------
# Save Model
# -----------------------------

MODEL_DIR.mkdir(exist_ok=True)

joblib.dump(model, MODEL_PATH)

print("\nModel Saved Successfully!")

print(MODEL_PATH)