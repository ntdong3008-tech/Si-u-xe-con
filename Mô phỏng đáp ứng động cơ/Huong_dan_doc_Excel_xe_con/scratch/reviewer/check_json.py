import json
with open('data/excel_dump.json', encoding='utf-8') as f:
    d = json.load(f)
print("Top keys:", list(d.keys()))
if 'summary' in d:
    print("Summary:", d['summary'])
for k in d:
    if isinstance(d[k], list):
        print(k, len(d[k]), "sample:", d[k][0] if d[k] else None)
    elif isinstance(d[k], dict):
        print(k, len(d[k]), "keys:", list(d[k].keys())[:10])
