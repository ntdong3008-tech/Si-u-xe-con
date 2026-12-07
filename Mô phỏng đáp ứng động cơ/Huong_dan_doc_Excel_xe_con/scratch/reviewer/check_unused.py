import openpyxl, re

wb = openpyxl.load_workbook('../00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx', data_only=False)
all_formulas = []
for s in wb.sheetnames:
    ws = wb[s]
    for r in range(1, ws.max_row+1):
        for c in range(1, ws.max_column+1):
            v = ws.cell(r, c).value
            if isinstance(v, str) and v.startswith('='):
                all_formulas.append((s, f"{openpyxl.utils.get_column_letter(c)}{r}", v))

print("Total formula cells:", len(all_formulas))
joined = "\n".join(f"{s}!{cell}: {v}" for s, cell, v in all_formulas)

for sheet_check, col_let, r_max in [('Params', 'D', 46), ('Catalogue', 'D', 32), ('Catalogue', 'H', 26), ('Phu_tai', 'D', 52), ('Thiet_bi', 'D', 27)]:
    ws = wb[sheet_check]
    for r in range(2, r_max+1):
        val = ws[f"{col_let}{r}"].value
        if val is None: continue
        # check if referenced
        pat1 = rf"{sheet_check}!\$?{col_let}\$?{r}\b"
        pat2 = rf"(?<![A-Za-z0-9_!\$])\$?{col_let}\$?{r}\b"
        used = False
        for s, cell, fstr in all_formulas:
            if re.search(pat1, fstr):
                used = True; break
            if s == sheet_check and re.search(pat2, fstr):
                used = True; break
        # Also check range references like D6:G6 or E2:E20
        if not used and sheet_check == 'Catalogue' and col_let in ('D','H'):
            for s, cell, fstr in all_formulas:
                if f"$D${r}:$G${r}" in fstr or f"$D${r}:$F${r}" in fstr:
                    used = True; break
        if not used:
            lbl = ws[f"B{r}"].value
            print(f"UNREFERENCED: {sheet_check}!{col_let}{r} ({lbl}) = {val}")
