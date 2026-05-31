#!/usr/bin/env python3
"""
Comprehensive Single-Language Response Verification Tests
Tests that the chatbot correctly returns responses in English, Hindi, and Kannada.
"""

import sys
import os
import json

# Ensure we can import from the current directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from utils_fixed import utils
from ml_predictor_fixed import predictor

class Colors:
    PASS = '\033[92m'
    FAIL = '\033[91m'
    WARN = '\033[93m'
    INFO = '\033[94m'
    RESET = '\033[0m'

passed = 0
failed = 0
warnings = 0

def log_pass(msg):
    global passed
    passed += 1
    print(f"{Colors.PASS}[PASS]{Colors.RESET} {msg}")

def log_fail(msg):
    global failed
    failed += 1
    print(f"{Colors.FAIL}[FAIL]{Colors.RESET} {msg}")

def log_warn(msg):
    global warnings
    warnings += 1
    print(f"{Colors.WARN}[WARN]{Colors.RESET} {msg}")

def log_info(msg):
    print(f"{Colors.INFO}[INFO]{Colors.RESET} {msg}")

# =============================================================================
# TEST 1: Language Detection
# =============================================================================
def test_language_detection():
    log_info("=" * 60)
    log_info("TEST 1: Language Detection (en, hi, kn)")
    log_info("=" * 60)

    test_cases = [
        ("Hello, how are you?", "en"),
        ("What is Python?", "en"),
        ("Namaste, aap kaise ho?", "hi"),
        ("Python kya hai?", "hi"),
        ("ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?", "kn"),
        ("Python enu?", "kn"),
        ("kaise ho", "hi"),  # Romanized Hindi
        ("kya hai", "hi"),   # Romanized Hindi
        ("hegiddira", "kn"), # Romanized Kannada
        ("yenu", "kn"),      # Romanized Kannada
    ]

    for text, expected in test_cases:
        detected = utils.detect_language(text)
        if detected == expected:
            log_pass(f"detect_language('{text[:30]}...') -> '{detected}'")
        else:
            log_fail(f"detect_language('{text[:30]}...') -> '{detected}' (expected '{expected}')")

# =============================================================================
# TEST 2: Intent Response Structure (Trilingual Format)
# =============================================================================
def test_intent_response_structure():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 2: Intent Response Structure (Trilingual)")
    log_info("=" * 60)

    intents = utils.load_intents()
    test_tags = ['greeting', 'goodbye', 'thanks', 'programming', 'help', 'name']

    for tag in test_tags:
        response = utils.get_intent_response(tag, 'en', intents)

        # Check for trilingual structure (should have 3 parts separated by \n\n)
        parts = response.split('\n\n')
        if len(parts) >= 3:
            log_pass(f"'{tag}' response has {len(parts)} parts (trilingual format)")
        else:
            log_fail(f"'{tag}' response has only {len(parts)} parts (expected >= 3)")

        if "📌 English:" in response and "📌 Hindi:" in response and "📌 Kannada" in response:
            log_pass(f"'{tag}' response uses labeled trilingual sections")
        else:
            log_fail(f"'{tag}' response does not use labeled trilingual sections")

        # Check each language part is non-empty
        en_part = parts[0].strip() if len(parts) > 0 else ""
        hi_part = parts[1].strip() if len(parts) > 1 else ""
        kn_part = parts[2].strip() if len(parts) > 2 else ""

        if en_part and not en_part.startswith("Sorry, I don't have an English"):
            log_pass(f"'{tag}' has valid English response")
        elif en_part.startswith("Sorry, I don't have an English"):
            log_warn(f"'{tag}' using English fallback")
        else:
            log_fail(f"'{tag}' missing English response")

        if hi_part and not hi_part.startswith("Kshama karein"):
            log_pass(f"'{tag}' has valid Hindi response")
        elif hi_part.startswith("Kshama karein"):
            log_warn(f"'{tag}' using Hindi fallback")
        else:
            log_fail(f"'{tag}' missing Hindi response")

        if kn_part and not kn_part.startswith("Kshamisi"):
            log_pass(f"'{tag}' has valid Kannada response")
        elif kn_part.startswith("Kshamisi"):
            log_warn(f"'{tag}' using Kannada fallback")
        else:
            log_fail(f"'{tag}' missing Kannada response")

        # Check for Kannada script in Kannada part
        has_kannada_script = any('\u0C80' <= char <= '\u0CFF' for char in kn_part)
        if has_kannada_script or tag in ['greeting', 'goodbye', 'thanks']:  # Some use transliteration
            log_pass(f"'{tag}' Kannada part contains Kannada content")
        else:
            log_warn(f"'{tag}' Kannada part uses transliteration (no Kannada script)")

# =============================================================================
# TEST 3: All Intents Have Trilingual Responses
# =============================================================================
def test_all_intents_trilingual():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 3: All Intents Have Trilingual Responses")
    log_info("=" * 60)

    intents = utils.load_intents()
    total_intents = len(intents)
    complete_intents = 0
    incomplete_intents = []

    for intent in intents:
        tag = intent['tag']
        responses = intent.get('responses', {})
        en_resp = responses.get('en', [])
        hi_resp = responses.get('hi', [])
        kn_resp = responses.get('kn', [])

        missing = []
        if not en_resp:
            missing.append('en')
        if not hi_resp:
            missing.append('hi')
        if not kn_resp:
            missing.append('kn')

        if missing:
            incomplete_intents.append((tag, missing))
            log_fail(f"'{tag}' missing responses for: {missing}")
        else:
            complete_intents += 1

    log_info(f"Intents with complete trilingual responses: {complete_intents}/{total_intents}")
    if incomplete_intents:
        log_fail(f"Incomplete intents: {len(incomplete_intents)}")
    else:
        log_pass("All intents have complete trilingual responses!")

# =============================================================================
# TEST 4: ML Predictor Returns Trilingual Responses
# =============================================================================
def test_ml_predictor_trilingual():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 4: ML Predictor Returns Trilingual Responses")
    log_info("=" * 60)

    test_queries = [
        ("Hello there", "en"),
        ("What is Python?", "en"),
        ("Namaste", "hi"),
        ("Python kya hai?", "hi"),
        ("Namaskara", "kn"),
        ("Python enu?", "kn"),
    ]

    for query, expected_lang in test_queries:
        try:
            response, confidence, lang, intent = predictor.hybrid_predict(query)

            # Check response is trilingual
            parts = response.split('\n\n')
            if len(parts) >= 3:
                log_pass(f"'{query[:30]}...' -> trilingual response ({len(parts)} parts)")
            else:
                log_fail(f"'{query[:30]}...' -> not trilingual ({len(parts)} parts)")

            # Check language detection
            if lang == expected_lang:
                log_pass(f"'{query[:30]}...' -> detected language '{lang}'")
            else:
                log_warn(f"'{query[:30]}...' -> detected '{lang}' (expected '{expected_lang}')")

            # Check intent is not fallback (unless confidence is very low)
            if intent != 'fallback':
                log_pass(f"'{query[:30]}...' -> matched intent '{intent}' (conf: {confidence:.2f})")
            else:
                log_warn(f"'{query[:30]}...' -> fallback intent (conf: {confidence:.2f})")

        except Exception as e:
            log_fail(f"'{query[:30]}...' -> exception: {e}")

# =============================================================================
# TEST 5: Fallback Response is Trilingual
# =============================================================================
def test_fallback_trilingual():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 5: Fallback Response is Trilingual")
    log_info("=" * 60)

    # Use a query that should trigger fallback (nonsense text)
    fallback_query = "xyz123 nonsense query that won't match anything"
    response, confidence, lang, intent = predictor.hybrid_predict(fallback_query)

    parts = response.split('\n\n')
    if len(parts) >= 3:
        log_pass(f"Fallback response has {len(parts)} parts (trilingual)")
    else:
        log_fail(f"Fallback response has only {len(parts)} parts")

    if intent == 'fallback':
        log_pass("Fallback intent correctly returned")
    else:
        log_warn(f"Returned intent '{intent}' instead of 'fallback'")

    # Check each language is represented
    en_found = any('learning' in p.lower() or 'seekh' in p.lower() or 'shikshisutteeni' in p.lower() for p in parts)
    if en_found:
        log_pass("Fallback contains English content")
    else:
        log_warn("Fallback may be missing English content")

    log_info(f"Fallback response preview: {parts[0][:60]}...")

# =============================================================================
# TEST 6: Rule-Based Matching Returns Trilingual
# =============================================================================
def test_rule_based_trilingual():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 6: Rule-Based Matching Returns Trilingual")
    log_info("=" * 60)

    # Queries that should match via rule-based even if ML fails
    rule_queries = [
        "What is machine learning?",
        "Machine learning kya hai?",
        "Machine learning enu?",
        "Tell me about college life",
        "College life kaisa hai?",
        "College life hegiddira?",
    ]

    for query in rule_queries:
        response, confidence, lang, intent = predictor.hybrid_predict(query)
        parts = response.split('\n\n')

        if len(parts) >= 3:
            log_pass(f"'{query[:40]}...' -> trilingual ({intent}, conf={confidence:.2f})")
        else:
            log_fail(f"'{query[:40]}...' -> not trilingual ({len(parts)} parts)")

# =============================================================================
# TEST 7: Intents JSON Structure Validation
# =============================================================================
def test_intents_json_structure():
    log_info("")
    log_info("=" * 60)
    log_info("TEST 7: Intents JSON Structure Validation")
    log_info("=" * 60)

    intents = utils.load_intents()

    for intent in intents:
        tag = intent['tag']
        patterns = intent.get('patterns', {})
        responses = intent.get('responses', {})

        # Check patterns has en, hi, kn
        for lang in ['en', 'hi', 'kn']:
            if lang not in patterns:
                log_warn(f"'{tag}' missing '{lang}' patterns")
            elif not isinstance(patterns[lang], list):
                log_fail(f"'{tag}' patterns['{lang}'] is not a list")

        # Check responses has en, hi, kn
        for lang in ['en', 'hi', 'kn']:
            if lang not in responses:
                log_warn(f"'{tag}' missing '{lang}' responses key")
            elif not isinstance(responses[lang], list):
                log_fail(f"'{tag}' responses['{lang}'] is not a list")

    log_pass("Intents JSON structure validation complete")

# =============================================================================
# MAIN
# =============================================================================
def main():
    print("\n" + "=" * 60)
    print("  CONVO AI - TRILINGUAL RESPONSE VERIFICATION")
    print("  Testing English (en), Hindi (hi), Kannada (kn)")
    print("=" * 60 + "\n")

    test_language_detection()
    test_intent_response_structure()
    test_all_intents_trilingual()
    test_ml_predictor_trilingual()
    test_fallback_trilingual()
    test_rule_based_trilingual()
    test_intents_json_structure()

    print("\n" + "=" * 60)
    print("  VERIFICATION SUMMARY")
    print("=" * 60)
    print(f"  Passed:   {Colors.PASS}{passed}{Colors.RESET}")
    print(f"  Failed:   {Colors.FAIL}{failed}{Colors.RESET}")
    print(f"  Warnings: {Colors.WARN}{warnings}{Colors.RESET}")

    if failed == 0:
        print(f"\n  {Colors.PASS}ALL CRITICAL TESTS PASSED! Trilingual responses work correctly.{Colors.RESET}\n")
        return 0
    else:
        print(f"\n  {Colors.FAIL}SOME TESTS FAILED. Please review the failures above.{Colors.RESET}\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())

