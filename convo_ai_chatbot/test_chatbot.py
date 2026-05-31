import json
import random
import re
import sys
import os

# Ensure imports work from current directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from utils_fixed import utils
from ml_predictor_fixed import predictor

# Load intents from JSON file
def load_intents():
    # Use the same intents file as the chatbot system modules
    with open('intents_fixed.json', 'r', encoding='utf-8') as f:
        return json.load(f)



# Clean text for better matching
def clean_text(text):
    text = text.lower().strip()
    text = re.sub(r'[?!.,;:]', '', text)
    return text

# Detect language from user input
def detect_language(text):
    text = text.lower().strip()
    if any('\u0900' <= char <= '\u097F' for char in text):
        return 'hi'
    elif any('\u0C80' <= char <= '\u0CFF' for char in text):
        return 'kn'
    return 'en'

# Get response for user message (legacy single-language)
def get_response(message, intents):
    message_clean = clean_text(message)
    detected_lang = detect_language(message)
    message_words = set(message_clean.split())

    best_match = None
    best_score = 0

    for intent in intents:
        patterns = intent.get('patterns', {})

        for lang in ['en', 'hi', 'kn']:
            lang_patterns = patterns.get(lang, [])
            if isinstance(lang_patterns, list):
                for pattern in lang_patterns:
                    pattern_clean = clean_text(pattern)
                    pattern_words = set(pattern_clean.split())

                    if message_words and pattern_words:
                        overlap = len(message_words & pattern_words)
                        total = len(message_words | pattern_words)
                        score = overlap / total if total > 0 else 0

                        if score > best_score and score >= 0.3:
                            best_score = score
                            best_match = intent

    if best_match:
        responses = best_match.get('responses', {}).get(detected_lang, [])
        if isinstance(responses, list) and responses:
            return random.choice(responses)

    fallback = {
        'en': "I'm not sure about that. Could you rephrase?",
        'hi': "Mujhe samajh nahi aaya. Kya aap phir se kah sakte ho?",
        'kn': "ನಾನು ಅರ್ಥ ಅಗಲೆ. ನಿಮ್ ಭಾಷಾ ಪುನಃ ಹೇಳಿ?"
    }
    return fallback.get(detected_lang, fallback['en'])

# NEW: Test trilingual responses using actual system modules
def test_trilingual_responses():
    intents = utils.load_intents()

    print("\n" + "=" * 60)
    print("TRILINGUAL RESPONSE VERIFICATION")
    print("=" * 60)

    test_cases = [
        # (query, expected_lang, description)
        ("Hello there", "en", "English greeting"),
        ("Namaste", "hi", "Hindi greeting"),
        ("Namaskara", "kn", "Kannada greeting"),
        ("What is Python?", "en", "English programming query"),
        ("Python kya hai?", "hi", "Hindi programming query"),
        ("Python enu?", "kn", "Kannada programming query"),
        ("Thank you", "en", "English thanks"),
        ("Dhanyavaad", "hi", "Hindi thanks"),
        ("धन्यवाद", "hi", "Devanagari Hindi thanks"),
    ]

    all_passed = True
    for query, expected_lang, desc in test_cases:
        response, confidence, lang, intent = predictor.hybrid_predict(query)

        # Check trilingual format
        parts = response.split('\n\n')
        is_trilingual = len(parts) >= 3

        # Check language
        lang_ok = (lang == expected_lang)

        status = "PASS" if is_trilingual and lang_ok else "FAIL"
        if status == "FAIL":
            all_passed = False

        print(f"\n[{status}] {desc}")
        print(f"  Query: '{query}'")
        print(f"  Detected lang: {lang} (expected: {expected_lang})")
        print(f"  Intent: {intent} (confidence: {confidence:.2f})")
        print(f"  Trilingual: {'Yes' if is_trilingual else 'NO'} ({len(parts)} parts)")
        print(f"  EN: {parts[0][:60]}...")
        if len(parts) > 1:
            print(f"  HI: {parts[1][:60]}...")
        if len(parts) > 2:
            print(f"  KN: {parts[2][:60]}...")

    print("\n" + "=" * 60)
    if all_passed:
        print("ALL TRILINGUAL TESTS PASSED!")
    else:
        print("SOME TRILINGUAL TESTS FAILED - see details above")
    print("=" * 60 + "\n")
    return all_passed

# Test the new intents
if __name__ == "__main__":
    intents = load_intents()

    # Test daily life conversations
    test_messages = [
        "How's your day?",
        "What do you do daily?",
        "Tell me about your routine",
        "What are your hobbies?",
        "How do you spend your free time?",
        "Tell me about college life",
        "What's college like?",
        "College routine",
        "College friends",
        "Campus life"
    ]

    print("Testing legacy single-language intents:")
    print("=" * 50)

    for msg in test_messages:
        response = get_response(msg, intents)
        print(f"User: {msg}")
        print(f"Bot: {response}")
        print("-" * 30)

    # Run trilingual verification
    trilingual_ok = test_trilingual_responses()

    sys.exit(0 if trilingual_ok else 1)
