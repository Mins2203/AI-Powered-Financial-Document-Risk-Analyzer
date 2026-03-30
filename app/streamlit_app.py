import os
import sys
import tempfile
from pathlib import Path

import streamlit as st

# Ensure imports work when launching with: streamlit run app/streamlit_app.py
PROJECT_ROOT = Path(__file__).resolve().parents[1]
src_path = PROJECT_ROOT / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from financial_risk_analyzer.pipeline import predict_risk_from_pdf, train_risk_pipeline


st.set_page_config(page_title="Financial Document Risk Analyzer", layout="wide")

st.title("AI-Powered Financial Document Risk Analyzer")
st.write(
    "Upload a financial PDF to extract key information and predict credit risk "
    "(Low / Medium / High)."
)

loan_dataset_path = PROJECT_ROOT / "data" / "loan_data_sample.csv"
baseline_extracted_json_path = PROJECT_ROOT / "data" / "extracted_financial_info_sample.json"

if not loan_dataset_path.exists() or not baseline_extracted_json_path.exists():
    st.error("Required data files are missing in the data/ folder.")
    st.stop()

api_key_input = st.text_input(
    "OpenAI API Key (optional if already set in environment)",
    type="password",
    placeholder="sk-...",
)
if api_key_input:
    os.environ["OPENAI_API_KEY"] = api_key_input

llm_model = st.selectbox(
    "LLM model",
    options=["gpt-4.1-mini", "gpt-4.1"],
    index=0,
)


@st.cache_resource
def get_pipeline_artifacts(dataset_path: Path, baseline_json_path: Path):
    """Train and cache pipeline artifacts for repeated UI predictions."""
    return train_risk_pipeline(
        loan_dataset_path=dataset_path,
        baseline_extracted_json_path=baseline_json_path,
    )


uploaded_file = st.file_uploader("Upload financial PDF", type=["pdf"])

if uploaded_file is not None:
    st.info(f"Uploaded file: {uploaded_file.name}")

analyze_clicked = st.button("Analyze Risk")

if analyze_clicked:
    if uploaded_file is None:
        st.warning("Please upload a PDF file first.")
        st.stop()

    if not os.getenv("OPENAI_API_KEY"):
        st.warning("Please provide OPENAI_API_KEY in environment or input field.")
        st.stop()

    artifacts = get_pipeline_artifacts(loan_dataset_path, baseline_extracted_json_path)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_pdf:
        temp_pdf.write(uploaded_file.getbuffer())
        temp_pdf_path = Path(temp_pdf.name)

    try:
        with st.spinner("Extracting information and predicting risk..."):
            result = predict_risk_from_pdf(
                pdf_path=temp_pdf_path,
                pipeline_artifacts=artifacts,
                llm_model=llm_model,
            )

        st.subheader("Prediction Result")
        col1, col2, col3 = st.columns(3)
        col1.metric("Risk Score", f"{result['risk_score']:.4f}")
        col2.metric("Risk Score (%)", f"{result['risk_score'] * 100:.2f}%")
        col3.metric("Risk Level", result["risk_label"])

        st.write(f"Model used: {result['model_used']}")

        st.subheader("Extracted Financial Information")
        st.json(result["extracted_info"])

    except Exception as exc:
        st.error(f"Analysis failed: {exc}")
    finally:
        if temp_pdf_path.exists():
            temp_pdf_path.unlink()
