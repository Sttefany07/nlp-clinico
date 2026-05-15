#!/bin/bash

echo "========================================"
echo "Sistema de Clasificación Clínica"
echo "Iniciando Backend y Frontend..."
echo "========================================"
echo ""

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Iniciar Backend
echo -e "${BLUE}[1/2] Iniciando Backend (FastAPI)...${NC}"
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!
sleep 3

# Iniciar Frontend
echo -e "${BLUE}[2/2] Iniciando Frontend (React)...${NC}"
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "========================================"
echo -e "${GREEN}Sistema iniciado correctamente${NC}"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo "Documentación API: http://localhost:8000/docs"
echo "========================================"
echo ""
echo "Presione Ctrl+C para detener el sistema"

# Esperar a que se presione Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
