import math, json

with open(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)
cell_map = {sname: {c["cell"]: c for c in sdata["cells"]} for sname, sdata in dump["sheets"].items()}
def val(sheet, cell): return cell_map[sheet][cell]["value"]

ws = val("Tham_so_DC", "D10")
Uph = val("Tham_so_DC", "D4")
Ns = val("Tham_so_DC", "D11")
Omegas = 2 * math.pi * Ns / 60

def curve(Rs, Rr, Lls, Llr, Lm):
    Xm, Xls, Xlr = ws*Lm, ws*Lls, ws*Llr
    dth = Rs**2 + (Xls + Xm)**2
    Uth = Uph * Xm / math.sqrt(dth)
    Rth = Rs * Xm**2 / dth
    Xth = Xm * (Rs**2 + Xls * (Xls + Xm)) / dth
    pts = []
    for n in list(range(0, 1351, 50)) + [1380, 1400, 1415, 1430, 1450, 1475, 1500]:
        if n == 1500:
            M = 0.0
        else:
            s = (1500 - n) / 1500
            M = 3 * Uth**2 * (Rr / s) / (Omegas * ((Rth + Rr / s)**2 + (Xth + Xlr)**2))
        pts.append((n, M))
    # Also find breakdown speed n_K
    sK = Rr / math.sqrt(Rth**2 + (Xth + Xlr)**2)
    nK = 1500 * (1 - sK)
    MK = 3 * Uth**2 / (2 * Omegas * (Rth + math.sqrt(Rth**2 + (Xth + Xlr)**2)))
    return pts, nK, MK

ptsD, nKD, MKD = curve(val("Tham_so_DC","D38"), val("Tham_so_DC","D39"), val("Tham_so_DC","D40"), val("Tham_so_DC","D41"), val("Tham_so_DC","D42"))
ptsG, nKG, MKG = curve(val("Tham_so_DC","G38"), val("Tham_so_DC","G39"), val("Tham_so_DC","G40"), val("Tham_so_DC","G41"), val("Tham_so_DC","G42"))

print(f"Col D: nK={nKD:.1f}, MK={MKD:.4f}")
print(f"Col G: nK={nKG:.1f}, MK={MKG:.4f}")
print("COORDS D:")
print(" ".join(f"({n},{m:.4f})" for n, m in ptsD))
print("COORDS G:")
print(" ".join(f"({n},{m:.4f})" for n, m in ptsG))
