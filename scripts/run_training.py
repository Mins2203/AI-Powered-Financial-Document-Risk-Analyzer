from pathlib import Path
import sys

project_root = Path(__file__).resolve().parents[1]
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from financial_risk_analyzer.config import ProjectPaths
from financial_risk_analyzer.data import load_loan_data
from financial_risk_analyzer.features import add_document_features
from financial_risk_analyzer.models import train_best_risk_model

import json


if __name__ == "__main__":
    paths = ProjectPaths(root=project_root)

    df = load_loan_data(paths.sample_loan_data)

    with open(paths.baseline_extraction_json, "r", encoding="utf-8") as file:
        extracted_json = json.load(file)

    df_final = add_document_features(df, extracted_json)
    result = train_best_risk_model(df_final)

    print("Training finished.")
    print(f"Best model: {result['best_model_name']}")
    print(f"Accuracies: {result['accuracies']}")
