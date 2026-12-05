# Instala lo necesario (solo la primera vez) y levanta el backend y el frontend.
#
# Uso: clic derecho sobre este archivo -> "Ejecutar con PowerShell"
#   o en una terminal, parados en esta carpeta:
#   powershell -ExecutionPolicy Bypass -File .\iniciar.ps1

$raiz = $PSScriptRoot
Set-Location $raiz

function Salir-ConError($mensaje) {
    Write-Host ""
    Write-Host $mensaje -ForegroundColor Red
    Read-Host "Apretá Enter para cerrar"
    exit 1
}

function Existe($comando) {
    return [bool](Get-Command $comando -ErrorAction SilentlyContinue)
}

# ---------------------------------------------------------------- Python
$python = $null
foreach ($candidato in @("python", "py")) {
    if (Existe $candidato) {
        $version = & $candidato -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>$null
        if ($LASTEXITCODE -eq 0 -and $version) {
            $python = $candidato
            break
        }
    }
}
if (-not $python) {
    Salir-ConError "No se encontró Python. Instalen Python 3.12 desde https://www.python.org/downloads/ (tildando 'Add python.exe to PATH')."
}
if ([version]$version -lt [version]"3.10") {
    Salir-ConError "Tienen Python $version y hace falta 3.10 o más nuevo."
}
Write-Host "Python $version" -ForegroundColor DarkGray

# ---------------------------------------------------------------- Node
if (-not (Existe "npm.cmd")) {
    Salir-ConError "No se encontró Node.js. Instalen la versión LTS desde https://nodejs.org"
}
Write-Host "Node $(node --version)" -ForegroundColor DarkGray

# ---------------------------------------------------------------- Configuración
$envBack = Join-Path $raiz "backend\.env"
if (-not (Test-Path $envBack)) {
    Copy-Item (Join-Path $raiz "backend\.env.example") $envBack
    Write-Host "Se creó backend\.env (usuario postgres / contraseña postgres / base uber_practica)." -ForegroundColor Yellow
    Write-Host "Si su PostgreSQL usa otra contraseña, cámbienla en backend\.env." -ForegroundColor Yellow
}
$envFront = Join-Path $raiz "frontend\.env.local"
if (-not (Test-Path $envFront)) {
    Copy-Item (Join-Path $raiz "frontend\.env.example") $envFront
}

# ---------------------------------------------------------------- Backend: venv + dependencias
$venvPython = Join-Path $raiz "backend\venv\Scripts\python.exe"
$marca = Join-Path $raiz "backend\venv\.instalado"
if (-not (Test-Path $venvPython)) {
    Write-Host "Creando el entorno virtual de Python (venv)..." -ForegroundColor Cyan
    & $python -m venv (Join-Path $raiz "backend\venv")
    if ($LASTEXITCODE -ne 0) { Salir-ConError "No se pudo crear el entorno virtual." }
}
if (-not (Test-Path $marca)) {
    Write-Host "Instalando dependencias del backend (pip install)..." -ForegroundColor Cyan
    & $venvPython -m pip install -r (Join-Path $raiz "backend\requirements.txt")
    if ($LASTEXITCODE -ne 0) { Salir-ConError "Falló pip install. Revisen el error de arriba." }
    New-Item -ItemType File -Path $marca | Out-Null
}

# ---------------------------------------------------------------- Frontend: node_modules
if (-not (Test-Path (Join-Path $raiz "frontend\node_modules"))) {
    Write-Host "Instalando dependencias del frontend (npm install)..." -ForegroundColor Cyan
    Push-Location (Join-Path $raiz "frontend")
    & npm.cmd install
    $resultado = $LASTEXITCODE
    Pop-Location
    if ($resultado -ne 0) { Salir-ConError "Falló npm install. Revisen el error de arriba." }
}

# ---------------------------------------------------------------- Levantar
Write-Host "Levantando backend en http://localhost:8000 ..." -ForegroundColor Green
Start-Process powershell -WorkingDirectory (Join-Path $raiz "backend") -ArgumentList @(
    "-NoExit", "-ExecutionPolicy", "Bypass", "-Command",
    "`$Host.UI.RawUI.WindowTitle = 'Backend - UBER'; & '$venvPython' -m uvicorn src.app:app --reload --port 8000"
)

Write-Host "Levantando frontend en http://localhost:3000 ..." -ForegroundColor Green
Start-Process powershell -WorkingDirectory (Join-Path $raiz "frontend") -ArgumentList @(
    "-NoExit", "-ExecutionPolicy", "Bypass", "-Command",
    "`$Host.UI.RawUI.WindowTitle = 'Frontend - UBER'; npm.cmd run dev"
)

Write-Host "Esperando a que arranque el frontend..."
for ($i = 0; $i -lt 60; $i++) {
    try {
        Invoke-WebRequest "http://localhost:3000" -UseBasicParsing -TimeoutSec 3 | Out-Null
        break
    } catch {
        Start-Sleep -Seconds 2
    }
}
Start-Process "http://localhost:3000"
Start-Process "http://localhost:8000/docs"

Write-Host ""
Write-Host "Listo. Para frenar todo, cierren las ventanas 'Backend - UBER' y 'Frontend - UBER'." -ForegroundColor Green
Write-Host "Si el backend muestra 'PROBLEMA CON LA BASE DE DATOS', revisen los pasos de la base en el README."
