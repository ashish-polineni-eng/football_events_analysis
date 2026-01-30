import matplotlib.pyplot as plt
import pandas as pd

def plot_event_distribution(events_df):
    """
    Plots the distribution of football events.

    Parameters:
    events_df (pd.DataFrame): DataFrame containing football event data.
    """
    event_counts = events_df['event_type'].value_counts()
    plt.figure(figsize=(10, 6))
    event_counts.plot(kind='bar', color='skyblue')
    plt.title('Distribution of Football Events')
    plt.xlabel('Event Type')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_event_timeline(events_df):
    """
    Plots a timeline of events over time.

    Parameters:
    events_df (pd.DataFrame): DataFrame containing football event data with a timestamp.
    """
    events_df['timestamp'] = pd.to_datetime(events_df['timestamp'])
    events_df.set_index('timestamp', inplace=True)
    events_df.resample('D').size().plot(figsize=(12, 6), color='orange')
    plt.title('Timeline of Football Events')
    plt.xlabel('Date')
    plt.ylabel('Number of Events')
    plt.tight_layout()
    plt.show()