import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)

REPORT_ROOT = Path("/var/app/reports")


class ReportService:
    def __init__(self, base_dir: Path = REPORT_ROOT):
        self.base_dir = base_dir

    def read_report_content(self, filename: str) -> str:
        target_path = os.path.join(str(self.base_dir), filename)
        with open(target_path, "r", encoding="utf-8") as fh:
            content = fh.read()
        logger.info("Loaded report file %s (%d bytes)", filename, len(content))
        return content

    def list_available_reports(self) -> list[str]:
        if not self.base_dir.exists():
            return []
        return sorted(p.name for p in self.base_dir.iterdir() if p.is_file())
