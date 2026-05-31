import json
import re
from pathlib import Path

input_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents.json'
output_path = 'c:/Users/Dell/OneDrive/Desktop/chatbot/convo_ai_chatbot/intents_fixed.json'

print("=== Fix intents.json JSON errors ===")

# Read as text with error handling 
with open(input_path, 'r', encoding='utf-8', errors='replace') as f:
    content = f.read()

print(f"File length: {len(content)} chars")

# Try simple parse first
try:
    data = json.loads(content)
    print(f"Valid JSON: {len(data)} intents")
except json.JSONDecodeError as e:
    print(f"JSON Error at pos {e.pos}: {e.msg}")
    print(f"Context: ...{content[max(0, e.pos-40):e.pos+40]}...")
    
    # Fix common JSON issues in text
    # Fix: missing comma between array elements
    # Pattern: "} ... {" should be "}, {"
    content_fixed = content
    
    # Find positions around error
    start_ctx = max(0, e.pos - 100)
    end_ctx = min(len(content_fixed), e.pos + 100)
    ctx = content_fixed[start_ctx:end_ctx]
    print(f"\nContext around error:\n{ctx}")
    
    # Try to fix by identifying missing delimiters
    # Replace } { with }, {
    import re
    # This pattern often fixes JSON
    content_fixed = re.sub(r'("\s*\}\s*)(\{)', r'\1,\2', content_fixed)
    
    try:
        data = json.loads(content_fixed)
        print(f"Fixed JSON: {len(data)} intents")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Saved to {output_path}")
    except json.JSONDecodeError as e2:
        print(f"Still invalid: {e2.msg} at {e2.pos}")
        # More targeted fix needed
