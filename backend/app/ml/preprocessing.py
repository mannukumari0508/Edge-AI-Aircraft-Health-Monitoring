from pathlib import Path
import pandas as pd

# -----------------------------
# Dataset Column Names
# -----------------------------
COLUMN_NAMES = [
    "engine_id",
    "cycle",
    "op_setting_1",
    "op_setting_2",
    "op_setting_3",
]

for i in range(1, 22):
    COLUMN_NAMES.append(f"sensor_{i}")

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parents[3]

DATASET_PATH = BASE_DIR / "dataset" / "NASA_CMAPSS" / "train_FD001.txt"
OUTPUT_PATH = BASE_DIR / "dataset" / "NASA_CMAPSS" / "processed_FD001.csv"


# -----------------------------
# Load Dataset
# -----------------------------
def load_dataset():
    df = pd.read_csv(
        DATASET_PATH,
        sep=r"\s+",
        header=None,
        engine="python"
    )

    # Keep only first 26 columns
    df = df.iloc[:, :26]

    df.columns = COLUMN_NAMES

    return df


# -----------------------------
# Calculate Remaining Useful Life
# -----------------------------
def calculate_rul(df):

    max_cycle = df.groupby("engine_id")["cycle"].max()

    df["RUL"] = df.apply(
        lambda row: max_cycle[row.engine_id] - row.cycle,
        axis=1
    )

    return df


# -----------------------------
# Remove Constant Sensors
# -----------------------------
def remove_unused_columns(df):

    remove_columns = [
        "sensor_1",
        "sensor_5",
        "sensor_6",
        "sensor_10",
        "sensor_16",
        "sensor_18",
        "sensor_19",
    ]

    existing = [c for c in remove_columns if c in df.columns]

    df = df.drop(columns=existing)

    return df


# -----------------------------
# Save Dataset
# -----------------------------
def save_dataset(df):

    df.to_csv(OUTPUT_PATH, index=False)

    print("\nProcessed dataset saved successfully.")
    print("Location:")
    print(OUTPUT_PATH)


# -----------------------------
# Main
# -----------------------------
def main():

    print("\nLoading Dataset...")

    df = load_dataset()

    print("Original Shape:", df.shape)

    df = calculate_rul(df)

    df = remove_unused_columns(df)

    print("Processed Shape:", df.shape)

    print("\nFirst 5 Rows:\n")

    print(df.head())

    save_dataset(df)


if __name__ == "__main__":
    main()