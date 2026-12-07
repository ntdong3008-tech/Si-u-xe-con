import glob, os

for root, dirs, files in os.walk('../Tài liệu tham khảo'):
    for f in files:
        print("REF:", os.path.join(root, f))

with open('data/text/Vector Control of Three-Phase AC Machines_874165.txt', encoding='utf-8', errors='ignore') as f:
    txt = f.read()
pages = txt.split('=== page ')
for p in pages:
    if 'nameplate' in p.lower() or ('leakage' in p.lower() and 'cos' in p.lower() and 'slip' in p.lower()):
        print("--- MATCH IN QUANG-VEC-EN page", p[:400])
