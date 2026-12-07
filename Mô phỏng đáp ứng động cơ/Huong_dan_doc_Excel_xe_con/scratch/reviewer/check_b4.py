with open('data/text/DINH-B4.txt', encoding='utf-8') as f:
    txt = f.read()
for p in txt.split('=== page '):
    if any(k in p.lower() for k in ['bám', 'vòng tròn', 'chopper', 'hãm', 'điện trở', 'i0', 'rh']):
        print("=== page " + p[:600])
