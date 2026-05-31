@echo off
setlocal

set SCRIPT_DIR=%~dp0
set ENTRY=%SCRIPT_DIR%convo_ai_chatbot\chatbot_fixed.py

echo Running: %ENTRY%
python "%ENTRY%"

