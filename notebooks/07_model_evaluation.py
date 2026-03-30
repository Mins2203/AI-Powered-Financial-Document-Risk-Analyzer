import json
from pathlib import Path

import pandas as pd

from src.feature_engineering import combine_dataset_with_document_features
from src.model_evaluation import evaluate_classification_model, plot_confusion_matrix
from src.model_training import train_models_for_risk


if __name__ == "__main__":
    data_path = Path("data") / "loan_data_sample.csv"
    extracted_json_path = Path("data") / "extracted_financial_info_sample.json"

    df = pd.read_csv(data_path)

    with open(extracted_json_path, "r", encoding="utf-8") as f:
        extracted_info = json.load(f)

    df_with_doc_features = combine_dataset_with_document_features(df, extracted_info)
    training_output = train_models_for_risk(df_with_doc_features, target_col="defaulted")

    best_model_name = training_output["best_model_name"]
    best_model = training_output["best_model"]
    preprocessor = training_output["preprocessor"]
    X_test_raw = training_output["X_test_raw"]
    y_test = training_output["y_test"]

    X_test_processed = preprocessor.transform(X_test_raw)
    y_pred = best_model.predict(X_test_processed)

    metrics = evaluate_classification_model(y_test, y_pred)

    print("=== Step 8 Complete: Model Evaluation ===")
    print(f"Best model: {best_model_name}")
    print("\nEvaluation metrics:")
    print(f"- Accuracy : {metrics['accuracy']:.4f}")
    print(f"- Precision: {metrics['precision']:.4f}")
    print(f"- Recall   : {metrics['recall']:.4f}")
    print(f"- F1-score : {metrics['f1_score']:.4f}")

    plot_path = Path("models") / f"confusion_matrix_{best_model_name}.png"
    plot_confusion_matrix(
        y_true=y_test,
        y_pred=y_pred,
        output_path=plot_path,
        title=f"Confusion Matrix - {best_model_name}",
    )

    print(f"\nConfusion matrix saved to: {plot_path}")
