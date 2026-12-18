import pandas as pd

# Create DataFrame
data = {
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 22]
}

df = pd.DataFrame(data, index=["row 1", "row 2", "row 3"])

# Add column
df["Gender"] = ["Male", "Female", "Male"]

# Add row
new_row = pd.DataFrame(
    {"Name": ["Eve"], "Age": [28], "Gender": ["Female"]},
    index=["row 4"]
)
df = pd.concat([df, new_row])

# Access rows
print(df.loc["row 2"])
print(df.iloc[1])

# Display DataFrame
print(df)
