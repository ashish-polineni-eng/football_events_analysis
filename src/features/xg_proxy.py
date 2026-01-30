import pandas as pd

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

    return shots_df
