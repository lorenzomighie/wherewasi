@echo off
REM Script di avvio per My Media Portal (Windows)

echo 🚀 Avvio My Media Portal...

REM Controlla se il file .env esiste
if not exist ".env" (
    echo ❌ File .env non trovato!
    echo 📋 Copiando .env.example in .env...
    copy .env.example .env
    echo ⚠️  IMPORTANTE: Modifica il file .env con i tuoi dati prima di continuare!
    echo    - Inserisci la tua TMDB API key
    echo    - Cambia le password  
    echo    - Configura la chiave segreta
    pause
    exit /b 1
)

REM Controlla Podman/Docker
where podman-compose >nul 2>nul
if %ERRORLEVEL% == 0 (
    set COMPOSE_CMD=podman-compose
    echo ✅ Usando Podman Compose
) else (
    where docker-compose >nul 2>nul
    if %ERRORLEVEL% == 0 (
        set COMPOSE_CMD=docker-compose
        echo ✅ Usando Docker Compose
    ) else (
        echo ❌ Né podman-compose né docker-compose sono installati!
        pause
        exit /b 1
    )
)

REM Va nella directory infra
cd infra

echo 🔧 Building containers...
%COMPOSE_CMD% build

echo 🔄 Starting services...
%COMPOSE_CMD% up -d

echo ⏳ Attendendo che i servizi siano pronti...
timeout /t 10 /nobreak > nul

REM Controlla lo stato dei servizi
echo 📊 Stato dei servizi:
%COMPOSE_CMD% ps

echo.
echo 🎉 My Media Portal è in esecuzione!
echo.
echo 🌐 Accessi:
echo    Frontend:  http://localhost:3000
echo    Backend:   http://localhost:8000
echo    API Docs:  http://localhost:8000/docs
echo.
echo 🛠️  Comandi utili:
echo    Stop:      %COMPOSE_CMD% down
echo    Logs:      %COMPOSE_CMD% logs -f
echo    Restart:   %COMPOSE_CMD% restart
echo.
pause