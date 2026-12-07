import openpyxl
import re
import zipfile
import xml.etree.ElementTree as ET

path = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"

# Check raw XML for definedNames
with zipfile.ZipFile(path, 'r') as z:
    wb_xml = z.read('xl/workbook.xml').decode('utf-8')
    print("workbook.xml has definedNames tag:", 'definedNames' in wb_xml)
    if 'definedNames' in wb_xml:
        root = ET.fromstring(wb_xml)
        for el in root.iter():
            if 'definedName' in el.tag:
                print("  XML definedName:", el.attrib, el.text)

wb_f = openpyxl.load_workbook(path, data_only=False)
print("openpyxl defined_names:", list(wb_f.defined_names.items()))

for sname in wb_f.sheetnames:
    ws = wb_f[sname]
    cmts = []
    for row in ws.iter_rows():
        for c in row:
            if c.comment:
                cmts.append((c.coordinate, c.comment.text))
    dvs = list(ws.data_validations.dataValidation) if ws.data_validations else []
    print(f"Sheet {sname}: comments={cmts}, data_validations={len(dvs)}, charts={len(ws._charts)}")
    for idx, ch in enumerate(ws._charts):
        try:
            t = ch.title.tx.rich.p[0].r[0].t
        except Exception:
            t = str(ch.title)
        print(f"  Chart {idx}: {t} ({type(ch).__name__})")

ws = wb_f["Phu_tai"]
for col in ["I", "J", "K", "L", "M"]:
    patterns = set()
    for r in range(2, 232):
        val = ws[f"{col}{r}"].value
        if isinstance(val, str) and val.startswith("="):
            norm = re.sub(rf"([IJKLM])({r})\b", r"\1{r}", val)
            norm = re.sub(rf"([IJKLM])({r-1})\b", r"\1{r-1}", norm)
            norm = re.sub(rf"^={r-2}\*", "={r-2}*", norm)
            patterns.add(("row2" if r == 2 else "row3+", norm))
        else:
            patterns.add((f"row{r}", repr(val)))
    print(f"Phu_tai Col {col}: {len(patterns)} unique patterns")
    for p in sorted(patterns):
        print("  ", p)
