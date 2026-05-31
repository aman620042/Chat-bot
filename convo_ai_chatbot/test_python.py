from ml_predictor_fixed import predictor
user_input = "what is python"
response, conf, lang, intent = predictor.hybrid_predict(user_input)
print(f"Input: {user_input}")
print(f"Response: {response[:100]}...")
print(f"Confidence: {conf:.2f}, Intent: {intent}, Lang: {lang}")

