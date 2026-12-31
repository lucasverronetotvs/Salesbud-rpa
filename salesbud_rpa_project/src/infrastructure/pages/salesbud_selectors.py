from selenium.webdriver.common.by import By


class SalesBudSelectors:
    """
    PLACEHOLDERS DE SELETORES.
    Substituir pelos seletores reais (preferencialmente data-testid, id ou name)
    assim que o acesso ao ambiente SalesBud for liberado.
    """

    # Tela de Login
    LOGIN_EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    LOGIN_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    # Tela de Gerenciamento de Usuarios
    USER_SEARCH_INPUT = (By.CSS_SELECTOR, "input[data-testid='user-search']")
    USER_SEARCH_RESULT_ROW = (By.CSS_SELECTOR, "tr[data-testid='user-row']")
    USER_EDIT_BUTTON = (By.CSS_SELECTOR, "button[data-testid='edit-user']")
    USER_SAVE_BUTTON = (By.CSS_SELECTOR, "button[data-testid='save-user']")

    # Formulario de Edicao
    INPUT_NOME = (By.CSS_SELECTOR, "input[name='firstName']")
    INPUT_SOBRENOME = (By.CSS_SELECTOR, "input[name='lastName']")
    SELECT_PERFIL = (By.CSS_SELECTOR, "select[name='role']")
    SELECT_LICENCA = (By.CSS_SELECTOR, "select[name='license']")

    # Selecao de Times por Funcao (ajustar conforme componente real da UI)
    TEAM_PARTICIPANTE_CONTAINER = (By.CSS_SELECTOR, "[data-testid='teams-participante']")
    TEAM_LIDERANCA_CONTAINER = (By.CSS_SELECTOR, "[data-testid='teams-lideranca']")
    TEAM_OBSERVADOR_CONTAINER = (By.CSS_SELECTOR, "[data-testid='teams-observador']")
