from src.domain.models import UserRecord, UserDiff


class UserDiffEngine:
    """Compara estado desejado (planilha) com estado atual (SalesBud) para garantir idempotencia."""

    @staticmethod
    def compare(desired: UserRecord, current: UserRecord) -> UserDiff:
        field_changes = {}
        for attr in ("nome", "sobrenome", "perfil", "licenca"):
            old_val = getattr(current, attr).strip()
            new_val = getattr(desired, attr).strip()
            if new_val != old_val:
                field_changes[attr] = {"before": old_val, "after": new_val}

        teams_to_add = {}
        teams_to_remove = {}
        for role in ("participante", "lideranca", "observador"):
            desired_set = getattr(desired.times, role)
            current_set = getattr(current.times, role)
            added = sorted(desired_set - current_set)
            removed = sorted(current_set - desired_set)
            teams_to_add[role] = added
            teams_to_remove[role] = removed

        has_changes = bool(
            field_changes
            or any(teams_to_add.values())
            or any(teams_to_remove.values())
        )
        return UserDiff(
            has_changes=has_changes,
            field_changes=field_changes,
            teams_to_add=teams_to_add,
            teams_to_remove=teams_to_remove,
        )
