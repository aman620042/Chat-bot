# PowerShell runner for the fixed multi-language chatbot (avoids PowerShell parsing issues)

$ErrorActionPreference = 'Stop'

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Use absolute paths to avoid working-directory issues
$entry = Join-Path $scriptDir 'convo_ai_chatbot\chatbot_fixed.py'

Write-Host "Running: $entry" -ForegroundColor Cyan

python $entry

