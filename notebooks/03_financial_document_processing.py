from pathlib import Path

from src.pdf_processor import extract_text_from_pdf, clean_extracted_text


def run_document_processing(pdf_file: Path) -> None:
    raw_text = extract_text_from_pdf(pdf_file)
    cleaned_text = clean_extracted_text(raw_text)

    print("=== Step 4 Complete: Financial Document Processing ===")
    print(f"PDF file: {pdf_file}")
    print(f"Raw text length: {len(raw_text)} characters")
    print(f"Cleaned text length: {len(cleaned_text)} characters")

    print("\nRaw text preview (first 500 chars):")
    print(raw_text[:500])

    print("\nCleaned text preview (first 500 chars):")
    print(cleaned_text[:500])


if __name__ == "__main__":
    # Update this path to test with your own financial PDF file.
    sample_pdf_path = Path("data") / "sample_financial_doc.pdf"

    if not sample_pdf_path.exists():
        print("Place a PDF at data/sample_financial_doc.pdf and run again.")
    else:
        run_document_processing(sample_pdf_path)
