@echo off
cd /d "%~dp0"
set /p "ERP_ORIGIN=Origine de l'ERP (ex. https://erp.example.com) : "
python print_helper.py --origin "%ERP_ORIGIN%"
pause
