from pathlib import Path
from typing import List, Tuple
import pandas as pd
from src.domain.models import UserRecord, TeamAssignments

REQUIRED_COLUMNS = [
    "Nome",
    "Sobrenome",
    "E-mail",
    "Perfil",
    "Participante",
    "Liderança",
    "Observador",
    "Licença",
]


def parse_teams(raw_value) -> frozenset[str]:
    if raw_value is None or (isinstance(raw_value, float) and pd.isna(raw_value)):
        return frozenset()
    text = str(raw_value).strip()
    if not text:
        return frozenset()
    return frozenset(part.strip() for part in text.split(";") if part.strip())


def load_and_normalize_users(file_path: Path) -> Tuple[List[UserRecord], List[str]]:
    df = pd.read_excel(file_path, dtype=str)
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Colunas obrigatorias ausentes na planilha: {missing}")

    records: List[UserRecord] = []
    errors: List[str] = []
    seen_emails = set()

    for idx, row in df.iterrows():
        line_num = idx + 2
        email = str(row["E-mail"] or "").strip().lower()
        if not email or "@" not in email:
            errors.append(f"Linha {line_num}: e-mail invalido '{email}'.")
            continue
        if email in seen_emails:
            errors.append(f"Linha {line_num}: e-mail duplicado na planilha '{email}'.")
            continue
        seen_emails.add(email)

        record = UserRecord(
            nome=str(row["Nome"] or "").strip(),
            sobrenome=str(row["Sobrenome"] or "").strip(),
            email=email,
            perfil=str(row["Perfil"] or "").strip(),
            licenca=str(row["Licença"] or "").strip(),
            times=TeamAssignments(
                participante=parse_teams(row["Participante"]),
                lideranca=parse_teams(row["Liderança"]),
                observador=parse_teams(row["Observador"]),
            ),
        )
        records.append(record)

    return records, errors
