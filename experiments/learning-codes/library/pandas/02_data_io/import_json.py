from pathlib import Path

import pandas as pd

# Read the JSON file from the same folder as this script
json_path = Path(__file__).parent / "data.json"
df = pd.read_json(json_path, encoding="utf-8")

print(df)              # large DataFrames show only the first and last 5 rows
print(df.to_string())  # prints every row
