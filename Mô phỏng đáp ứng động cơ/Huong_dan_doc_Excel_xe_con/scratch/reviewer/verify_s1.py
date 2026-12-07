import fitz

def check_txt_page(path, page_num, marker='page'):
    with open(path, encoding='utf-8', errors='ignore') as f:
        txt = f.read()
    key = f"=== {marker} {page_num} ==="
    idx = txt.find(key)
    if idx == -1:
        return f"NOT FOUND: {key} in {path}"
    nxt = txt.find("=== ", idx + len(key))
    chunk = txt[idx:nxt if nxt != -1 else idx+1500]
    return chunk[:700]

print("--- 1. DEBAI p.1 ---")
print(check_txt_page('data/text/DEBAI.txt', 1))

print("\n--- 2. SCURVE p.3 ---")
print(check_txt_page('data/text/SCURVE.txt', 3))

print("\n--- 3. SCURVE-SIM p.3, 4, 5, 6, 7, 8 ---")
for p in [3,4,5,6,7,8]:
    print(f"[p.{p}]", check_txt_page('data/text/SCURVE-SIM.txt', p)[:450])

print("\n--- 4. DINH-B4 p.43 ---")
print(check_txt_page('data/text/DINH-B4.txt', 43))

print("\n--- 5. DINH-B23 p.3 ---")
print(check_txt_page('data/text/DINH-B23.txt', 3))

print("\n--- 6. BTL-N4 p.21 ---")
print(check_txt_page('data/text/BTL-N4.txt', 21))

print("\n--- 7. SLIDE-NHOM s.5, 7, 26, 39 ---")
for s in [5, 7, 26, 39]:
    print(f"[s.{s}]", check_txt_page('data/text/SLIDE-NHOM.txt', s, 'slide')[:350])
