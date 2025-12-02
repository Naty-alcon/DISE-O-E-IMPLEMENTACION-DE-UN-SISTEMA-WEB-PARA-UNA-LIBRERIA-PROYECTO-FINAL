# Script para crear/activar virtualenv e instalar dependencias
# Usage (PowerShell, desde la raíz del proyecto):
#   .\scripts\setup_env.ps1

$ErrorActionPreference = "Stop"
$venvPath = Join-Path -Path $PSScriptRoot -ChildPath "..\venv"
$requirements = Join-Path -Path $PSScriptRoot -ChildPath "..\requirements.txt"

# Normalizar rutas
$venvPath = (Resolve-Path $venvPath).ProviderPath
$requirements = (Resolve-Path $requirements).ProviderPath

if (-not (Test-Path $venvPath)) {
    Write-Host "Creando virtualenv en: $venvPath"
    python -m venv $venvPath
} else {
    Write-Host "Virtualenv ya existe en: $venvPath"
}

# Actualizar pip y luego instalar requerimientos usando el mismo python que creó el venv
$pythonExe = Join-Path -Path $venvPath -ChildPath "Scripts\python.exe"
if (-not (Test-Path $pythonExe)) {
    Write-Host "No se encontró $pythonExe. Asegúrate de tener Python instalado y en PATH." -ForegroundColor Red
    exit 1
}

Write-Host "Usando: $pythonExe"
& $pythonExe -m pip install --upgrade pip
& $pythonExe -m pip install -r $requirements

Write-Host "Instalación completada. Para activar el entorno en esta sesión, ejecuta:"
Write-Host "    .\venv\Scripts\Activate.ps1"
Write-Host "Si PowerShell bloquea la ejecución, ejecuta (una sola vez como administrador):"
Write-Host "    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser"
Write-Host "Después activa con: .\venv\Scripts\Activate.ps1"
Write-Host "Luego ejecuta: python run.py"