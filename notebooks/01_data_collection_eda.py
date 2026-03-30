import pandas as pd
from pathlib import Path

# Build the path so this script works regardless of where it is executed from.
project_root = Path(__file__).resolve().parents[1]
data_path = project_root / "data" / "loan_data_sample.csv"

# Load sample loan data.
df = pd.read_csv(data_path)

print("=== Dataset Head (First 5 Rows) ===")
print(df.head())

print("\n=== Dataset Info ===")
df.info()

print("\n=== Missing Values Per Column ===")
print(df.isnull().sum())
