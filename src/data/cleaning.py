import pandas as pd
from pathlib import Path

# Project root = two levels up from this file
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "events_1000.csv"


def _map_event_type(df):
    """Apply readable event_type mapping if numeric codes are present."""
    event_type_map = {
        0: "Announcement",
        1: "Attempt",
        2: "Corner",
        3: "Foul",
        4: "Yellow card",
        5: "Second yellow",
        6: "Red card",
        7: "Substitution",
        8: "Free kick won",
        9: "Offside",
        10: "Hand ball",
        11: "Penalty conceded"
    }

    if "event_type" not in df.columns:
        return df

    values = df["event_type"].dropna().unique()
    numeric_codes_present = any(isinstance(v, (int, float)) and v in event_type_map for v in values)

    if numeric_codes_present:
        df["event_type"] = df["event_type"].map(event_type_map).fillna(df["event_type"])
    return df


def load_events():
    """Load events data.

    If src.data.loader.load_events is available delegate to it, otherwise read CSV.
    """
    # Try delegating to src.data.loader.load_events if available
    try:
        from . import loader as _loader  # relative import within package
        if hasattr(_loader, "load_events"):
            df = _loader.load_events()
            df = _map_event_type(df)
            return df
    except Exception:
        # Import failed or loader.load_events raised; fall back to local loading
        pass

    # Fallback: local CSV load and cleaning
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"File not found at {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)
    df = _map_event_type(df)
    return df


if __name__ == "__main__":
    df = load_events()
    print(df.head())

