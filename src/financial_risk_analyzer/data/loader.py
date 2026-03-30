from pathlib import Path
from typing import Any, Dict, Tuple

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def load_loan_data(file_path: Path) -> pd.DataFrame:
    """
    Load lending-style tabular data into a DataFrame.
    
    Args:
        file_path: Path to CSV file containing loan data.
        
    Returns:
        DataFrame containing loan records.
    """
    return pd.read_csv(file_path)


def basic_eda_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Return beginner-friendly EDA artifacts.
    
    Args:
        df: Input DataFrame to analyze.
        
    Returns:
        Dictionary with head, shape, missing values, and dtypes.
    """
    return {
        "head": df.head(),
        "shape": df.shape,
        "missing_values": df.isnull().sum(),
        "dtypes": df.dtypes,
    }


def split_features_target(
    df: pd.DataFrame, target_col: str = "defaulted"
) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Split dataframe into features (X) and target (y).
    
    Args:
        df: Input DataFrame.
        target_col: Name of target column.
        
    Returns:
        Tuple of (features DataFrame, target Series).
    """
    X = df.drop(columns=[target_col])
    y = df[target_col]
    return X, y


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    """
    Create preprocessing pipelines for numerical and categorical columns.
    
    Numerical: median imputation + standard scaling.
    Categorical: most frequent imputation + one-hot encoding.
    
    Args:
        X: Input features DataFrame.
        
    Returns:
        Fitted ColumnTransformer.
    """
    numeric_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_cols = X.select_dtypes(include=["object", "category"]).columns.tolist()

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_cols),
            ("cat", categorical_pipeline, categorical_cols),
        ]
    )


def preprocess_data(
    file_path: Path,
    target_col: str = "defaulted",
    test_size: float = 0.2,
    random_state: int = 42,
) -> Dict[str, Any]:
    """
    End-to-end data preprocessing pipeline.
    
    Steps:
    1. Load data
    2. Split into train/test with stratification
    3. Handle missing values (imputation)
    4. Encode categorical columns
    5. Normalize numeric columns
    
    Args:
        file_path: Path to loan dataset CSV.
        target_col: Name of target column.
        test_size: Fraction for test set (0-1).
        random_state: Random seed for reproducibility.
        
    Returns:
        Dictionary with X_train_raw, X_test_raw, y_train, y_test,
        X_train_processed, X_test_processed, and preprocessor.
    """
    df = load_loan_data(file_path)
    X, y = split_features_target(df, target_col=target_col)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    preprocessor = build_preprocessor(X_train)

    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)

    return {
        "X_train_raw": X_train,
        "X_test_raw": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "X_train_processed": X_train_processed,
        "X_test_processed": X_test_processed,
        "preprocessor": preprocessor,
    }
