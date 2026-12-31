import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any
from src.domain.models import OperationStatus


class StateRepository:
    """Persistencia em SQLite para checkpoint/retomada e trilha de auditoria."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS user_execution_state (
                    run_id TEXT NOT NULL,
                    email TEXT NOT NULL,
                    status TEXT NOT NULL,
                    diff_summary TEXT,
                    before_json TEXT,
                    after_json TEXT,
                    error_message TEXT,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (run_id, email)
                )
                """
            )
            conn.commit()

    def is_already_processed(self, run_id: str, email: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT status FROM user_execution_state
                WHERE run_id = ? AND email = ?
                """,
                (run_id, email.strip().lower()),
            ).fetchone()
        return row is not None and row[0] in (
            OperationStatus.UPDATED.value,
            OperationStatus.CREATED.value,
            OperationStatus.SKIPPED.value,
        )

    def record_result(
        self,
        run_id: str,
        email: str,
        status: OperationStatus,
        diff_summary: str = "",
        before_data: Dict[str, Any] | None = None,
        after_data: Dict[str, Any] | None = None,
        error_message: str = "",
    ) -> None:
        now = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO user_execution_state (
                    run_id, email, status, diff_summary, before_json, after_json, error_message, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(run_id, email) DO UPDATE SET
                    status = excluded.status,
                    diff_summary = excluded.diff_summary,
                    before_json = excluded.before_json,
                    after_json = excluded.after_json,
                    error_message = excluded.error_message,
                    updated_at = excluded.updated_at
                """,
                (
                    run_id,
                    email.strip().lower(),
                    status.value,
                    diff_summary,
                    json.dumps(before_data, ensure_ascii=False) if before_data else None,
                    json.dumps(after_data, ensure_ascii=False) if after_data else None,
                    error_message,
                    now,
                ),
            )
            conn.commit()

    def fetch_run_report(self, run_id: str) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                """
                SELECT email, status, diff_summary, error_message, updated_at
                FROM user_execution_state
                WHERE run_id = ?
                ORDER BY updated_at ASC
                """,
                (run_id,),
            ).fetchall()
        return [dict(r) for r in rows]
