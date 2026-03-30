from pathlib import Path

from src.data_preprocessing import preprocess_data

# Resolve paths relative to project root.
project_root = Path(__file__).resolve().parents[1]
data_file = project_root / "data" / "loan_data_sample.csv"

results = preprocess_data(file_path=data_file)

print("=== Step 3 Complete: Data Cleaning + Preparation ===")
print(f"Raw train shape: {results['X_train_raw'].shape}")
print(f"Raw test shape: {results['X_test_raw'].shape}")
print(f"Processed train shape: {results['X_train_processed'].shape}")
print(f"Processed test shape: {results['X_test_processed'].shape}")
print("\nTarget distribution in train set:")
print(results["y_train"].value_counts())
