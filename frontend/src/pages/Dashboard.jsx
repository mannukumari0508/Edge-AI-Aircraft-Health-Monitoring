import SensorChart from "../components/SensorChart";
import { useState } from "react";
import axios from "axios";
import "./Dashboard.css";

export default function Dashboard() {
    const [result, setResult] = useState(null);

    const sampleData = {
        cycle: 50,
        op_setting_1: -0.0007,
        op_setting_2: -0.0004,
        op_setting_3: 100,
        sensor_2: 518.67,
        sensor_3: 641.82,
        sensor_4: 1589.7,
        sensor_7: 554.36,
        sensor_8: 2388.06,
        sensor_9: 9046.19,
        sensor_11: 47.47,
        sensor_12: 521.66,
        sensor_13: 2388.02,
        sensor_14: 8138.62,
        sensor_15: 8.4195,
        sensor_17: 392,
        sensor_20: 38.86,
        sensor_21: 23.3735
    };

    const predict = async () => {
        const res = await axios.post(
            "http://127.0.0.1:8000/predict",
            sampleData
        );

        setResult(res.data);
    };

    const getHealthScore = (rul) => {
        return Math.min(100, Math.round((rul / 200) * 100));
    };

    const getRecommendation = (rul) => {
        if (rul > 50)
            return "Engine is operating normally. Continue regular monitoring.";

        if (rul > 20)
            return "Schedule maintenance inspection soon.";

        return "Immediate maintenance required.";
    };

    return (
        <div className="dashboard">

            <h1>✈ Aircraft Health Monitoring Dashboard</h1>

            <button onClick={predict}>
                Predict Engine Health
            </button>

            {result && (
                <div className="card">

                    <h2>{result.health_status}</h2>

                    <div className="grid">

                        <div className="info">
                            <h3>Remaining Useful Life</h3>
                            <p>{result.predicted_rul} Cycles</p>
                        </div>

                        <div className="info">
                            <h3>Health Score</h3>
                            <p>{getHealthScore(result.predicted_rul)}%</p>
                        </div>

                        <div className="info">
                            <h3>Engine ID</h3>
                            <p>FD001-001</p>
                        </div>

                        <div className="info">
                            <h3>Status</h3>
                            <p>{result.health_status}</p>
                        </div>

                    </div>

                    <div className="recommendation">
                        <h3>Maintenance Recommendation</h3>
                        <p>{getRecommendation(result.predicted_rul)}</p>
                    </div>
                    
                    <div style={{ marginTop: "40px" }}>
                        <h3>Sensor Analysis</h3>
                        <SensorChart />
                    </div>
                </div>
            )}
        </div>
    );
}