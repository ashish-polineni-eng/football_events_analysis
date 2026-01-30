import pandas as pd

import sys
from pathlib import Path

# Ensure project root (the folder that contains 'src') is on sys.path
# We need this so we can import project modules using the 'src.' package prefix
ROOT = Path(__file__).resolve().parents[2]  # features -> src -> project root
root_str = str(ROOT)
if root_str not in sys.path:
    # Insert at front so local project modules take precedence over installed packages
    sys.path.insert(0, root_str)

from src.data.loader import load_events
from src.features.xg_proxy import add_xg_proxy

def player_shooting_impact(shots_df):
    """
    Aggregate per-player shooting contributions.

    Parameters:
    - shots_df: DataFrame containing shot events. Expected columns:
        - id_event: unique event identifier
        - player: player identifier/name
        - xg_proxy: expected-goals proxy value for the shot
        - is_goal: boolean/int indicating if shot resulted in a goal

    Returns:
    - impact: DataFrame with columns:
        - player
        - shots: count of shots
        - total_xg: sum of xg_proxy
        - goals: sum of is_goal
      Sorted by total_xg descending (players contributing the most xG first).
    """
    impact = (
        shots_df
        .groupby("player")
        .agg(
            shots=("id_event", "count"),
            total_xg=("xg_proxy", "sum"),
            goals=("is_goal", "sum")
        )
        .reset_index()
        .sort_values("total_xg", ascending=False)
    )
    return impact

def finishing_efficiency(impact_df):
    """
    Compute finishing efficiency relative to xG.

    Adds an 'xg_diff' column: goals - total_xg. Positive values indicate a player
    has scored more than their expected goals (overperforming), negative means underperforming.

    Parameters:
    - impact_df: DataFrame produced by player_shooting_impact

    Returns:
    - impact_df sorted by xg_diff descending (biggest positive difference first)
    """
    # xg_diff: positive -> scored more than expected, negative -> scored less
    impact_df["xg_diff"] = impact_df["goals"] - impact_df["total_xg"]
    return impact_df.sort_values("xg_diff", ascending=False)
# Analyze creative impact
def player_creative_impact(shots_df):
    """
    Measures how players create chances for others
    """

    # Only consider shots that have a creator
    creators_df = shots_df.dropna(subset=["player2"]).copy()

    creative_impact = (
        creators_df
        .groupby("player2")
        .agg(
            shots_created=("id_event", "count"),
            total_xg_created=("xg_proxy", "sum"),
            assists=("is_goal", "sum")
        )
        .reset_index()
        .rename(columns={"player2": "creator"})
        .sort_values("total_xg_created", ascending=False)
    )

    # Quality of chances created
    creative_impact["xg_per_shot_created"] = (
        creative_impact["total_xg_created"]
        / creative_impact["shots_created"]
    )

    return creative_impact

if __name__ == "__main__":
    # Script entrypoint for quick CLI-style inspection when run directly.

    # 1 Load raw data
    # load_events() should return the full event-level DataFrame for the dataset
    df = load_events()

    # 2 Filter shots
    # event_type == 1 is assumed to indicate a shot event in this dataset.
    # Use .copy() to avoid SettingWithCopyWarning when we add new columns later.
    shots_df = df[df["event_type"] == 1].copy()

    # 3 Add xG proxy
    # The add_xg_proxy function augments the shots_df with an 'xg_proxy' column
    # which approximates expected goals for each shot (may be model-based or heuristic).
    shots_df = add_xg_proxy(shots_df)

    # 4 Player impact
    # Aggregate per-player shooting stats and compute finishing efficiency
    impact_df = player_shooting_impact(shots_df)
    impact_df = finishing_efficiency(impact_df)

    # Print a quick leaderboard to the console
    print("\nTop players by xG contribution:")
    print(impact_df.head(10))

    # 5 Creative impact
    # Analyze which players create the best chances for others
        # Shooting impact
    shooting_df = player_shooting_impact(shots_df)
    shooting_df = finishing_efficiency(shooting_df)

    print("\nTop players by shooting xG:")
    print(shooting_df.head(10))

    # Creative impact
    creative_df = player_creative_impact(shots_df)

    print("\nTop players by chance creation:")
    print(creative_df.head(10))