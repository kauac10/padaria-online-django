@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Criando ambiente virtual...
    python -m venv .venv
)
call ".venv\Scripts\activate.bat"
echo Instalando dependencias...
python -m pip install -r requirements.txt
if errorlevel 1 goto erro
echo Criando tabelas do banco de dados...
python manage.py migrate
if errorlevel 1 goto erro
echo Cadastrando produtos de exemplo...
python manage.py seed_products
if errorlevel 1 goto erro
echo.
echo Servidor iniciando em http://127.0.0.1:8000/
python manage.py runserver
goto fim
:erro
echo Ocorreu um erro. Confira a mensagem acima e verifique a instalacao do Python e o acesso a internet.
pause
:fim
endlocal
