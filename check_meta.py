import pickle
import os

meta_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/model_meta.pkl'
if os.path.exists(meta_path):
    meta = pickle.load(open(meta_path, 'rb'))
    print('Words count:', len(meta.get('words', [])))
    print('Classes:', meta.get('classes', []))
else:
    print('No meta file found at:', meta_path)
