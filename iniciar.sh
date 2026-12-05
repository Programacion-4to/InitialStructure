#!/usr/bin/env bash
# Instala lo necesario (solo la primera vez) y levanta el backend y el frontend. Mac / Linux.
# Uso:  ./iniciar.sh     (Ctrl+C frena todo)
set -e
cd "$(dirname "$0")"

PYTHON=""
for candidato in python3.13 python3.12 python3.11 python3.10 python3; do
  if command -v "$candidato" >/dev/null 2>&1 && "$candidato" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    PYTHON="$candidato"; break
  fi
done
[ -n "$PYTHON" ] || { echo "Hace falta Python 3.10 o más nuevo."; exit 1; }
command -v npm >/dev/null 2>&1 || { echo "Hace falta Node.js (https://nodejs.org)."; exit 1; }

if [ ! -f backend/.env ]; then
  cp backend/.env.example backend/.env
  echo "Se creó backend/.env (usuario postgres / contraseña postgres / base uber_practica). Si su contraseña es otra, cámbienla ahí."
fi
[ -f frontend/.env.local ] || cp frontend/.env.example frontend/.env.local

if [ ! -x backend/venv/bin/python ]; then
  echo "Creando el entorno virtual de Python (venv)..."
  "$PYTHON" -m venv backend/venv
fi
if [ ! -f backend/venv/.instalado ]; then
  echo "Instalando dependencias del backend (pip install)..."
  backend/venv/bin/python -m pip install -r backend/requirements.txt
  touch backend/venv/.instalado
fi
if [ ! -d frontend/node_modules ]; then
  echo "Instalando dependencias del frontend (npm install)..."
  (cd frontend && npm install)
fi

(cd backend && venv/bin/python -m uvicorn src.app:app --reload --port 8000) &
BACK=$!
(cd frontend && npm run dev) &
FRONT=$!
trap 'kill $BACK $FRONT 2>/dev/null' EXIT INT TERM

echo ""
echo "Backend:  http://localhost:8000/docs"
echo "Frontend: http://localhost:3000"
echo "(Ctrl+C para frenar todo)"
wait
