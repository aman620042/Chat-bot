import json
from pathlib import Path

base_path = Path(__file__).resolve().parent / 'intents.json'
patch_path = Path(__file__).resolve().parent / 'intents_dbms_sql_patch.json'

base = json.loads(base_path.read_text(encoding='utf-8'))
patch = json.loads(patch_path.read_text(encoding='utf-8'))

by_tag = {item.get('tag'): item for item in base if item.get('tag')}

added = 0
updated = 0

for item in patch:
    tag = item.get('tag')
    if not tag:
        continue
    if tag in by_tag:
        by_tag[tag] = item
        updated += 1
    else:
        by_tag[tag] = item
        added += 1

out = list(by_tag.values())
base_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'Merged intents. added={added}, updated={updated}, total={len(out)}')

