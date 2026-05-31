import sys
sys.path.insert(0, 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot')

from ml_predictor import predictor

# Test prediction using mlPredictor
test = 'what is computer architecture'

response, confidence, lang, intent = predictor.hybrid_predict(test)

print(f'Input: {test}')
print(f'Detected lang: {lang}')
print(f'Predicted intent: {intent}')
print(f'Confidence: {confidence:.4f}')
print(f'Response: {response[:200]}...')
