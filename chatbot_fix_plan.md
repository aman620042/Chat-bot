# Chatbot Fix Plan

## Issues Identified:
1. intents.json has encoding issues (corrupted bytes at position 584)
2. ML model trained on only 28 intents but intents.json has 68+ intents
3. Model needs retraining to recognize all intents

## Fix Steps:
1. [TODO] Fix intents.json encoding issues and validate JSON
2. [TODO] Retrain ML model with all intents
3. [TODO] Test chatbot to verify correct responses
