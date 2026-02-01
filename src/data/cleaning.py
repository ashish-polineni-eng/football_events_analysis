import pandas as pd
from pathlib import Path # Project root = two levels up from this file PROJECT_ROOT = Path(__file__).resolve().parents[2] DATA_PATH = PROJECT_ROOT / "data" / "raw" / "events_1000.csv" def load_events(): df = pd.read_csv(DATA_PATH) print(f"Loaded {len(df)} events") print("\nBasic counts:") print("Total events:", len(df)) print("Total goals:", df["is_goal"].sum()) print("Total attempts:", (df["event_type"] == 1).sum()) # goal consistency check goals_from_attempts = df[(df["event_type"] == 1) & (df["is_goal"] == 1)] print("Goals from attempts:", len(goals_from_attempts)) #Shot metadata sanity check shots = df[df["event_type"] == 1] print("\nShot metadata completeness:") print("Shots with shot_place:", shots["shot_place"].notna().sum()) print("Shots with shot_outcome:", shots["shot_outcome"].notna().sum()) print("Shots with bodypart:", shots["bodypart"].notna().sum()) #time sanity check print("\nTime metadata sanity check:") print("Min time:", df["time"].min()) print("Max time:", df["time"].max()) #
from loader import load_events


def clean_events():
    df = load_events()

    print(f"Loaded {len(df)} events")
    print("\nBasic counts:")
    print("Total events:", len(df))
    print("Total goals:", df["is_goal"].sum())
    print("Total attempts:", (df["event_type"] == 1).sum())

    # goal consistency check
    goals_from_attempts = df[(df["event_type"] == 1) & (df["is_goal"] == 1)]
    print("Goals from attempts:", len(goals_from_attempts))

    # Shot metadata sanity check
    shots = df[df["event_type"] == 1]
    print("\nShot metadata completeness:")
    print("Shots with shot_place:", shots["shot_place"].notna().sum())
    print("Shots with shot_outcome:", shots["shot_outcome"].notna().sum())
    print("Shots with bodypart:", shots["bodypart"].notna().sum())

    # time sanity check
    print("\nTime metadata sanity check:")
    print("Min time:", df["time"].min())
    print("Max time:", df["time"].max())

    return df
__all__ = ["load_events"]

if __name__ == "__main__":
    clean_events()