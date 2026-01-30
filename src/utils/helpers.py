def calculate_average_goals(events):
    """Calculate the average number of goals scored in the events."""
    total_goals = sum(event['goals'] for event in events)
    return total_goals / len(events) if events else 0

def filter_events_by_team(events, team_name):
    """Filter events to only include those involving a specific team."""
    return [event for event in events if event['team'] == team_name]

def convert_date_format(date_str, current_format, desired_format):
    """Convert date from one format to another."""
    from datetime import datetime
    date_obj = datetime.strptime(date_str, current_format)
    return date_obj.strftime(desired_format)

def load_csv_to_dict(file_path):
    """Load a CSV file into a list of dictionaries."""
    import pandas as pd
    return pd.read_csv(file_path).to_dict(orient='records')