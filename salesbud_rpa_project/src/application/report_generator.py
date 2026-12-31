from pathlib import Path
from typing import List, Dict, Any
import pandas as pd


class ReportGenerator:
    @staticmethod
    def export_consolidated_excel(rows: List[Dict[str, Any]], output_path: Path) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df = pd.DataFrame(rows)
        summary = (
            df.groupby("status").size().reset_index(name="quantidade")
            if not df.empty
            else pd.DataFrame(columns=["status", "quantidade"])
        )
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            summary.to_excel(writer, sheet_name="Resumo", index=False)
            df.to_excel(writer, sheet_name="Detalhes", index=False)
        return output_path
