import openpyxl
path = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"
wb_f = openpyxl.load_workbook(path, data_only=False)
wb_v = openpyxl.load_workbook(path, data_only=True)
sf, sv = wb_f["Phu_tai"], wb_v["Phu_tai"]
for r in range(1, 56):
    items = []
    for c in range(1, 8):
        vf, vv = sf.cell(r, c).value, sv.cell(r, c).value
        if vf is not None or vv is not None:
            coord = sf.cell(r, c).coordinate
            if isinstance(vf, str) and vf.startswith("="):
                items.append(f"{coord}: {vf} => {repr(vv)}")
            else:
                items.append(f"{coord}: {repr(vf)}")
    if items:
        print(f"R{r:02d}: " + " | ".join(items))
