from typing import Optional
from src.domain.models import UserRecord, UserDiff, TeamAssignments
from src.infrastructure.pages.base_page import BasePage
from src.infrastructure.pages.salesbud_selectors import SalesBudSelectors


class SalesBudUsersPage(BasePage):
    """
    Page Object da tela de gerenciamento de usuarios do SalesBud.
    Os metodos abaixo estao estruturados e prontos para receber a ligacao final
    com os seletores reais do DOM do SalesBud.
    """

    def login(self, url: str, email: str, password: str) -> None:
        self.driver.get(url)
        self.safe_type(SalesBudSelectors.LOGIN_EMAIL_INPUT, email)
        self.safe_type(SalesBudSelectors.LOGIN_PASSWORD_INPUT, password)
        self.safe_click(SalesBudSelectors.LOGIN_SUBMIT_BUTTON)

    def find_user_by_email(self, email: str) -> Optional[UserRecord]:
        raise NotImplementedError(
            "Conectar seletores reais do SalesBud em SalesBudSelectors para consultar o usuario."
        )

    def apply_user_diff(self, desired: UserRecord, diff: UserDiff) -> None:
        raise NotImplementedError(
            "Conectar seletores reais do SalesBud em SalesBudSelectors para aplicar o diff."
        )

    def verify_saved_user(self, desired: UserRecord) -> bool:
        current = self.find_user_by_email(desired.email)
        return current == desired
