import sys
import fitz  # pymupdf


def main():
    pdf_path = sys.argv[1]
    out_dir = sys.argv[2]
    doc = fitz.open(pdf_path)
    print(f"Pages: {len(doc)}")
    for i, page in enumerate(doc):
        text = page.get_text("text")
        has_replacement = "\ufffd" in text
        print(f"--- Page {i+1} (chars={len(text)}, replacement_char={has_replacement}) ---")
        fonts = page.get_fonts()
        print("  Fonts:", [f[3] for f in fonts])
        pix = page.get_pixmap(dpi=150)
        pix.save(f"{out_dir}/page_{i+1}.png")


if __name__ == "__main__":
    main()
