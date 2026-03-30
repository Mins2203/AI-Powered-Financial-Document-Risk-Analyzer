from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectPaths:
    """Centralized path helpers for training and inference scripts."""

    root: Path

    @property
    def data_dir(self) -> Path:
        return self.root / "data"

    @property
    def models_dir(self) -> Path:
        return self.root / "models"

    @property
    def sample_loan_data(self) -> Path:
        return self.data_dir / "loan_data_sample.csv"

    @property
    def baseline_extraction_json(self) -> Path:
        return self.data_dir / "extracted_financial_info_sample.json"

    @property
    def sample_pdf(self) -> Path:
        return self.data_dir / "sample_financial_doc.pdf"
