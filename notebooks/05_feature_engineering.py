import json
from pathlib import Path

import pandas as pd

from src.feature_engineering import combine_dataset_with_document_features


if __name__ == "__main__":
    data_path = Path("data") / "loan_data_sample.csv"
    extracted_json_path = Path("data") / "extracted_financial_info_sample.json"

    df = pd.read_csv(data_path)

    with open(extracted_json_path, "r", encoding="utf-8") as f:
        extracted_info = json.load(f)

    combined_df = combine_dataset_with_document_features(df, extracted_info)

    print("=== Step 6 Complete: Feature Engineering ===")
    print("Original columns:", len(df.columns))
    print("Combined columns:", len(combined_df.columns))

    new_cols = [c for c in combined_df.columns if c.startswith("doc_")]
    print("\nNew document-derived features:")
    print(new_cols)

    print("\nPreview of engineered features:")
    print(combined_df[new_cols].head())
