import fitz, os

out_dir = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\scratch\writer-3\renders"
os.makedirs(out_dir, exist_ok=True)

for ch in ["c4", "c5"]:
    pdf_path = rf"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\build\{ch}\texput.pdf"
    doc = fitz.open(pdf_path)
    print(f"{ch}: {len(doc)} pages")
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(dpi=130)
        pix.save(os.path.join(out_dir, f"{ch}_p{i:02d}.png"))
