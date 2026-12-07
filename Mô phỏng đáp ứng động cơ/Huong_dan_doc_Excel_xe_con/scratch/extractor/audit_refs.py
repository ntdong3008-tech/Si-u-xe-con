import openpyxl
import re
from collections import defaultdict

EXCEL_PATH = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"

wb_f = openpyxl.load_workbook(EXCEL_PATH, data_only=False)
wb_v = openpyxl.load_workbook(EXCEL_PATH, data_only=True)

# Build reference graph
ref_re = re.compile(r"(?:([A-Za-z0-9_]+)!)?(\$?[A-Z]{1,3}\$?\d+)(?::(\$?[A-Z]{1,3}\$?\d+))?")

referenced_by = defaultdict(set)
references_of = defaultdict(set)

for sname in wb_f.sheetnames:
    ws = wb_f[sname]
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            val = ws.cell(r, c).value
            if isinstance(val, str) and val.startswith("="):
                src = f"{sname}!{openpyxl.utils.get_column_letter(c)}{r}"
                for m in ref_re.finditer(val):
                    target_sheet = m.group(1) or sname
                    c1 = m.group(2).replace("$", "")
                    c2 = m.group(3).replace("$", "") if m.group(3) else None
                    if c2 is None:
                        tgt = f"{target_sheet}!{c1}"
                        referenced_by[tgt].add(src)
                        references_of[src].add(tgt)
                    else:
                        tgt = f"{target_sheet}!{c1}:{c2}"
                        referenced_by[tgt].add(src)
                        references_of[src].add(tgt)

print("=== UNREFERENCED PARAMS CELLS ===")
ws_p = wb_v["Params"]
for r in range(3, ws_p.max_row + 1):
    code = ws_p.cell(r, 1).value
    val = ws_p.cell(r, 4).value
    if val is not None:
        key = f"Params!D{r}"
        refs = referenced_by.get(key, set())
        if not refs:
            print(f"  UNUSED: {key} ({code} = {ws_p.cell(r,3).value} = {val})")

print("\n=== UNREFERENCED PHU_TAI COL D CELLS ===")
ws_pt = wb_v["Phu_tai"]
for r in range(3, 62):
    code = ws_pt.cell(r, 1).value
    val = ws_pt.cell(r, 4).value
    if val is not None:
        key = f"Phu_tai!D{r}"
        refs = referenced_by.get(key, set())
        if not refs:
            print(f"  UNUSED: {key} ({code} = {ws_pt.cell(r,3).value} = {val})")

print("\n=== UNREFERENCED THIET_BI COL D CELLS ===")
ws_tb = wb_v["Thiet_bi"]
for r in range(3, 28):
    code = ws_tb.cell(r, 1).value
    val = ws_tb.cell(r, 4).value
    if val is not None:
        key = f"Thiet_bi!D{r}"
        refs = referenced_by.get(key, set())
        if not refs:
            print(f"  UNUSED: {key} ({code} = {ws_tb.cell(r,3).value} = {val})")

print("\n=== CHECK HARDCODED NUMBERS IN FORMULAS ===")
for sname in wb_f.sheetnames:
    ws = wb_f[sname]
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            if sname == "Phu_tai" and r >= 3 and c >= 9:
                continue
            val = ws.cell(r, c).value
            if isinstance(val, str) and val.startswith("="):
                # strip cell refs
                stripped = ref_re.sub("REF", val)
                nums = re.findall(r"(?<![A-Za-z_])\d+(?:\.\d+)?", stripped)
                # filter trivial 0, 1, 2, 3, 60, 1000, 10
                nontrivial = [n for n in nums if n not in ("0", "1", "2", "3", "4", "60", "1000")]
                if nontrivial:
                    print(f"  {sname}!{openpyxl.utils.get_column_letter(c)}{r}: {val} (nums={nontrivial})")
