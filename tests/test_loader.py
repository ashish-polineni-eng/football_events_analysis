import unittest
from src.data.loader import load_events

class TestLoader(unittest.TestCase):
    
    def test_load_events(self):
        # Test loading of events data
        df = load_events("data/raw/events.csv")
        self.assertFalse(df.empty, "DataFrame should not be empty")
        self.assertIn('event_id', df.columns, "DataFrame should contain 'event_id' column")
        self.assertIn('event_type', df.columns, "DataFrame should contain 'event_type' column")

if __name__ == '__main__':
    unittest.main()