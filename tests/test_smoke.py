from pathlib import Path
import sys

project_root = Path(__file__).resolve().parents[1]
src_path = project_root / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from financial_risk_analyzer.config import ProjectPaths


def test_project_paths_sample_file_names():
    root = Path(".")
    paths = ProjectPaths(root=root)

    assert paths.sample_loan_data.name == "loan_data_sample.csv"
    assert paths.baseline_extraction_json.name == "extracted_financial_info_sample.json"
