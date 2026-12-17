import pandas as pd

#dataframe = A tabular data structure withs rows and columns. (2-Dimensional). Similar to a spreadsheet.

data = {"Name" : ["John", "Alice", "Bob"],       "Age" : [25, 30, 22]}
df = pd.DataFrame(data, index = ["row 1", "row 2", "row 3"]) #index is used to label the rows of the DataFrame.
print(df.loc["row 2"]) #loc[] is a label-based indexing property used to access, filter, and modify groups of rows and columns in a DataFrame or Series.
print(df.iloc[1]) #iloc[] is an integer-based indexing property used to access, filter, and modify groups of rows and columns in a DataFrame or Series.


print(df)