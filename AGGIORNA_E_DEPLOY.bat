@echo off
title LGLauncher - Aggiorna Versioni & Deploy Firebase
echo ========================================================
echo   AGGIORNAMENTO LISTA VERSIONI LGLAUNCHER
echo ========================================================
python aggiorna_versioni.py
echo.
echo Vuoi fare subito il deploy su Firebase? (S/N)
set /p choice=
if /I "%choice%"=="S" (
    firebase deploy
) else (
    echo Lista aggiornata! Quando sei pronto esegui: firebase deploy
)
pause
