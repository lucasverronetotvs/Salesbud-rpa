from dataclasses import dataclass, field
from enum import Enum
from typing import FrozenSet, Dict, List


class OperationStatus(str, Enum):
    PENDING = "PENDING"
    UPDATED = "UPDATED"
    CREATED = "CREATED"
    SKIPPED = "SKIPPED"
    FAILED = "FAILED"


@dataclass(frozen=True)
class TeamAssignments:
    participante: FrozenSet[str] = field(default_factory=frozenset)
    lideranca: FrozenSet[str] = field(default_factory=frozenset)
    observador: FrozenSet[str] = field(default_factory=frozenset)

    def to_dict(self) -> Dict[str, List[str]]:
        return {
            "participante": sorted(self.participante),
            "lideranca": sorted(self.lideranca),
            "observador": sorted(self.observador),
        }


@dataclass(frozen=True)
class UserRecord:
    nome: str
    sobrenome: str
    email: str
    perfil: str
    licenca: str
    times: TeamAssignments

    @property
    def unique_key(self) -> str:
        return self.email.strip().lower()


@dataclass
class UserDiff:
    has_changes: bool
    field_changes: Dict[str, Dict[str, str]]
    teams_to_add: Dict[str, List[str]]
    teams_to_remove: Dict[str, List[str]]

    @property
    def summary(self) -> str:
        parts = []
        if self.field_changes:
            parts.append(f"campos={list(self.field_changes.keys())}")
        if any(self.teams_to_add.values()):
            parts.append(f"add_times={ {k: v for k, v in self.teams_to_add.items() if v} }")
        if any(self.teams_to_remove.values()):
            parts.append(f"rem_times={ {k: v for k, v in self.teams_to_remove.items() if v} }")
        return "; ".join(parts) if parts else "sem alteracoes"
