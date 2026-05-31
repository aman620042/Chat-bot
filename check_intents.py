import json
data = json.load(open('c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents.json', encoding='utf-8'))
print('Total intents in JSON:', len(data))
print('Intent tags:', [i['tag'] for i in data])
