import pymupdf
for name, pages in [('c2', [1, 2, 10, 14]), ('c3', [1, 5, 7])]:
    doc = pymupdf.open(f'build/{name}/texput.pdf')
    print(f"{name} pages: {len(doc)}")
    for p in pages:
        if p <= len(doc):
            doc[p-1].get_pixmap(dpi=130).save(f'scratch/reviewer/{name}_p{p}.png')
