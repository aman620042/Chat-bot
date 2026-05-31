# TODO - Language-based Technical Response + Intent Handling

## Goal
When user asks a technical question:
- English question -> reply in English
- Hindi question -> reply in Hindi
- Kannada question -> reply in Kannada

Also ensure the technical intent is present/added in the appropriate intents JSON (as per your requirement).

## Plan
1. Inspect how current code chooses language & returns responses.
   - Files: `convo_ai_chatbot/utils_fixed.py`, `convo_ai_chatbot/ml_predictor_fixed.py`, and `convo_ai_chatbot/chatbot*.py`
2. Change response builder so it returns **only one language** (EN/HI/KN) instead of the current trilingual combined output.
3. Add/update utility for language selection:
   - Detect language from input
   - If intent is technical, return matching language response only
4. Ensure `intents_technical.json` (and/or merged intents file) is used for technical subjects.
   - Confirm where `intents.json` is loaded from.
5. Update tests (`test_trilingual.py` or create new tests) to verify single-language output.
6. Run quick test scripts: `python test_trilingual.py` and/or project test runner.

