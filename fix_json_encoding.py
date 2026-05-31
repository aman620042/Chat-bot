import json
import re

# Try to load with error handling
input_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents.json'
output_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents_fixed.json'

try:
    # First, read as raw bytes and fix encoding issues
    with open(input_path, 'rb') as f:
        raw = f.read()
    
    # Replace invalid bytes
    # Decode with errors='replace' to handle invalid bytes
    content = raw.decode('utf-8', errors='replace')
    
    # Try to load the JSON
    data = json.loads(content)
    print(f"Successfully loaded {len(data)} intents")
    print("Tags:", [i['tag'] for i in data])
    
    # Save fixed version
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Saved fixed intents to {output_path}")
    
except Exception as e:
    print(f"Error: {e}")
    # Try alternative: find position and examine
    try:
        with open(input_path, 'rb') as f:
            raw = f.read()
        # Find position 584 (error location)
        print(f"Bytes around 580-620: {raw[580:620]}")
    except Exception as e2:
        print(f"Also error: {e2}")
