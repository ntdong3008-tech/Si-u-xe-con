import openpyxl, json, re

wb_f = openpyxl.load_workbook('../00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx', data_only=False)
wb_v = openpyxl.load_workbook('../00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx', data_only=True)

print("Sheets:", wb_f.sheetnames)
print("Defined names:", list(wb_f.defined_names.keys()))

for name in wb_f.sheetnames:
    ws_f = wb_f[name]
    ws_v = wb_v[name]
    print(f"\n==================== SHEET: {name} (rows={ws_f.max_row}, cols={ws_f.max_column}) ====================")
    for r in range(1, ws_f.max_row + 1):
        # Skip middle of Phu_tai I..M table (rows 6..228) if cols A..H are empty
        if name == 'Phu_tai' and 6 <= r <= 228:
            left_vals = [ws_f.cell(r, c).value for c in range(1, 9)]
            if all(v is None for v in left_vals):
                continue
        row_items = []
        for c in range(1, ws_f.max_column + 1):
            vf = ws_f.cell(r, c).value
            vv = ws_v.cell(r, c).value
            if vf is not None or vv is not None:
                col_let = openpyxl.utils.get_column_letter(c)
                if isinstance(vf, str) and vf.startswith('='):
                    row_items.append(f"{col_let}{r}: {vf} => {repr(vv)}")
                else:
                    row_items.append(f"{col_let}{r}: {repr(vf)}")
        if row_items:
            print(f"R{r:03d} | " + " | ".join(row_items))
