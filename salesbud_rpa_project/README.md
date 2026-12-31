# RPA de Gerenciamento de Usuarios - SalesBud

Projeto estruturado em Clean Code / Arquitetura em Camadas para automacao (RPA) de manutencao de usuarios no **SalesBud** a partir de planilha Excel.

## Estrutura do Projeto

- `src/config/`: carregamento de variaveis de ambiente (`.env`).
- `src/domain/`: modelos de dominio (`UserRecord`, `TeamAssignments`) e motor de comparacao (`UserDiffEngine`) para garantir **idempotencia**.
- `src/application/`: leitura/normalizacao/validacao da planilha (`spreadsheet_loader.py`), orquestracao do lote (`user_sync_service.py`) e exportacao do relatorio consolidado (`report_generator.py`).
- `src/infrastructure/browser/`: fabrica do driver Selenium (`DriverFactory`).
- `src/infrastructure/pages/`: Page Object Model (`BasePage`, `SalesBudUsersPage`) e `salesbud_selectors.py` com placeholders prontos para mapeamento.
- `src/infrastructure/persistence/`: repositorio SQLite (`StateRepository`) para checkpoint/retomada e auditoria.
- `tests/unit/`: testes unitarios com `pytest` e `faker`.

## Como Configurar o Ambiente

### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

### Linux / Mac
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Como Executar os Testes Unitarios
```bash
pytest
```
O relatorio HTML sera gerado em `data/output/pytest_report.html`.

## Como Executar em Modo Dry-Run (sem acesso ao SalesBud)
1. Coloque sua planilha em `data/input/usuarios_salesbud.xlsx`.
2. Mantenha `DRY_RUN=true` no arquivo `.env`.
3. Execute:
```bash
python -m src.main
```

## Proximo Passo (Quando houver acesso ao SalesBud)
1. Mapear os seletores reais em `src/infrastructure/pages/salesbud_selectors.py`.
2. Implementar `find_user_by_email` e `apply_user_diff` em `src/infrastructure/pages/salesbud_users_page.py`.
3. Alterar `DRY_RUN=false` no `.env` e validar em lote piloto antes dos 1.828 registros.
