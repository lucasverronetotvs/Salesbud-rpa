from faker import Faker
import pandas as pd
from src.application.spreadsheet_loader import load_and_normalize_users, parse_teams


def test_parse_teams_handles_semicolon_and_empty():
    assert parse_teams("Time A; Time B; ; Time C") == frozenset(["Time A", "Time B", "Time C"])
    assert parse_teams("") == frozenset()
    assert parse_teams(None) == frozenset()


def test_load_and_normalize_users_with_faker(tmp_path):
    fake = Faker("pt_BR")
    file_path = tmp_path / "usuarios.xlsx"
    df = pd.DataFrame([
        {
            "Nome": fake.first_name(),
            "Sobrenome": fake.last_name(),
            "E-mail": "USER1@EMPRESA.COM ",
            "Perfil": "Padrao",
            "Participante": "Time A",
            "Liderança": "Time B;Time C",
            "Observador": "Time D;Time E",
            "Licença": "Full",
        },
        {
            "Nome": fake.first_name(),
            "Sobrenome": fake.last_name(),
            "E-mail": "user1@empresa.com",
            "Perfil": "Padrao",
            "Participante": "",
            "Liderança": "",
            "Observador": "",
            "Licença": "Full",
        },
    ])
    df.to_excel(file_path, index=False)

    users, errors = load_and_normalize_users(file_path)
    assert len(users) == 1
    assert users[0].email == "user1@empresa.com"
    assert len(errors) == 1
