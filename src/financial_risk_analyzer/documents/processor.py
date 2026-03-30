import re
from pathlib import Path

import pdfplumber


def extract_text_from_pdf(pdf_path: Path) -> str:
    """
    Extract raw text from all pages in a PDF file.
    
    Args:
        pdf_path: Path to PDF file.
        
    Returns:
        Combined text from all pages, separated by newlines.
        
    Raises:
        FileNotFoundError: If PDF file does not exist.
    """
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    pages_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            pages_text.append(page_text)

    return "\n".join(pages_text)


def clean_extracted_text(text: str) -> str:
    """
    Clean extracted text by removing noisy characters and normalizing whitespace.
    
    Keeps: letters, numbers, spaces, and common financial punctuation (.,:%$-/()).
    
    Args:
        text: Raw extracted text.
        
    Returns:
        Cleaned text.
    """
    # Keep letters, numbers, spaces, and common financial punctuation.
    text = re.sub(r"[^a-zA-Z0-9\s\.,:%$\-/()]", " ", text)
    # Normalize whitespace and line breaks.
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_and_clean(pdf_path: Path) -> str:
    """
    Extract and clean financial PDF text (convenience wrapper).
    
    Args:
        pdf_path: Path to PDF file.
        
    Returns:
        Cleaned text content.
    """
    raw_text = extract_text_from_pdf(pdf_path)
    cleaned_text = clean_extracted_text(raw_text)
    return cleaned_text


# Backward compatibility alias
extract_and_clean_pdf_text = extract_and_clean
