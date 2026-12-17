import pandas as pd

# Create a DataFrame (2D table with rows and columns)
data = {
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 22]
}

# Add custom row labels using index
df = pd.DataFrame(data, index=["row 1", "row 2", "row 3"])

# Access a row using its label
print(df.loc["row 2"])

# Access a row using its position
print(df.iloc[1])

# Add a new column
df["Gender"] = ["Male", "Female", "Male"]

#add new row
new_row = pd.DataFrame({"Name": ["Eve"], "Age": [28], "Gender": ["Female"]}, index=["row 4"])
df = pd.concat([df, new_row])

# Display the complete DataFrame
print(df)