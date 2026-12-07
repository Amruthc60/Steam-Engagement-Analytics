
import pandas as pd
from pathlib import Path

# Load the Steam dataset
file_path = Path(__file__).resolve().parent.parent / "data" / "clean" / "steam.csv.gz"
df = pd.read_csv(file_path)

# Display the first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Data types and information
print("\nDATASET INFORMATION:")
df.info()

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

