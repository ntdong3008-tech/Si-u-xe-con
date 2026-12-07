import pymupdf

doc2 = pymupdf.open('../Tài liệu tham khảo/Ebook Truyền điện động thông minh_1024027.pdf')
for p in [183, 184]:
    doc2[p-1].get_pixmap(dpi=130).save(f'scratch/reviewer/quang_tdd_pdf{p}.png')

with open('data/text/Vector Control of Three-Phase AC Machines_874165.txt', encoding='utf-8', errors='ignore') as f:
    txt = f.read()
for p in [197, 215, 216, 217, 270]:
    key = f"=== page {p} ==="
    idx = txt.find(key)
    print(txt[idx:idx+450])

# Also render figure pages of build/c2/texput.pdf and build/c3/texput.pdf
c2 = pymupdf.open('../build/c2/texput.pdf')
print("c2 pages:", len(c2))
for p in [1, 2, 10, 14]:
    if p <= len(c2):
        c2[p-1].get_pixmap(dpi=130).save(f'scratch/reviewer/c2_p{p}.png')

c3 = pymupdf.open('../build/c3/texput.pdf')
print("c3 pages:", len(c3))
for p in [1, 5, 7]:
    if p <= len(c3):
        c3[p-1].get_pixmap(dpi=130).save(f'scratch/reviewer/c3_p{p}.png')
