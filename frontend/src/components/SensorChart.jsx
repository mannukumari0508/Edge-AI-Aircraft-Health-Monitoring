import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    Title,
    Tooltip,
    Legend
} from "chart.js";

import { Line } from "react-chartjs-2";

ChartJS.register(
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    Title,
    Tooltip,
    Legend
);

export default function SensorChart() {

    const data = {
        labels: [
            "S2",
            "S3",
            "S4",
            "S7",
            "S8",
            "S9",
            "S11",
            "S12",
            "S13",
            "S14",
            "S15",
            "S17",
            "S20",
            "S21"
        ],

        datasets: [
            {
                label: "Sensor Values",

                data: [
                    518.67,
                    641.82,
                    1589.70,
                    554.36,
                    2388.06,
                    9046.19,
                    47.47,
                    521.66,
                    2388.02,
                    8138.62,
                    8.4195,
                    392,
                    38.86,
                    23.37
                ],

                borderWidth: 2,
                tension: 0.3
            }
        ]
    };

    const options = {
        responsive: true,
        maintainAspectRatio: false,

        plugins: {
            legend: {
                display: true,
                position: "top"
            },

            title: {
                display: true,
                text: "Aircraft Engine Sensor Readings"
            }
        }
    };

    return (
        <div style={{ height: "350px" }}>
            <Line data={data} options={options} />
        </div>
    );
}