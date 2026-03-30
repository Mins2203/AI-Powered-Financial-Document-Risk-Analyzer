from typing import Any, Dict

import numpy as np
import pandas as pd


def _to_float(value: Any) -> float:
    """
    Convert extracted values to float; return NaN when conversion fails.
    
    Args:
        value: Value to convert.
        
    Returns:
        Float value or NaN.
    """
    try:
        if value is None:
            return np.nan
        return float(value)
    except (TypeError, ValueError):
        return np.nan


def extracted_json_to_features(extracted_json: Dict[str, Any]) -> Dict[str, float]:
    """
    Convert extracted LLM JSON into model-ready numerical features.
    
    Computes derived features like net_worth, debt_to_income, asset_to_liability.
    
    Expected JSON structure:
        {
          "income": {"value": ...},
          "liabilities": {"value": ...},
          "assets": {"value": ...}
        }
    
    Args:
        extracted_json: Extracted financial JSON from LLM.
        
    Returns:
        Dictionary of engineered features:
        - doc_income
        - doc_liabilities
        - doc_assets
        - doc_net_worth
        - doc_debt_to_income
        - doc_asset_to_liability
    """
    income = _to_float(extracted_json.get("income", {}).get("value"))
    liabilities = _to_float(extracted_json.get("liabilities", {}).get("value"))
    assets = _to_float(extracted_json.get("assets", {}).get("value"))

    net_worth = (
        assets - liabilities
        if not np.isnan(assets) and not np.isnan(liabilities)
        else np.nan
    )

    debt_to_income = (
        liabilities / income
        if not np.isnan(liabilities) and not np.isnan(income) and income != 0
        else np.nan
    )

    asset_to_liability = (
        assets / liabilities
        if not np.isnan(assets) and not np.isnan(liabilities) and liabilities != 0
        else np.nan
    )

    return {
        "doc_income": income,
        "doc_liabilities": liabilities,
        "doc_assets": assets,
        "doc_net_worth": net_worth,
        "doc_debt_to_income": debt_to_income,
        "doc_asset_to_liability": asset_to_liability,
    }


def add_document_features(
    df: pd.DataFrame, extracted_json: Dict[str, Any]
) -> pd.DataFrame:
    """
    Add document-derived features to each row in a dataframe.
    
    In production, each row would map to one applicant document.
    For this step, we attach one extracted profile to all rows.
    
    Args:
        df: Input DataFrame with loan records.
        extracted_json: Extracted financial JSON from LLM.
        
    Returns:
        DataFrame with appended document features.
    """
    doc_features = extracted_json_to_features(extracted_json)
    df_combined = df.copy()

    for col_name, value in doc_features.items():
        df_combined[col_name] = value

    return df_combined


# Backward compatibility alias
combine_dataset_with_document_features = add_document_features
