import pandas as pd
from pathlib import Path

# Project root = two levels up from this file (use pathlib as in original)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "events_1000.csv"


def load_events(path=None, verbose=True):
    """Load events CSV and return a pandas DataFrame."""
    csv_path = Path(path) if path is not None else DATA_PATH
    if not csv_path.exists():
        raise FileNotFoundError(f"Events file not found at {csv_path}")
    df = pd.read_csv(csv_path)
    if verbose:
        print(f"loader.load_events: loaded {len(df)} rows from {csv_path}")
    return df


__all__ = ["load_events"]

