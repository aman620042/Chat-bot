#!/usr/bin/env python3
"""Single-language response verification.

Requirement:
- English technical questions -> English only
- Hindi technical questions -> Hindi only
- Kannada technical questions -> Kannada only

This test focuses on ML-hybrid predictor output.
"""

import sys
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from ml_predictor_fixed import predictor


def has_kannada_script(s: str) -> bool:
    return any('\u0C80' <= ch <= '\u0CFF' for ch in s)


def main() -> int:
    cases = [
        ("what is dbms", "en"),
        ("dbms kya hai", "hi"),
        ("dbms enu?", "kn"),
        ("what is sql", "en"),
        ("sql kya hai", "hi"),
        ("sql enu?", "kn"),
        ("what is machine learning", "en"),
        ("machine learning kya hai", "hi"),
        ("machine learning enu?", "kn"),
    ]

    all_passed = True

    for query, expected in cases:
        response, confidence, lang, intent = predictor.hybrid_predict(query)

        # Basic language assertion using returned lang from model
        lang_ok = (lang == expected)

        # Additional script check for Kannada
        if expected == 'kn' and not has_kannada_script(response):
            print(f"[FAIL] {query} -> expected Kannada script in response. lang={lang}, intent={intent}")
            all_passed = False
            continue

        # Single-language check: response should not contain all three labeled parts
        lower = response.lower()
        multi_lang_markers = ('english:' in lower and 'hindi:' in lower and 'kannada' in lower)
        if multi_lang_markers:
            print(f"[FAIL] {query} -> response contains trilingual markers. response=" + response[:120])
            all_passed = False
            continue

        status = "PASS" if lang_ok else "FAIL"
        print(f"[{status}] {query} -> lang={lang} expected={expected} intent={intent} conf={confidence:.2f} | resp_preview={response[:60].replace('\n',' ')}")
        if not lang_ok:
            all_passed = False

    if all_passed:
        print("ALL SINGLE-LANGUAGE TESTS PASSED")
        return 0

    print("SOME SINGLE-LANGUAGE TESTS FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())

