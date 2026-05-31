import json
import re

input_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents.json'
output_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents_fixed.json'

print("=== Fix intents.json - Fix missing commas between objects ===")

# Read as text
with open(input_path, 'r', encoding='utf-8', errors='replace') as f:
    content = f.read()

# Fix: "}  {" -> "}, {" (missing comma between array elements)
# Pattern: closing brace followed by whitespace and opening brace
content_fixed = re.sub(r'(\}\s+)(\{)', r'\1,\2', content)

# Also fix "}\n  {" pattern
content_fixed = re.sub(r'\}\n\s*\{', '},\n{', content_fixed)

try:
    data = json.loads(content_fixed)
    print(f"Fixed! JSON has {len(data)} intents")
    print("Tags:", [i['tag'] for i in data])
    
    # Save
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Saved to {output_path}")
    
except json.JSONDecodeError as e:
    print(f"Still error: {e.msg} at position {e.pos}")
    print(f"Context: ...{content_fixed[max(0, e.pos-50):e.pos+50]}...")
