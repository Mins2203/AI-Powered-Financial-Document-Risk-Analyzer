import json
from pathlib import Path

import pandas as pd

from src.feature_engineering import combine_dataset_with_document_features
from src.model_training import train_models_for_risk


if __name__ == "__main__":
    data_path = Path("data") / "loan_data_sample.csv"
    extracted_json_path = Path("data") / "extracted_financial_info_sample.json"

    df = pd.read_csv(data_path)

    with open(extracted_json_path, "r", encoding="utf-8") as f:
        extracted_info = json.load(f)

    df_with_doc_features = combine_dataset_with_document_features(df, extracted_info)
    training_output = train_models_for_risk(df_with_doc_features, target_col="defaulted")

    print("=== Step 7 Complete: Model Building ===")
    print("Model accuracies:")
    for model_name, score in training_output["accuracies"].items():
        print(f"- {model_name}: {score:.4f}")

    print(f"\nSelected best model: {training_output['best_model_name']}")

    print("\nSample risk predictions (first 5 rows from test set):")
    sample_probs = training_output["default_probabilities"][:5]
    sample_risks = training_output["risk_labels"][:5]

    for idx, (prob, risk) in enumerate(zip(sample_probs, sample_risks), start=1):
        print(f"{idx}. Default probability={prob:.4f} -> Risk={risk}")
