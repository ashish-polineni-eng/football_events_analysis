import pandas as pd

def ingest_events(file_path):
    """
    Ingest new event data from a CSV file and save it to the raw data directory.
    
    Parameters:
    file_path (str): The path to the CSV file containing new event data.
    """
    try:
        # Load new event data
        new_events = pd.read_csv(file_path)
        
        # Save the new events to the raw data directory
        new_events.to_csv('data/raw/events.csv', mode='a', header=False, index=False)
        
        print("New events ingested successfully.")
    except Exception as e:
        print(f"An error occurred while ingesting events: {e}")

if __name__ == "__main__":
    # Example usage
    ingest_events('path_to_new_events.csv')  # Replace with the actual path to the new events CSV file.