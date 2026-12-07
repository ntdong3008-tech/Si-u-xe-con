import re
from pathlib import Path

ROOT = Path(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con")
REF_KEYS = ROOT / "data" / "ref_keys.md"
SRC1 = ROOT / "data" / "sources_1.md"
SRC2 = ROOT / "data" / "sources_2.md"
REFS_BIB = ROOT / "tex" / "refs.bib"
APP_A = ROOT / "tex" / "appendix_a.tex"


def split_md_row(line: str):
    """Split a markdown table row on unescaped | outside $...$ and `...`."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    parts = []
    cur = []
    in_math = False
    in_code = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
            cur.append(ch)
        elif ch == "$" and not in_code:
            in_math = not in_math
            cur.append(ch)
        elif ch == "|" and not in_math and not in_code:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    parts.append("".join(cur).strip())
    return parts


def parse_md_table_rows(text):
    rows = []
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        parts = split_md_row(s)
        if len(parts) < 5:
            continue
        if parts[0].startswith("---") or parts[0] in ("Khóa", "Mã", "Phân loại", "Nhóm mã (`formula_catalog.md`)"):
            continue
        rows.append(parts)
    return rows


def fix_math_segment(tok: str) -> str:
    # Replace unicode math symbols safely (using \ensuremath for symbols that may appear inside \text{...})
    tok = tok.replace("·", r"\ensuremath{\cdot}").replace("×", r"\ensuremath{\times}")
    tok = tok.replace("−", "-").replace("–", "-")
    tok = tok.replace("≤", r"\le ").replace("≥", r"\ge ").replace("÷", r"\div ")
    tok = tok.replace("√", r"\sqrt").replace("⇒", r"\Rightarrow ").replace("⟹", r"\implies ")
    tok = tok.replace("≈", r"\approx ").replace("≠", r"\ne ").replace("±", r"\pm ")
    tok = tok.replace("Ω", r"\ensuremath{\Omega}").replace("°", r"^\circ ").replace("Σ", r"\Sigma ")
    tok = tok.replace("η", r"\eta ").replace("δ", r"\delta ").replace("φ", r"\varphi ")
    tok = tok.replace("ω", r"\omega ").replace("ρ", r"\rho ").replace("λ", r"\lambda ")
    tok = tok.replace("σ", r"\sigma ").replace("θ", r"\theta ").replace("μ", r"\mu ")
    tok = tok.replace("α", r"\alpha ").replace("β", r"\beta ").replace("ε", r"\varepsilon ")
    tok = tok.replace("π", r"\pi ").replace("Δ", r"\Delta ")
    # Wrap bare Vietnamese non-ASCII words/letters inside math mode (not inside \text{...}) in \text{...}
    vn_chars = "àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ"
    parts = re.split(r"(\\text\{[^}]*\}|\\operatorname\{[^}]*\})", tok)
    fixed = []
    for j, p in enumerate(parts):
        if j % 2 == 1:
            fixed.append(p)
        else:
            p = re.sub(rf"([A-Za-z0-9]*[{vn_chars}][A-Za-z0-9{vn_chars}]*)", r"\\text{\1}", p)
            fixed.append(p)
    return "".join(fixed)


def latex_escape_plain(s: str) -> str:
    """Escape LaTeX specials outside $...$ math segments and strip markdown backticks."""
    s = s.replace("`", "")
    tokens = re.split(r"(\$[^$]+\$)", s)
    out = []
    for i, tok in enumerate(tokens):
        if i % 2 == 1:
            out.append(fix_math_segment(tok))
        else:
            # Protect URLs before escaping
            url_tokens = re.split(r"(https?://[^\s\),;]+)", tok)
            piece_out = []
            for k, u in enumerate(url_tokens):
                if k % 2 == 1:
                    piece_out.append(r"\url{" + u + "}")
                else:
                    u = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", u)
                    u = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\\emph{\1}", u)
                    u = u.replace("\\", r"\textbackslash ")
                    u = u.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
                    u = u.replace("→", r"$\to$").replace("⇒", r"$\Rightarrow$")
                    u = u.replace("≤", r"$\le$").replace("≥", r"$\ge$").replace("±", r"$\pm$")
                    u = u.replace("≈", r"$\approx$").replace("×", r"$\times$").replace("·", r"$\cdot$")
                    u = u.replace("÷", r"$\div$").replace("°", r"$^\circ$").replace("Ω", r"$\Omega$")
                    u = u.replace("−", "-")
                    piece_out.append(u)
            out.append("".join(piece_out))
    return "".join(out)


def parse_sources_1():
    data = {}
    for parts in parse_md_table_rows(SRC1.read_text(encoding="utf-8")):
        if len(parts) < 7:
            continue
        code = parts[0].strip("` ")
        if not re.fullmatch(r"F-[A-Z]{2}-\d{2}", code):
            continue
        lvl = parts[1].strip("` []")
        key = parts[2].strip()
        page = parts[3].strip()
        ct = parts[4].strip()
        quote = parts[5].strip()
        note = parts[6].strip()
        data[code] = {
            "lvl": lvl,
            "key": key,
            "page": page,
            "ct": ct,
            "quote": quote,
            "note": note,
        }
    return data


def parse_sources_2():
    data = {}
    for parts in parse_md_table_rows(SRC2.read_text(encoding="utf-8")):
        if len(parts) < 6:
            continue
        code = parts[0].strip("` ")
        if not re.fullmatch(r"F-[A-Z]{2}-\d{2}", code):
            continue
        lvl = parts[1].strip("` []")
        key = parts[2].strip()
        page = parts[3].strip()
        quote = parts[4].strip()
        note = parts[5].strip()
        data[code] = {
            "lvl": lvl,
            "key": key,
            "page": page,
            "quote": quote,
            "note": note,
        }
    return data


def build_refs_bib():
    rows = parse_md_table_rows(REF_KEYS.read_text(encoding="utf-8"))
    entries = []
    seen = set()
    for parts in rows:
        raw_key = parts[0].strip("` ")
        # Handle alias like "SIEMENS-SIMOCRANE (hoặc SIMOCRANE)"
        key = raw_key.split()[0].strip("` ")
        if key in seen or not key:
            continue
        seen.add(key)
        fname = parts[1].strip("` ")
        author = parts[2].strip()
        doctype = parts[3].strip()
        pages = parts[4].strip()
        note = parts[6].strip() if len(parts) > 6 else ""

        def bib_clean(x):
            return x.replace("&", r"\&").replace("_", r"\_\allowbreak ").replace("`", "").replace("*", "")

        entries.append(
            f"@misc{{{key},\n"
            f"  author = {{{{{bib_clean(author)}}}}},\n"
            f"  title  = {{{{[{key}] {bib_clean(fname)}}}}},\n"
            f"  howpublished = {{{{{bib_clean(doctype)} ({bib_clean(pages)}){('. ' + bib_clean(note)) if note and note != '—' else ''}}}}}\n"
            f"}}"
        )
    REFS_BIB.write_text(
        "% Cơ sở dữ liệu tài liệu tham khảo (tạo tự động từ data/ref_keys.md)\n"
        "% Chủ sở hữu: builder\n\n" + "\n\n".join(entries) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(entries)} entries to {REFS_BIB}")


def merge_record(code, s1, s2):
    r1 = s1.get(code)
    r2 = s2.get(code)
    # Priority: if s1 has TT or SR (non-empty and not "*(chưa có...)*"), use s1 as primary and append s2 cross-ref if informative
    r1_has = r1 and r1["lvl"] in ("TT", "SR") and "chưa có" not in r1["key"] and "hunter-2" not in r1["key"]
    r2_has = r2 and r2["lvl"] in ("TT", "SR", "GD") and "hunter-1" not in r2["key"]

    if r1_has:
        lvl = r1["lvl"]
        key = r1["key"]
        page = r1["page"]
        if r1["ct"] and r1["ct"] != "—":
            page = f"{page}, {r1['ct']}" if page and page != "—" else r1["ct"]
        note = r1["note"]
        if r2_has and r2["key"] not in key:
            note = f"{note}; đối chiếu thêm: {r2['key']} ({r2['page']})" if r2["page"] and r2["page"] != "—" else f"{note}; đối chiếu: {r2['key']}"
    elif r2_has:
        lvl = r2["lvl"]
        key = r2["key"]
        page = r2["page"]
        note = r2["note"]
    elif r1:
        lvl = r1["lvl"] if r1["lvl"] in ("TT", "SR", "GD") else "GD"
        key = r1["key"]
        page = r1["page"]
        note = r1["note"]
    else:
        lvl, key, page, note = "GD", "—", "—", "Chưa có dữ liệu"

    return lvl, key, page, note


def badge_tex(lvl):
    if lvl == "TT":
        return r"\colorbox{ttgreen}{\sffamily\bfseries\scriptsize\color{white}TT}"
    if lvl == "SR":
        return r"\colorbox{srorange}{\sffamily\bfseries\scriptsize\color{white}SR}"
    return r"\colorbox{gdgray}{\sffamily\bfseries\scriptsize\color{white}GD}"


def build_appendix_a():
    s1 = parse_sources_1()
    s2 = parse_sources_2()
    all_codes = list(s1.keys())
    for c in s2:
        if c not in all_codes:
            all_codes.append(c)

    counts = {"TT": 0, "SR": 0, "GD": 0}
    rows_tex = []
    for code in all_codes:
        lvl, key, page, note = merge_record(code, s1, s2)
        counts[lvl] = counts.get(lvl, 0) + 1
        key_tex = latex_escape_plain(key if key else "—")
        page_tex = latex_escape_plain(page if page else "—")
        note_tex = latex_escape_plain(note if note else "—")
        # Shorten ultra-long notes cleanly if needed while keeping all info
        rows_tex.append(
            f"  \\ma{{{code}}} & {badge_tex(lvl)} & \\textsf{{\\footnotesize {key_tex}}} & "
            f"\\footnotesize {page_tex} & \\footnotesize {note_tex} \\\\"
        )

    total = len(all_codes)
    content = (
        "% Phụ lục A: Bảng tổng hợp mã công thức -> Nguồn tài liệu\n"
        "% Tạo từ data/sources_1.md và data/sources_2.md — Chủ sở hữu: builder\n\n"
        "\\chapter{Bảng tổng hợp mã công thức và nguồn tài liệu}\n"
        "\\label{app:sources}\n\n"
        f"Bảng dưới đây tổng hợp toàn bộ \\textbf{{{total} mã}} công thức và thông số từ các tệp dữ liệu nguồn "
        f"(\\texttt{{sources\\_1.md}} và \\texttt{{sources\\_2.md}}), phân loại theo 3 mức: "
        f"\\textbf{{TT}} (Trực tiếp: {counts['TT']} mã), "
        f"\\textbf{{SR}} (Suy ra: {counts['SR']} mã) và "
        f"\\textbf{{GD}} (Giả định nhóm / tra cứu khoảng điển hình: {counts['GD']} mã).\n\n"
        "\\begingroup\n"
        "\\setlength{\\LTleft}{0pt}\n"
        "\\setlength{\\LTright}{0pt}\n"
        "\\renewcommand{\\arraystretch}{1.22}\n"
        "\\begin{longtable}{@{}ll>{\\raggedright\\arraybackslash}p{3.0cm}>{\\raggedright\\arraybackslash}p{2.6cm}>{\\raggedright\\arraybackslash}p{6.6cm}@{}}\n"
        "  \\caption{Bảng ánh xạ mã công thức sang nguồn tài liệu} \\label{tab:app_sources} \\\\\n"
        "  \\toprule\n"
        "  \\textbf{Mã} & \\textbf{Mức} & \\textbf{Khóa nguồn} & \\textbf{Trang / Slide} & \\textbf{Ghi chú đối chiếu} \\\\\n"
        "  \\midrule\n"
        "  \\endfirsthead\n"
        "  \\toprule\n"
        "  \\textbf{Mã} & \\textbf{Mức} & \\textbf{Khóa nguồn} & \\textbf{Trang / Slide} & \\textbf{Ghi chú đối chiếu} \\\\\n"
        "  \\midrule\n"
        "  \\endhead\n"
        "  \\midrule\n"
        "  \\multicolumn{5}{r}{\\footnotesize\\emph{(Xem tiếp trang sau)}} \\\\\n"
        "  \\endfoot\n"
        "  \\bottomrule\n"
        "  \\endlastfoot\n"
        + "\n".join(rows_tex) + "\n"
        "\\end{longtable}\n"
        "\\endgroup\n"
    )
    APP_A.write_text(content, encoding="utf-8")
    print(f"Wrote {total} rows to {APP_A}: {counts}")


if __name__ == "__main__":
    build_refs_bib()
    build_appendix_a()
