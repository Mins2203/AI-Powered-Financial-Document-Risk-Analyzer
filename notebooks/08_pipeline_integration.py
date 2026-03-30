from pathlib import Path

from src.risk_pipeline import analyze_pdf_risk


if __name__ == "__main__":
    pdf_path = Path("data") / "sample_financial_doc.pdf"
    loan_dataset_path = Path("data") / "loan_data_sample.csv"
    baseline_extracted_json_path = Path("data") / "extracted_financial_info_sample.json"

    if not pdf_path.exists():
        print("Place a PDF at data/sample_financial_doc.pdf and run again.")
    else:
        result = analyze_pdf_risk(
            pdf_path=pdf_path,
            loan_dataset_path=loan_dataset_path,
            baseline_extracted_json_path=baseline_extracted_json_path,
            llm_model="gpt-4.1-mini",
        )

        print("=== Step 9 Complete: Pipeline Integration ===")
        print(f"Model used: {result['model_used']}")
        print(f"Risk score (default probability): {result['risk_score']}")
        print(f"Risk level: {result['risk_label']}")
        print("\nExtracted financial info:")
        print(result["extracted_info"])
