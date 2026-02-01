import pandas as pd

'''
# Load full dataset
events = pd.read_csv("events.csv")

# Take first 1000 rows
events_1000 = events.sample(1000, random_state=42)

# Save to new CSV
events_1000.to_csv("events_1000.csv", index=False)

print("events_1000.csv created successfully")


initial_events = pd.read_csv("events_1000.csv")
print(initial_events.head())
print(initial_events.shape)
print(initial_events.info(verbose=False,memory_usage='deep'))
print(initial_events.dtypes)
'''

