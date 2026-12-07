for fname, pages in [
    ('data/text/SCURVE-SIM.txt', [9, 10, 11, 12]),
    ('data/text/SCURVE.txt', [2, 3]),
    ('data/text/DINH-TC.txt', [23]),
    ('data/text/DINH-B23.txt', [4]),
    ('data/text/DINH-B3.txt', [5, 6, 18]),
]:
    print(f"================ {fname} ================")
    with open(fname, encoding='utf-8') as f:
        txt = f.read()
    parts = txt.split('=== ')
    for p in parts:
        for pg in pages:
            if p.startswith(f"page {pg} ===") or p.startswith(f"slide {pg} ==="):
                print("=== " + p[:900])
