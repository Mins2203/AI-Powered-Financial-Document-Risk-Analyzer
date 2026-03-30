import json
import os
from typing import Any, Dict

from openai import OpenAI


SYSTEM_PROMPT = """
You are a financial information extraction assistant.
Extract fields from financial document text and return ONLY valid JSON.
Use null when a value is not found.
""".strip()


def build_extraction_prompt(document_text: str) -> str:
    """
    Build a strict extraction prompt requesting JSON output.
    
    Args:
        document_text: Financial document text to extract from.
        
    Returns:
        LLM prompt string with JSON schema.
    """
    return f"""
Extract the following values from this financial document:
1) income
2) liabilities
3) assets

Rules:
- Return only JSON.
- Keep numeric values as numbers when possible.
- If the value is missing, return null.
- Include currency if it appears in the document.

Required JSON schema:
{{
  "income": {{
    "value": number | null,
    "currency": string | null,
    "evidence": string | null
  }},
  "liabilities": {{
    "value": number | null,
    "currency": string | null,
    "evidence": string | null
  }},
  "assets": {{
    "value": number | null,
    "currency": string | null,
    "evidence": string | null
  }}
}}

Financial document text:
{document_text}
""".strip()


def _safe_json_loads(raw_text: str) -> Dict[str, Any]:
    """
    Safely parse JSON returned by the LLM.
    
    Args:
        raw_text: Raw LLM response text.
        
    Returns:
        Parsed JSON as dictionary.
        
    Raises:
        ValueError: If JSON parsing fails.
    """
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "LLM response was not valid JSON. "
            f"Response text: {raw_text}"
        ) from exc


def extract_financial_fields_openai(
    document_text: str,
    model: str = "gpt-4.1-mini",
) -> Dict[str, Any]:
    """
    Extract income, liabilities, and assets from text using OpenAI API.
    
    Requires OPENAI_API_KEY environment variable to be set.
    
    Args:
        document_text: Financial document text to extract from.
        model: OpenAI model name (default: gpt-4.1-mini).
        
    Returns:
        Dictionary with income, liabilities, assets fields (each with value, currency, evidence).
        
    Raises:
        EnvironmentError: If OPENAI_API_KEY is not set.
        ValueError: If LLM response is not valid JSON.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY is not set. Please configure it before running extraction."
        )

    client = OpenAI(api_key=api_key)
    prompt = build_extraction_prompt(document_text)

    response = client.messages.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )

    # Extract text content from response
    llm_text = response.content[0].text if response.content else ""
    return _safe_json_loads(llm_text)


# Backward compatibility alias
extract_financial_json = extract_financial_fields_openai
