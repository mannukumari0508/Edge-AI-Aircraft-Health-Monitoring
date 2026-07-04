from pathlib import Path
import pandas as pd

COLUMN_NAMES = [
    "engine_id",
    "cycle",
    "op_setting_1",
    "op_setting_2",
    "op_setting_3",
]

for i in range(1, 22):
    COLUMN_NAMES.append(f"sensor_{i}")

BASE_DIR = Path(__file__).resolve().parents[3]
DATA_PATH = BASE_DIR / "dataset" / "NASA_CMAPSS" / "train_FD001.txt"

def load_dataset(path):
    df = pd.read_csv(
        path,
        sep=r"\s+",
        header=None,
        engine="python"
    )

    df = df.iloc[:, :26]
    df.columns = COLUMN_NAMES

    return df

if __name__ == "__main__":
    print("Looking for:", DATA_PATH)

    df = load_dataset(DATA_PATH)

    print(df.head())
    print(df.shape)