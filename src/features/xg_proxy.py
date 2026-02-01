import sys
import pandas as pd
from pathlib import Path

# Ensure project root (the folder that contains 'src') is on sys.path
# We need this so we can import project modules using the 'src.' package prefix
ROOT = Path(__file__).resolve().parents[2]  # features -> src -> project root
root_str = str(ROOT)
if root_str not in sys.path:
    # Insert at front so local project modules take precedence over installed packages
    sys.path.insert(0, root_str)

def add_xg_proxy(shots_df: pd.DataFrame) -> pd.DataFrame:
    shots_df = shots_df.copy()
    xg_location_map = {
        13.0: 0.45,   # Very close range
        3.0: 0.30,    # Centre of box
        9.0: 0.15,    # Left side of box
        11.0: 0.15,   # Right side of box
        14.0: 0.35,   # Penalty spot
        15.0: 0.05    # Outside the box
    }

    shots_df["xg_proxy"] = (
        shots_df["location"]
        .map(xg_location_map)
        .fillna(0.02)
    )
    print(shots_df["xg_proxy"].describe())

    # making sure xg_proxy is in percent format
    #shots_df["xg_proxy"] = shots_df["xg_proxy"].clip(0, 1) * 100

    return shots_df
__all__ = ["add_xg_proxy"]
if __name__ == "__main__":
    # Quick CLI-style inspection when run directly.
    from src.data.loader import load_events

    df = load_events()
    shots_df = df[df["event_type"] == 1].copy()
    shots_df = add_xg_proxy(shots_df)

    print("\nSample shots with xG proxy:")
    print(shots_df[[ "location", "xg_proxy"]].head(10))
