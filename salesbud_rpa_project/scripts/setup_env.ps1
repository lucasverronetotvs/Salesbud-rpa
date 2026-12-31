# Script PowerShell para criar venv e instalar dependencias no Windows
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Write-Host "Ambiente virtual criado e dependencias instaladas com sucesso!" -ForegroundColor Green
