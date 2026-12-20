from pathlib import Path

import pandas as pd

# Get the path of the CSV file
csv_path = Path(__file__).parent / "data.csv"

# Read the CSV file
df = pd.read_csv(csv_path)

# Filtering = keeping the rows that match a condition

# Pokemon with height greater than or equal to 2
tall_pokemon = df[df["Height"] >= 2]
print(tall_pokemon)

# Legendary Pokemon
legendary_pokemon = df[df["Legendary"] == 1]
print(legendary_pokemon)

# Water Pokemon (Type1 OR Type2 is Water)
water_pokemon = df[
    (df["Type1"] == "Water") |
    (df["Type2"] == "Water")
]
print(water_pokemon)
