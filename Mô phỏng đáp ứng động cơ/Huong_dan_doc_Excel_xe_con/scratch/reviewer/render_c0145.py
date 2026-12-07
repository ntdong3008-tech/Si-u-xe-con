import pymupdf
for name in ['c0', 'c1', 'c4', 'c5']:
    d = pymupdf.open(f'build/{name}/texput.pdf')
    print(f"{name} pages: {len(d)}")
    for p in range(1, len(d)+1):
        d[p-1].get_pixmap(dpi=105).save(f'scratch/reviewer/{name}_p{p}.png')
