import pymupdf

# Render TCVN4244 PDF pages 11, 96, 105 (0-indexed: 10, 95, 104)
doc1 = pymupdf.open('../Tài liệu tham khảo/tcvn-4244-2005.pdf')
for p in [11, 96, 105]:
    pix = doc1[p-1].get_pixmap(dpi=130)
    pix.save(f'scratch/reviewer/tcvn_p{p}.png')

# Check QUANG-TDD around 177-180 (check PDF page count & render 178)
doc2 = pymupdf.open('../Tài liệu tham khảo/Ebook Truyền điện động thông minh_1024027.pdf')
print("QUANG-TDD pages:", len(doc2))
for p in [178, 179]:
    pix = doc2[p-1].get_pixmap(dpi=130)
    pix.save(f'scratch/reviewer/quang_tdd_p{p}.png')
print("Rendered PNGs successfully")
