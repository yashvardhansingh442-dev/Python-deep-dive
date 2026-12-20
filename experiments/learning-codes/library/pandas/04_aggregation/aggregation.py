import pandas as pd

# Create a DataFrame
data = {
    "Name": ["John", "Alice", "Bob", "David", "Emma"],
    "Age": [20, 22, 19, 21, 23],
    "Marks": [85, 92, 76, 88, 95],
    "Attendance": [90, 95, 80, 85, 98]
}

df = pd.DataFrame(data)

# Aggregation = calculating summary values from data

# Sum
print("Total Marks:", df["Marks"].sum())

# Mean = average
print("Average Marks:", df["Marks"].mean())

# Minimum
print("Lowest Marks:", df["Marks"].min())

# Maximum
print("Highest Marks:", df["Marks"].max())

# Count
print("Number of Students:", df["Name"].count())

# Median
print("Median Marks:", df["Marks"].median())

# Standard deviation
print("Marks Standard Deviation:", df["Marks"].std())

# Multiple aggregations on one column
print("\nMarks Summary:")
print(df["Marks"].agg(["sum", "mean", "min", "max", "median"]))

# Aggregation on multiple columns
print("\nStudent Summary:")
print(df[["Marks", "Attendance"]].agg(["mean", "min", "max"]))

# Group students by class
data = {
    "Name": ["John", "Alice", "Bob", "David", "Emma", "Ryan"],
    "Class": ["A", "B", "A", "B", "A", "B"],
    "Marks": [85, 92, 76, 88, 95, 80]
}

df = pd.DataFrame(data)

# Average marks of each class
print("\nAverage Marks by Class:")
print(df.groupby("Class")["Marks"].mean())

# Multiple aggregations by class
print("\nClass-wise Summary:")
print(df.groupby("Class")["Marks"].agg(["mean", "min", "max"]))
