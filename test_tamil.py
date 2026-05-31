# Test script for Tamil language detection
import sys
sys.path.insert(0, 'convo_ai_chatbot')
from utils_fixed import utils

print("Testing language detection:")
print("=" * 50)

# Test Tamil script detection
tests = [
    ("வணக்கம்", "Tamil script"),
    ("vanakkam", "Romanized Tamil"),
    ("नमस्ते", "Hindi Devanagari"),
    ("ನಮಸ್ಕಾರ", "Kannada script"),
    ("Hello", "English"),
    ("kaise ho", "Romanized Hindi"),
    ("nanu", "Romanized Kannada")
]

for text, desc in tests:
    lang = utils.detect_language(text)
    print(f"{desc}: '{text}' -> {lang}")

# Test response generation
print("\n" + "=" * 50)
print("Testing Tamil response generation:")
intents = utils.load_intents()
response = utils.get_intent_response("greeting", "ta", intents, "vanakkam")
print(f"Tamil response: {response[:100]}...")

print("\nDone!")
