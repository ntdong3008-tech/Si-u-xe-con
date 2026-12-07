import openpyxl

path = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"
wb_f = openpyxl.load_workbook(path, data_only=False)
wb_v = openpyxl.load_workbook(path, data_only=True)

for name in ["Params", "Phu_tai"]:
    print(f"\n================ {name} (cols A-H) ================")
    sf = wb_f[name]
    sv = wb_v[name]
    for r in range(1, sf.max_row + 1):
        row_items = []
        for c in range(1, 9):
            cf = sf.cell(r, c)
            cv = sv.cell(r, c)
            vf = cf.value
            vv = cv.value
            if vf is not None or vv is not None:
                coord = cf.coordinate
                if isinstance(vf, str) and vf.startswith("="):
                    row_items.append(f"{coord}: {vf} => {vv}")
                else:
                    row_items.append(f"{coord}: {repr(vf)}")
        if row_items:
            print(f"R{r:03d}: " + " | ".join(row_items))
