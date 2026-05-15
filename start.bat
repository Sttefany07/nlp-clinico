@echo off
echo ========================================
echo Sistema de Clasificacion Clinica
echo Iniciando Backend y Frontend...
echo ========================================
echo.

REM Iniciar Backend
echo [1/2] Iniciando Backend (FastAPI)...
cd backend
start cmd /k "venv\Scripts\activate && python main.py"
timeout /t 3 /nobreak > nul

REM Iniciar Frontend
echo [2/2] Iniciando Frontend (React)...
cd ..\frontend
start cmd /k "npm run dev"

echo.
echo ========================================
echo Sistema iniciado correctamente
echo Backend: http://localhost:8000
echo Frontend: http://localhost:5173
echo Documentacion API: http://localhost:8000/docs
echo ========================================
echo.
echo Presione cualquier tecla para salir...
pause > nul
