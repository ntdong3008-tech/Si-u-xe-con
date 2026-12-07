import pymupdf
doc = pymupdf.open('../Tài liệu tham khảo/Trang_bi_dien_dien_tu_va_tu_dong_hoa_cau_truc_va_can_truc.pdf')
for p in [18, 47, 50]:
    doc[p-1].get_pixmap(dpi=120).save(f'scratch/reviewer/khanh_pdf{p}.png')

# Re-render updated c2 and c3 figure pages
for name in ['c2', 'c3']:
    d = pymupdf.open(f'build/{name}/texput.pdf')
    print(f"Updated {name} pages: {len(d)}")
    for p in range(1, len(d)+1):
        d[p-1].get_pixmap(dpi=110).save(f'scratch/reviewer/{name}_new_p{p}.png')
