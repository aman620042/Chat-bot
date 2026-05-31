import os
import sys

# Make retrain runnable from any working directory.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

# train_chatbot.py is a script (not a reusable function). Importing it runs training.
# Keep this wrapper so older commands like `python retrain.py` still work.
import train_chatbot  # noqa: F401


