# ✈️ Edge AI for Predictive Maintenance & Aircraft Health Monitoring

## Overview

This project predicts the Remaining Useful Life (RUL) of aircraft engines using Machine Learning. It uses the NASA C-MAPSS Turbofan Engine Degradation Dataset and a Random Forest Regressor to estimate engine health and maintenance requirements.

---

## Features

- Aircraft Engine Health Prediction
- Remaining Useful Life (RUL) Estimation
- FastAPI REST API
- React Dashboard
- Health Score Calculation
- Maintenance Recommendation
- Sensor Visualization Chart
- NASA C-MAPSS Dataset

---

## Tech Stack

### Frontend

- React
- Chart.js
- Axios

### Backend

- FastAPI
- Python

### Machine Learning

- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## Dataset

NASA C-MAPSS Turbofan Engine Degradation Dataset

---

## Machine Learning Model

Random Forest Regressor

---

## Project Structure

```
Edge-AI-Aircraft-Health-Monitoring
│
├── backend
├── frontend
├── dataset
├── model
├── screenshots
└── README.md
```

---

## How to Run

### Backend

```bash
cd backend/app
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Output

- Predicts Remaining Useful Life
- Displays Engine Health
- Calculates Health Score
- Suggests Maintenance Recommendation

---

## Future Improvements

- Live IoT Sensor Data
- Edge Device Deployment
- Deep Learning (LSTM)
- Real-Time Alerts
- Docker Deployment
