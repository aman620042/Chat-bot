# How to run (Windows)

The previous error happened because PowerShell/CMD tried to parse Python code lines (like `import json`) as shell commands, and the Unix-style `python - <<'PY' ... PY` here-doc doesn’t work on Windows.

## Run GUI (recommended)

### PowerShell
```powershell
.run_chatbot_fixed.ps1
```

### CMD (Command Prompt)
```bat
run_chatbot_fixed.bat
```

## What it runs
- `convo_ai_chatbot/chatbot_fixed.py`

## Technical output language
The chatbot responses are trilingual (English + Hindi + Kannada) using the logic in `convo_ai_chatbot/utils_fixed.py`.

