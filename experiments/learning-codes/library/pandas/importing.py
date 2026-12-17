from pathlib import Path
import pandas as pd

csv_path = Path(__file__).parent / "data.csv"
df = pd.read_csv(csv_path)

#print(df) #this will print the entire DataFrame without truncation just the  starting and ending 5 data.
print(df.to_string()) #this will print the entire DataFrame without truncation
