import pandas as pd
from pathlib import Path
import sys

# Ensure project root (the folder that contains 'src') is on sys.path
# We need this so we can import project modules using the 'src.' package prefix
ROOT = Path(__file__).resolve().parents[2]  # features -> src -> project root
root_str = str(ROOT)
if root_str not in sys.path:
    # Insert at front so local project modules take precedence over installed packages
    sys.path.insert(0, root_str)
from src.data.loader import load_events
from src.features.xg_proxy import add_xg_proxy
from src.features.impact_analysis import (
    player_shooting_impact,
    player_creative_impact
)

def total_player_impact():
    # 1. Load raw events
    df = load_events()

    # 2. Filter shots
    shots_df = df[df["event_type"] == 1].copy()

    # 3. Add xG proxy
    shots_df = add_xg_proxy(shots_df)

    # 4. Individual components
    shooting_df = player_shooting_impact(shots_df)
    creative_df = player_creative_impact(shots_df)
    # 5. Combine impacts
    total_df = (
        shooting_df
        .join(creative_df, how="outer")
        .fillna(0)
    )

    # 6. Total impact score (explainable)
    total_df["total_impact"] = (
        total_df["total_xg"]
        + total_df["total_xg_from_assists"]
    )

    return total_df.sort_values("total_impact", ascending=False)


if __name__ == "__main__":
    impact_df = total_player_impact()
    print("\nTotal Player Impact (Top 10):")
    print(impact_df.head(10))
