import openpyxl

path = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"
wb_f = openpyxl.load_workbook(path, data_only=False)
wb_v = openpyxl.load_workbook(path, data_only=True)

for name in ["Info", "Params", "Catalogue"]:
    sf, sv = wb_f[name], wb_v[name]
    print(f"\n=== SHEET {name} ===")
    for r in range(1, sf.max_row + 1):
        items = []
        for c in range(1, sf.max_column + 1):
            vf, vv = sf.cell(r, c).value, sv.cell(r, c).value
            if vf is not None or vv is not None:
                coord = sf.cell(r, c).coordinate
                if isinstance(vf, str) and vf.startswith("="):
                    items.append(f"{coord}: {vf} => {repr(vv)}")
                else:
                    items.append(f"{coord}: {repr(vf)}")
        if items:
            print(f"R{r:02d}: " + " | ".join(items))

print("\n=== REFERENCED CELLS IN Phu_tai & Chon_DC ===")
for name, rows in [("Phu_tai", [5,8,11,12,16,17,19,25,34,37,49,50,51]), ("Chon_DC", [4,5,6,17])]:
    sf, sv = wb_f[name], wb_v[name]
    for r in rows:
        items = []
        for c in range(1, sf.max_column + 1):
            vf, vv = sf.cell(r, c).value, sv.cell(r, c).value
            if vf is not None or vv is not None:
                coord = sf.cell(r, c).coordinate
                if isinstance(vf, str) and vf.startswith("="):
                    items.append(f"{coord}: {vf} => {repr(vv)}")
                else:
                    items.append(f"{coord}: {repr(vf)}")
        print(f"{name} R{r:02d}: " + " | ".join(items))
