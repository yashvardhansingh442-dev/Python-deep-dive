from pathlib import Path

import pandas as pd

# Get the path of the CSV file
csv_path = Path(__file__).parent / "data.csv"

# Read the CSV file and set Name as the index
df = pd.read_csv(csv_path, index_col="Name")


# Take input from the user
pokemon = input("Enter a pokemon name: ").strip()


# SEARCH BY NAME (CASE-INSENSITIVE)

try:
    # Convert index names and input to lowercase before comparing
    result = df.loc[df.index.str.lower() == pokemon.lower()]

    # Print the first matching row
    print(result.iloc[0])

except IndexError:
    # Print a message if the pokemon is not found
    print(f"{pokemon} not found!")
