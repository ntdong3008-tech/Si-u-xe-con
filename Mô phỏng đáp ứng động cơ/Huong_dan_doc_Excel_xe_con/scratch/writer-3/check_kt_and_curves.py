import math, json

with open(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

cell_map = {sname: {c["cell"]: c for c in sdata["cells"]} for sname, sdata in dump["sheets"].items()}
def val(sheet, cell): return cell_map[sheet][cell]["value"]

print("=== Kiem_tra table ===")
for r in range(2, 21):
    print(f"{val('Kiem_tra', f'A{r}')} | {val('Kiem_tra', f'B{r}')} | C={val('Kiem_tra', f'C{r}')} | D={val('Kiem_tra', f'D{r}')} | {val('Kiem_tra', f'E{r}')} | {val('Kiem_tra', f'F{r}')}")

# Compute M(n) points for Col D vs Col G for pgfplots table
ws = val("Tham_so_DC", "D10")
Uph = val("Tham_so_DC", "D4")
Ns = val("Tham_so_DC", "D11")
Omegas = 2 * math.pi * Ns / 60

def torque_curve(Rs, Rr, Lls, Llr, Lm):
    Xm, Xls, Xlr = ws*Lm, ws*Lls, ws*Llr
    dth = Rs**2 + (Xls + Xm)**2
    Uth = Uph * Xm / math.sqrt(dth)
    Rth = Rs * Xm**2 / dth
    Xth = Xm * (Rs**2 + Xls * (Xls + Xm)) / dth
    pts = []
    for n in range(0, 1501, 50):
        if n == 1500:
            pts.append((1500, 0.0))
        else:
            s = (1500 - n) / 1500
            M = 3 * Uth**2 * (Rr / s) / (Omegas * ((Rth + Rr / s)**2 + (Xth + Xlr)**2))
            pts.append((n, M))
    # also add n=1415
    sN = (1500 - 1415) / 1500
    MN_calc = 3 * Uth**2 * (Rr / sN) / (Omegas * ((Rth + Rr / sN)**2 + (Xth + Xlr)**2))
    return pts, MN_calc

ptsD, MN_D = torque_curve(val("Tham_so_DC","D38"), val("Tham_so_DC","D39"), val("Tham_so_DC","D40"), val("Tham_so_DC","D41"), val("Tham_so_DC","D42"))
ptsG, MN_G = torque_curve(val("Tham_so_DC","G38"), val("Tham_so_DC","G39"), val("Tham_so_DC","G40"), val("Tham_so_DC","G41"), val("Tham_so_DC","G42"))
print(f"\nMN at 1415 rpm: Col D = {MN_D:.4f}, Col G = {MN_G:.4f}")
print("Sample M(n) Col D vs Col G:")
for (n, mD), (_, mG) in zip(ptsD[::5], ptsG[::5]):
    print(f"n={n:4d}: D={mD:.3f}, G={mG:.3f}")
