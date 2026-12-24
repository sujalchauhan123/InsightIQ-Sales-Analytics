import pandas as pd

# Load the dataset
df = pd.read_csv("data/Superstore_sales.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Display total rows and columns
print("\nDATASET SHAPE:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# Display all column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display data types
print("\nDATA TYPES:")
print(df.dtypes)

# Display complete information
print("\nDATASET INFORMATION:")
df.info()

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())