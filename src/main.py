# File: /football-event-intel/football-event-intel/src/main.py

import sys
from pathlib import Path

# Ensure project root (the folder that contains 'src') is on sys.path so
# "from src..." imports work when running the file directly.
ROOT = Path(__file__).resolve().parents[1]  # src -> project root
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from src.data.loader import load_events
from src.features.xg_proxy import add_xg_proxy

def main():
    df = load_events()

    shots_df = df[df["event_type"] == 1].copy()
    goals_df = df[df["is_goal"] == 1].copy()

    shots_df = add_xg_proxy(shots_df)

    total_xg = shots_df["xg_proxy"].sum()
    actual_goals = len(goals_df)

    print("Total xG proxy:", round(total_xg, 2))
    print("Actual goals:", actual_goals)
    print("Shot conversion rate:", actual_goals / len(shots_df))
if __name__ == "__main__":
    main()