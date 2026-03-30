import json
from pathlib import Path

from src.llm_extractor import extract_financial_fields_openai
from src.pdf_processor import extract_and_clean_pdf_text


if __name__ == "__main__":
    sample_pdf_path = Path("data") / "sample_financial_doc.pdf"

    if not sample_pdf_path.exists():
        print("Place a PDF at data/sample_financial_doc.pdf and run again.")
    else:
        cleaned_text = extract_and_clean_pdf_text(sample_pdf_path)

        # Limit text length for cost/performance in demo usage.
        cleaned_text_for_llm = cleaned_text[:6000]

        extracted_json = extract_financial_fields_openai(
            document_text=cleaned_text_for_llm,
            model="gpt-4.1-mini",
        )

        print("=== Step 5 Complete: LLM Information Extraction ===")
        print(json.dumps(extracted_json, indent=2))
