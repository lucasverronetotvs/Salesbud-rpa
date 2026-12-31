from src.domain.models import UserRecord, TeamAssignments
from src.domain.diff_engine import UserDiffEngine


def test_diff_detects_no_changes():
    user = UserRecord(
        nome="Ana",
        sobrenome="Silva",
        email="ana.silva@empresa.com",
        perfil="Padrao",
        licenca="Full",
        times=TeamAssignments(
            participante=frozenset(["Time A"]),
            lideranca=frozenset(["Time B", "Time C"]),
            observador=frozenset(["Time D"]),
        ),
    )
    diff = UserDiffEngine.compare(user, user)
    assert diff.has_changes is False


def test_diff_detects_field_and_team_changes():
    current = UserRecord(
        nome="Ana",
        sobrenome="Silva",
        email="ana.silva@empresa.com",
        perfil="Padrao",
        licenca="Basic",
        times=TeamAssignments(
            participante=frozenset(["Time A"]),
            lideranca=frozenset(["Time B"]),
            observador=frozenset(),
        ),
    )
    desired = UserRecord(
        nome="Ana",
        sobrenome="Silva",
        email="ana.silva@empresa.com",
        perfil="Admin",
        licenca="Full",
        times=TeamAssignments(
            participante=frozenset(["Time A"]),
            lideranca=frozenset(["Time B", "Time C"]),
            observador=frozenset(["Time D", "Time E"]),
        ),
    )
    diff = UserDiffEngine.compare(desired, current)
    assert diff.has_changes is True
    assert diff.field_changes == {
        "perfil": {"before": "Padrao", "after": "Admin"},
        "licenca": {"before": "Basic", "after": "Full"},
    }
    assert diff.teams_to_add["lideranca"] == ["Time C"]
    assert diff.teams_to_add["observador"] == ["Time D", "Time E"]
    assert diff.teams_to_remove["lideranca"] == []
