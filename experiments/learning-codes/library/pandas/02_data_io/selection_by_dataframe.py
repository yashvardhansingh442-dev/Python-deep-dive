from pathlib import Path

import pandas as pd

# Get the path of the CSV file
csv_path = Path(__file__).parent / "data.csv"

# Read the CSV file and set Name as the index
df = pd.read_csv(csv_path, index_col="Name")


# SELECTION BY COLUMN

# Select and print the Name column
# print(df["Name"])

# Print the entire Name column
# print(df["Name"].to_string())

# Print the entire Height column
# print(df["Height"].to_string())


# SELECTION BY ROWS

# Select a complete row using its index label
print(df.loc["Pikachu"])

# Select specific columns from multiple rows
print(df.loc["Charizard":"Blastoise", ["Height", "Weight"]])


# SELECTION BY POSITION

# Select rows using their integer positions
print(df.iloc[0:11])

# Select the first row
print(df.iloc[0])

# Select the first 5 rows
print(df.iloc[0:5])

# Select the first 5 rows and first 2 columns
print(df.iloc[0:5, 0:2])

# Select specific rows by position
print(df.iloc[[0, 5, 10]])

# Select specific columns by position
print(df.iloc[:, [0, 2]])
