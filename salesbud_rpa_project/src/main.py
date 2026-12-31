from datetime import datetime
from src.config.settings import settings
from src.utils.logger import setup_logger
from src.application.spreadsheet_loader import load_and_normalize_users
from src.application.report_generator import ReportGenerator
from src.infrastructure.persistence.state_repository import StateRepository


def main(run_id: str | None = None) -> None:
    logger = setup_logger(settings.log_dir)
    current_run_id = run_id or datetime.now().strftime("%Y%m%d_%H%M%S")
    logger.info("Iniciando execucao RPA SalesBud | run_id=%s | dry_run=%s", current_run_id, settings.dry_run)

    users, errors = load_and_normalize_users(settings.input_spreadsheet_path)
    logger.info("Usuarios validos carregados: %d | Erros de validacao: %d", len(users), len(errors))
    for err in errors:
        logger.warning(err)

    repo = StateRepository(settings.state_db_path)
    if settings.dry_run:
        from src.application.user_sync_service import UserSyncService
        service = UserSyncService(page=None, state_repo=repo, dry_run=True)
        service.process_batch(current_run_id, users)

    report_rows = repo.fetch_run_report(current_run_id)
    report_path = settings.report_output_dir / f"relatorio_{current_run_id}.xlsx"
    ReportGenerator.export_consolidated_excel(report_rows, report_path)
    logger.info("Relatorio consolidado salvo em: %s", report_path)


if __name__ == "__main__":
    main()
