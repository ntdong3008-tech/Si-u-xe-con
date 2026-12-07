import glob, os
from pptx import Presentation
from pypdf import PdfReader

ref_dir = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo"
for p in glob.glob(os.path.join(ref_dir, "Thầy Đỉnh", "*Class_3*.pptx")):
    print("=== PPTX:", p)
    prs = Presentation(p)
    for idx, slide in enumerate(prs.slides, 1):
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                texts.append(shape.text_frame.text.strip())
            if shape.has_table:
                for row in shape.table.rows:
                    texts.append(" | ".join(c.text.strip() for c in row.cells))
        if texts:
            print(f"--- Slide {idx} ---")
            print("\n".join(t for t in texts if t))

b4 = os.path.join(ref_dir, "Thầy Đỉnh", "Bài 4.pdf")
if os.path.exists(b4):
    print("\n=== PDF:", b4)
    reader = PdfReader(b4)
    for idx, page in enumerate(reader.pages, 1):
        print(f"--- Page {idx} ---")
        print(page.extract_text())
