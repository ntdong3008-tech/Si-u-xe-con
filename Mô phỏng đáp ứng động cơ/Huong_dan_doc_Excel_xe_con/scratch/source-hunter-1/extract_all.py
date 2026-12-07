import os
import json
from pathlib import Path
import pymupdf
from pptx import Presentation

BASE = Path(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ")
REF_DIR = BASE / "Tài liệu tham khảo"
OUT_DIR = BASE / "Huong_dan_doc_Excel_xe_con" / "data" / "text"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DOCS = [
    ("DINH-B1", REF_DIR / "Thầy Đỉnh" / "Bài 1.pdf"),
    ("DINH-B21", REF_DIR / "Thầy Đỉnh" / "Bài 2.1.pdf"),
    ("DINH-B22", REF_DIR / "Thầy Đỉnh" / "Bài 2.2.pdf"),
    ("DINH-B23", REF_DIR / "Thầy Đỉnh" / "Bài 2.3.pdf"),
    ("DINH-B3", REF_DIR / "Thầy Đỉnh" / "Bài 3.pdf"),
    ("DINH-B4", REF_DIR / "Thầy Đỉnh" / "Bài 4.pdf"),
    ("DINH-C1", REF_DIR / "Thầy Đỉnh" / "Class_1_Introduction.pptx"),
    ("DINH-C2", REF_DIR / "Thầy Đỉnh" / "Class_2_Elevator.pptx"),
    ("DINH-C3", REF_DIR / "Thầy Đỉnh" / "Class_3_AC_Motor_Drive.pptx"),
    ("DINH-TC", REF_DIR / "Thầy Đỉnh" / "TIÊU CHUẨN VN VÀ QUỐC TẾ.pdf"),
    ("BTL-N4", REF_DIR / "02_HUST_BTL_Mau_Nhom4_Thiet_Ke_Truyen_Dong_Dien.pdf"),
    ("BTL-N2", REF_DIR / "Bản sao của [NHÓM 2] Thiết kế truyền động xe con cầu trục 2.pptx.pdf"),
    ("DEBAI", REF_DIR / "De bai tap dai 2023.1 1.pdf"),
    ("NANGHA", REF_DIR / "Giáo trình máy và thiết bị nâng hạ.pdf"),
    ("CAUTRUC-THO", REF_DIR / "Thiết kế cầu trục dầm đôi_Thổ.pdf"),
    ("TCVN4244", REF_DIR / "tcvn-4244-2005.pdf"),
    ("SCURVE", REF_DIR / "S-curve.pdf"),
    ("SCURVE-SIM", REF_DIR / "S-curve-simulation.pdf"),
    ("SLIDE-NHOM", BASE / "Siêu xe con.pptx"),
]


def extract_shape_text(shape, lines):
    if shape.has_text_frame:
        for p in shape.text_frame.paragraphs:
            t = p.text.strip()
            if t:
                lines.append(t)
    if shape.has_table:
        for row in shape.table.rows:
            cells = [c.text.strip().replace("\n", " / ") for c in row.cells]
            lines.append(" | ".join(cells))
    if hasattr(shape, "shapes"):
        for sub in shape.shapes:
            extract_shape_text(sub, lines)


def extract_pptx(path: Path):
    prs = Presentation(str(path))
    parts = []
    total_chars = 0
    for idx, slide in enumerate(prs.slides, start=1):
        lines = []
        for shape in slide.shapes:
            extract_shape_text(shape, lines)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                lines.append(f"[NOTES] {notes}")
        body = "\n".join(lines)
        total_chars += len(body)
        parts.append(f"=== slide {idx} ===\n{body}\n")
    return "\n".join(parts), len(prs.slides), total_chars, 0


def extract_pdf(path: Path):
    doc = pymupdf.open(str(path))
    parts = []
    total_chars = 0
    empty_pages = 0
    for idx, page in enumerate(doc, start=1):
        txt = page.get_text("text").strip()
        if len(txt) < 20:
            empty_pages += 1
        total_chars += len(txt)
        parts.append(f"=== page {idx} ===\n{txt}\n")
    n_pages = len(doc)
    doc.close()
    return "\n".join(parts), n_pages, total_chars, empty_pages


summary = []
for key, path in DOCS:
    if not path.exists():
        summary.append({"key": key, "file": str(path), "error": "NOT FOUND"})
        continue
    ext = path.suffix.lower()
    if ext == ".pdf":
        text, pages, chars, empty = extract_pdf(path)
        kind = "scan" if (pages > 0 and empty / pages > 0.7 and chars / max(pages, 1) < 100) else "pdf-text"
    elif ext == ".pptx":
        text, pages, chars, empty = extract_pptx(path)
        kind = "pptx"
    else:
        continue
    out_file = OUT_DIR / f"{key}.txt"
    out_file.write_text(text, encoding="utf-8")
    summary.append({
        "key": key,
        "name": path.name,
        "kind": kind,
        "pages_or_slides": pages,
        "total_chars": chars,
        "low_text_pages": empty,
        "out": out_file.name,
    })

print(json.dumps(summary, ensure_ascii=False, indent=2))
