import pandas as pd
from pathlib import Path

# Project root = two levels up from this file
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "events_1000.csv"

def load_events():
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} events")
    return df
if __name__ == "__main__":
    load_events()