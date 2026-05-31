# PowerShell runner: train model and run tests

$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "[1/3] Training model..." -ForegroundColor Cyan
Set-Location (Join-Path $root 'convo_ai_chatbot')

# Train using the intended script. This will overwrite chat_model.h5 and model_meta.pkl.
python train_chatbot.py

Write-Host "[2/3] Running tests: test_python.py" -ForegroundColor Cyan
python test_python.py

Write-Host "[3/3] Running tests: test_chatbot.py" -ForegroundColor Cyan
python test_chatbot.py

Write-Host "All train+test steps completed successfully." -ForegroundColor Green

