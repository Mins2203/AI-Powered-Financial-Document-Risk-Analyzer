# AI-Powered Financial Document Risk Analyzer

Built an end-to-end AI + ML system that converts unstructured financial PDFs into structured insights and predicts borrower credit risk with explainable outputs.

## Quick Project Summary
This project demonstrates how to combine document AI and classical machine learning in a practical lending workflow. It extracts key financial fields (income, liabilities, assets) from PDF documents using an LLM, engineers risk-focused features, and predicts default risk as Low, Medium, or High through a trained classification model. A Streamlit interface supports real-time PDF upload and inference.

## 1. Problem Statement
Financial institutions process large volumes of applicant documents such as income statements, asset declarations, and liability summaries. Manual review is slow and can introduce inconsistency.

This project builds an end-to-end AI/ML pipeline that:
- Reads financial documents (PDF)
- Extracts structured financial fields using an LLM
- Engineers risk-related features
- Predicts borrower credit risk as Low, Medium, or High

## 2. Project Highlights (Resume-Ready)
- Built an end-to-end AI pipeline for financial document intelligence and credit risk scoring.
- Integrated document processing, LLM-based information extraction, feature engineering, and ML classification.
- Implemented reusable modules for preprocessing, model training, evaluation, and inference.
- Developed a Streamlit app for real-time PDF upload and risk prediction.

## 3. Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- OpenAI API (LLM extraction)
- pdfplumber
- Matplotlib, Seaborn
- Streamlit

## 4. Project Structure

AI-Powered-Financial-Document-Risk-Analyzer/
- data/
  - loan_data_sample.csv
  - extracted_financial_info_sample.json
  - sample_financial_doc.pdf (user-provided)
- src/
  - data_preprocessing.py
  - pdf_processor.py
  - llm_extractor.py
  - feature_engineering.py
  - model_training.py
  - model_evaluation.py
  - risk_pipeline.py
- notebooks/
  - 01_data_collection_eda.py
  - 02_data_cleaning.py
  - 03_financial_document_processing.py
  - 04_llm_information_extraction.py
  - 05_feature_engineering.py
  - 06_model_building.py
  - 07_model_evaluation.py
  - 08_pipeline_integration.py
- app/
  - streamlit_app.py
- models/
  - confusion_matrix_*.png
- requirements.txt
- README.md

## 5. Architecture Diagram
```mermaid
flowchart LR
  A[Financial PDF] --> B[pdfplumber Text Extraction]
  B --> C[Text Cleaning]
  C --> D[LLM Extraction\nIncome, Liabilities, Assets]
  D --> E[Document Feature Engineering\nNet Worth, DTI, A/L Ratio]
  F[Loan Tabular Dataset] --> G[Data Preprocessing\nImpute, Encode, Scale]
  E --> H[Feature Merge]
  G --> H
  H --> I[Model Training\nLogReg + Random Forest]
  I --> J[Best Model Selection]
  J --> K[Risk Scoring\nLow / Medium / High]
  K --> L[Streamlit App + API Output]
```

## 6. Approach
### Step 1: Project Setup
Created modular folders for data, source code, notebooks, model artifacts, and app deployment.

### Step 2: Data Collection and EDA
Loaded a lending-style sample dataset and performed basic EDA:
- head()
- info()
- missing value summary

### Step 3: Data Cleaning and Preparation
- Imputed missing numerical values with median
- Imputed missing categorical values with most frequent value
- Applied one-hot encoding for categorical features
- Normalized numerical features using standard scaling
- Split data into train and test sets

### Step 4: Financial Document Processing
- Extracted text from PDFs using pdfplumber
- Cleaned text by removing noise and normalizing whitespace

### Step 5: LLM-Based Information Extraction
- Designed a strict extraction prompt to return JSON only
- Extracted:
  - income
  - liabilities
  - assets
- Included evidence snippets in output for traceability

### Step 6: Feature Engineering
Converted extracted JSON into model-ready features:
- doc_income
- doc_liabilities
- doc_assets
- doc_net_worth
- doc_debt_to_income
- doc_asset_to_liability

Merged these document-derived features with tabular loan data.

### Step 7: Model Building
Trained two classifiers:
- Logistic Regression
- Random Forest

Selected best model using test accuracy and mapped default probability to:
- Low Risk
- Medium Risk
- High Risk

### Step 8: Model Evaluation
Computed:
- Accuracy
- Precision
- Recall
- F1-score

Generated confusion matrix heatmap and saved to models/.

### Step 9: Pipeline Integration
Implemented an end-to-end function:
- Input: PDF file
- Output: risk score, risk label, extracted structured information

### Step 10: Streamlit UI (Optional)
Created a simple interface to:
- Upload PDF
- Run full analysis
- View extracted information and risk score

## 7. Results
Current project outputs include:
- Structured financial extraction from unstructured PDF text
- Risk probability score (default likelihood)
- Risk category classification (Low/Medium/High)
- Model performance metrics and confusion matrix visualization

## 8. Setup and Installation
1. Create and activate a Python environment.
2. Install dependencies:

pip install -r requirements.txt

3. Set OpenAI API key in PowerShell:

$env:OPENAI_API_KEY="your_api_key_here"

## 9. How to Run
Run step-by-step scripts from project root:

python notebooks/01_data_collection_eda.py
python notebooks/02_data_cleaning.py
python notebooks/03_financial_document_processing.py
python notebooks/04_llm_information_extraction.py
python notebooks/05_feature_engineering.py
python notebooks/06_model_building.py
python notebooks/07_model_evaluation.py
python notebooks/08_pipeline_integration.py

Run Streamlit app:

streamlit run app/streamlit_app.py

## 10. Key Learnings and Future Improvements
- Connect to a larger real-world lending dataset for stronger generalization.
- Add model calibration and threshold optimization for business-specific risk appetite.
- Store trained artifacts with versioning (joblib or MLflow).
- Add unit tests and CI pipeline.
- Support multi-document ingestion and batch scoring.

## 11. Notes
This is a beginner-friendly educational implementation for demonstrating AI + ML integration. It can be extended into a production-ready risk intelligence system with robust validation, monitoring, and compliance controls.
