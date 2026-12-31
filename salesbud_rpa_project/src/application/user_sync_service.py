import logging
from typing import List
from src.domain.models import UserRecord, OperationStatus
from src.domain.diff_engine import UserDiffEngine
from src.infrastructure.persistence.state_repository import StateRepository
from src.infrastructure.pages.salesbud_users_page import SalesBudUsersPage

logger = logging.getLogger(__name__)


class UserSyncService:
    """Orquestra a sincronizacao idempotente com checkpoint e retomada."""

    def __init__(
        self,
        page: SalesBudUsersPage,
        state_repo: StateRepository,
        dry_run: bool = True,
    ):
        self.page = page
        self.state_repo = state_repo
        self.dry_run = dry_run

    def process_batch(self, run_id: str, users: List[UserRecord]) -> None:
        for user in users:
            if self.state_repo.is_already_processed(run_id, user.unique_key):
                logger.info("Pulando %s (ja processado no run_id=%s)", user.unique_key, run_id)
                continue

            try:
                if self.dry_run:
                    logger.info("[DRY-RUN] Validado usuario: %s", user.unique_key)
                    self.state_repo.record_result(
                        run_id=run_id,
                        email=user.unique_key,
                        status=OperationStatus.SKIPPED,
                        diff_summary="dry-run habilitado (sem acesso ao DOM real)",
                    )
                    continue

                current = self.page.find_user_by_email(user.unique_key)
                if current is None:
                    self.state_repo.record_result(
                        run_id=run_id,
                        email=user.unique_key,
                        status=OperationStatus.FAILED,
                        error_message="Usuario nao encontrado no sistema (confirmar regra de criacao).",
                    )
                    continue

                diff = UserDiffEngine.compare(user, current)
                if not diff.has_changes:
                    self.state_repo.record_result(
                        run_id=run_id,
                        email=user.unique_key,
                        status=OperationStatus.SKIPPED,
                        diff_summary="sem alteracoes necessarias",
                    )
                    continue

                self.page.apply_user_diff(user, diff)
                self.state_repo.record_result(
                    run_id=run_id,
                    email=user.unique_key,
                    status=OperationStatus.UPDATED,
                    diff_summary=diff.summary,
                )
            except Exception as exc:
                logger.exception("Falha ao processar %s", user.unique_key)
                self.state_repo.record_result(
                    run_id=run_id,
                    email=user.unique_key,
                    status=OperationStatus.FAILED,
                    error_message=str(exc),
                )
