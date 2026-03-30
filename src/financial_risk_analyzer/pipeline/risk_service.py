import json
from pathlib import Path
from typing import Any, Dict

import pandas as pd

from financial_risk_analyzer.documents.processor import extract_and_clean_pdf_text
from financial_risk_analyzer.extraction.llm import extract_financial_fields_openai
from financial_risk_analyzer.features.engineer import extracted_json_to_features
from financial_risk_analyzer.models.trainer import (
    probability_to_risk_label,
    train_best_risk_model,
)


def _build_reference_feature_row(
    training_df: pd.DataFrame, target_col: str = "defaulted"
) -> pd.DataFrame:
    """
    Build a single-row feature template using median/mode values.
    
    This keeps prediction stable when only document-derived values are available.
    
    Args:
        training_df: Training DataFrame to compute statistics from.
        target_col: Name of target column to exclude.
        
    Returns:
        Single-row DataFrame with median/mode values.
    """
    feature_df = training_df.drop(columns=[target_col]).copy()

    row_data: Dict[str, Any] = {}
    for col in feature_df.columns:
        if pd.api.types.is_numeric_dtype(feature_df[col]):
            row_data[col] = feature_df[col].median()
        else:
            mode_values = feature_df[col].mode(dropna=True)
            row_data[col] = mode_values.iloc[0] if not mode_values.empty else "UNKNOWN"

    return pd.DataFrame([row_data])


def train_risk_pipeline(
    loan_dataset_path: Path,
    baseline_extracted_json_path: Path,
    target_col: str = "defaulted",
) -> Dict[str, Any]:
    """
    Train pipeline components once and return reusable artifacts.
    
    Args:
        loan_dataset_path: Path to loan CSV dataset.
        baseline_extracted_json_path: Path to baseline extracted financial JSON.
        target_col: Name of target column.
        
    Returns:
        Dictionary with trained preprocessor, best model, and reference feature row.
    """
    df = pd.read_csv(loan_dataset_path)

    with open(baseline_extracted_json_path, "r", encoding="utf-8") as f:
        baseline_extracted_json = json.load(f)

    # Add document-derived features to all rows
    from financial_risk_analyzer.features.engineer import add_document_features
    df_with_doc_features = add_document_features(df, baseline_extracted_json)
    
    training_output = train_best_risk_model(df_with_doc_features, target_col=target_col)

    reference_row = _build_reference_feature_row(df_with_doc_features, target_col=target_col)

    return {
        "preprocessor": training_output["preprocessor"],
        "best_model": training_output["best_model"],
        "best_model_name": training_output["best_model_name"],
        "reference_row": reference_row,
    }


def predict_risk_from_pdf(
    pdf_path: Path,
    pipeline_artifacts: Dict[str, Any],
    llm_model: str = "gpt-4.1-mini",
) -> Dict[str, Any]:
    """
    End-to-end inference for one PDF.
    
    Pipeline:
    1. Extract and clean PDF text
    2. Use LLM to extract income/liabilities/assets
    3. Engineer features from extracted JSON
    4. Predict risk using trained model
    
    Args:
        pdf_path: Path to financial PDF.
        pipeline_artifacts: Trained pipeline artifacts from train_risk_pipeline().
        llm_model: OpenAI model name.
        
    Returns:
        Dictionary with:
        - extracted_info: LLM extraction JSON
        - risk_score: Default probability (0-1)
        - risk_label: "Low", "Medium", or "High"
        - model_used: Name of model
    """
    cleaned_text = extract_and_clean_pdf_text(pdf_path)
    cleaned_text_for_llm = cleaned_text[:6000]  # Limit for cost/performance

    extracted_json = extract_financial_fields_openai(
        document_text=cleaned_text_for_llm,
        model=llm_model,
    )

    doc_features = extracted_json_to_features(extracted_json)

    input_row = pipeline_artifacts["reference_row"].copy()
    for feature_name, feature_value in doc_features.items():
        input_row[feature_name] = feature_value

    preprocessor = pipeline_artifacts["preprocessor"]
    best_model = pipeline_artifacts["best_model"]

    X_processed = preprocessor.transform(input_row)
    default_probability = float(best_model.predict_proba(X_processed)[:, 1][0])
    risk_label = probability_to_risk_label(default_probability)

    return {
        "extracted_info": extracted_json,
        "risk_score": round(default_probability, 4),
        "risk_label": risk_label,
        "model_used": pipeline_artifacts["best_model_name"],
    }


def analyze_pdf_risk(
    pdf_path: Path,
    loan_dataset_path: Path,
    baseline_extracted_json_path: Path,
    llm_model: str = "gpt-4.1-mini",
) -> Dict[str, Any]:
    """
    Convenience wrapper that trains pipeline and predicts risk for a PDF.
    
    Args:
        pdf_path: Path to financial PDF.
        loan_dataset_path: Path to loan dataset CSV.
        baseline_extracted_json_path: Path to baseline extracted financial JSON.
        llm_model: OpenAI model name.
        
    Returns:
        Dictionary with extracted info, risk score, and risk label.
    """
    artifacts = train_risk_pipeline(
        loan_dataset_path=loan_dataset_path,
        baseline_extracted_json_path=baseline_extracted_json_path,
    )
    return predict_risk_from_pdf(
        pdf_path=pdf_path,
        pipeline_artifacts=artifacts,
        llm_model=llm_model,
    )


class RiskAnalyzerService:
    """Service wrapper for training once and scoring multiple PDFs."""

    def __init__(
        self, loan_dataset_path: Path, baseline_extracted_json_path: Path
    ):
        """
        Initialize the risk analyzer service.
        
        Args:
            loan_dataset_path: Path to loan CSV dataset.
            baseline_extracted_json_path: Path to baseline extracted financial JSON.
        """
        self.loan_dataset_path = Path(loan_dataset_path)
        self.baseline_extracted_json_path = Path(baseline_extracted_json_path)
        self._artifacts = None

    def train(self) -> None:
        """Train the pipeline and cache artifacts for inference."""
        self._artifacts = train_risk_pipeline(
            loan_dataset_path=self.loan_dataset_path,
            baseline_extracted_json_path=self.baseline_extracted_json_path,
        )

    def predict_pdf(
        self, pdf_path: Path, llm_model: str = "gpt-4.1-mini"
    ) -> Dict[str, Any]:
        """
        Predict risk for a PDF (auto-trains if needed).
        
        Args:
            pdf_path: Path to financial PDF.
            llm_model: OpenAI model name.
            
        Returns:
            Dictionary with extracted info, risk score, and risk label.
        """
        if self._artifacts is None:
            self.train()

        return predict_risk_from_pdf(
            pdf_path=Path(pdf_path),
            pipeline_artifacts=self._artifacts,
            llm_model=llm_model,
        )
