import openpyxl

wb_f = openpyxl.load_workbook('../00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx', data_only=False)
wb_v = openpyxl.load_workbook('../00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx', data_only=True)
ws_f = wb_f['Phu_tai']
ws_v = wb_v['Phu_tai']

for r in range(35, 85):
    row_items = []
    for c in range(1, 9):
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
