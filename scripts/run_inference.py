from pathlib import Path
import sys

project_root = Path(__file__).resolve().parents[1]
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from financial_risk_analyzer.config import ProjectPaths
from financial_risk_analyzer.pipeline import RiskAnalyzerService


if __name__ == "__main__":
    paths = ProjectPaths(root=project_root)

    if not paths.sample_pdf.exists():
        print("Missing sample PDF. Add data/sample_financial_doc.pdf and run again.")
        raise SystemExit(1)

    service = RiskAnalyzerService(
        loan_dataset_path=paths.sample_loan_data,
        baseline_extracted_json_path=paths.baseline_extraction_json,
    )

    result = service.predict_pdf(paths.sample_pdf)
    print("Inference finished.")
    print(result)
