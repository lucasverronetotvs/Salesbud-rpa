import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    salesbud_url: str = os.getenv("SALESBUD_URL", "https://placeholder.salesbud.com.br")
    salesbud_user: str = os.getenv("SALESBUD_USER", "")
    salesbud_password: str = os.getenv("SALESBUD_PASSWORD", "")
    headless: bool = os.getenv("HEADLESS", "false").lower() == "true"
    browser_timeout: int = int(os.getenv("BROWSER_TIMEOUT", "15"))
    input_spreadsheet_path: Path = Path(os.getenv("INPUT_SPREADSHEET_PATH", "data/input/usuarios_salesbud.xlsx"))
    state_db_path: Path = Path(os.getenv("STATE_DB_PATH", "data/output/rpa_state.db"))
    report_output_dir: Path = Path(os.getenv("REPORT_OUTPUT_DIR", "data/output"))
    log_dir: Path = Path(os.getenv("LOG_DIR", "logs"))
    max_retries: int = int(os.getenv("MAX_RETRIES", "3"))
    retry_wait_seconds: int = int(os.getenv("RETRY_WAIT_SECONDS", "5"))
    dry_run: bool = os.getenv("DRY_RUN", "true").lower() == "true"


settings = Settings()
