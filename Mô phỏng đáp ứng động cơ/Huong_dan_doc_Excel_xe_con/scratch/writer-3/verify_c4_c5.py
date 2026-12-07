import math, json

with open(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

cell_map = {}
for sname, sdata in dump["sheets"].items():
    cell_map[sname] = {c["cell"]: c for c in sdata["cells"]}

def val(sheet, cell):
    return cell_map[sheet][cell]["value"]

# Verify Tham_so_DC
UN = val("Params", "D34") # 400
f = val("Params", "D23")  # 50
p = val("Params", "D35")  # 2
kFe = val("Params", "D40") # 0.3

IN = val("Catalogue", "H10") # 1.02
nN = val("Catalogue", "H9")  # 1415
cosphi = val("Catalogue", "H11") # 0.66
MN = val("Catalogue", "H8")  # 2.5
lamK = val("Catalogue", "H14") # 2.8
PN = val("Catalogue", "H7") * 1000 # 370 W
eta_m = val("Catalogue", "H12") # 0.773

Uph = UN / math.sqrt(3)
Iph = IN
ws = 2 * math.pi * f
Ns = 60 * f / p
Omegas = 2 * math.pi * Ns / 60 # ws / p

Pe_n = 3 * Uph * Iph * cosphi
Zph = Uph / Iph
sn = (Ns - nN) / Ns
Rr = sn * Zph
Isd_n = math.sqrt(2) * Iph * math.sqrt(1 - cosphi)
Isq_n = math.sqrt(2 * Iph**2 - Isd_n**2)
wsl_n = ws - p * 2 * math.pi * nN / 60
Tr = Isq_n / (wsl_n * Isd_n)
sinphi = math.sqrt(1 - cosphi**2)
Xsigma = (sinphi - cosphi * Isd_n / Isq_n) * Zph
Xs = math.sqrt(2) * Uph / Isd_n - Xsigma
Rs = (wsl_n / ws) * (Isd_n / Isq_n) * Xs
sigma = Xsigma / Xs
Ts = Xs / (ws * Rs)
Lr = Tr * Rr
Ls = Xs / ws
Lm = math.sqrt(Ls * Lr * (1 - sigma))

print("=== Tham_so_DC check ===")
checks_ts = [
    ("D4 Uph", Uph, val("Tham_so_DC", "D4")),
    ("D10 ws", ws, val("Tham_so_DC", "D10")),
    ("D11 Ns", Ns, val("Tham_so_DC", "D11")),
    ("D13 Pe_n", Pe_n, val("Tham_so_DC", "D13")),
    ("D14 Zph", Zph, val("Tham_so_DC", "D14")),
    ("D15 sn", sn, val("Tham_so_DC", "D15")),
    ("D16 Rr", Rr, val("Tham_so_DC", "D16")),
    ("D17 Isd_n", Isd_n, val("Tham_so_DC", "D17")),
    ("D18 Isq_n", Isq_n, val("Tham_so_DC", "D18")),
    ("D19 wsl_n", wsl_n, val("Tham_so_DC", "D19")),
    ("D20 Tr", Tr, val("Tham_so_DC", "D20")),
    ("D21 Xsigma", Xsigma, val("Tham_so_DC", "D21")),
    ("D22 Xs", Xs, val("Tham_so_DC", "D22")),
    ("D23 Rs", Rs, val("Tham_so_DC", "D23")),
    ("D24 sigma", sigma, val("Tham_so_DC", "D24")),
    ("D25 Ts", Ts, val("Tham_so_DC", "D25")),
    ("D26 Lr", Lr, val("Tham_so_DC", "D26")),
    ("D27 Ls", Ls, val("Tham_so_DC", "D27")),
    ("D28 Lm", Lm, val("Tham_so_DC", "D28")),
]
for label, mine, xls in checks_ts:
    print(f"{label:12s}: mine={mine:.8f} | xls={xls:.8f} | diff={abs(mine-xls):.2e}")

# Correction set
Ploss = PN / eta_m - PN
Pcu2 = sn / (1 - sn) * PN
Pcu1 = Ploss * (1 - kFe) - Pcu2
Rs_c = Pcu1 / (3 * Iph**2)
print(f"Ploss={Ploss:.4f} (xls {val('Tham_so_DC','D30'):.4f}), Pcu2={Pcu2:.4f} (xls {val('Tham_so_DC','D31'):.4f}), Pcu1={Pcu1:.4f} (xls {val('Tham_so_DC','D32'):.4f}), Rs_c={Rs_c:.6f} (xls {val('Tham_so_DC','D33'):.6f})")

# T-circuit check function
def t_check(Rs_v, Rr_v, Lls_v, Llr_v, Lm_v):
    Xm = ws * Lm_v
    Xls = ws * Lls_v
    Xlr = ws * Llr_v
    a1 = Rr_v / sn
    dd = a1**2 + (Xlr + Xm)**2
    Rp = a1 * Xm**2 / dd
    Xp = Xm * (a1**2 + Xlr * (Xlr + Xm)) / dd
    Zin = math.sqrt((Rs_v + Rp)**2 + (Xls + Xp)**2)
    Is = Uph / Zin
    cosm = (Rs_v + Rp) / Zin
    Ir = Is * Xm / math.sqrt(dd)
    Mm = 3 * Ir**2 * a1 / Omegas
    dth = Rs_v**2 + (Xls + Xm)**2
    Uth = Uph * Xm / math.sqrt(dth)
    Rth = Rs_v * Xm**2 / dth
    Xth = Xm * (Rs_v**2 + Xls * (Xls + Xm)) / dth
    Mk = 3 * Uth**2 / (2 * Omegas * (Rth + math.sqrt(Rth**2 + (Xth + Xlr)**2)))
    lam = Mk / MN
    return dict(Is=Is, cosm=cosm, Ir=Ir, Mm=Mm, Uth=Uth, Rth=Rth, Xth=Xth, Mk=Mk, lam=lam,
                eI=Is/Iph-1, ec=cosm/cosphi-1, eM=Mm/MN-1, el=lam/lamK-1)

res_D = t_check(Rs, Rr, Ls - Lm, Lr - Lm, Lm)
res_G = t_check(Rs_c, val("Tham_so_DC","D34"), val("Tham_so_DC","D35"), val("Tham_so_DC","D35"), val("Tham_so_DC","D36"))
print("T-check Col D:", {k: round(v, 6) for k, v in res_D.items()})
print("T-check Col G:", {k: round(v, 6) for k, v in res_G.items()})

# Circle diagram check
phi_N = math.acos(cosphi)
b = lamK + math.sqrt(lamK**2 - 1)
I0 = IN * (math.sin(phi_N) - cosphi / b)
IqN = math.sqrt(IN**2 - I0**2)
M_max = val("Phu_tai", "D34")
I_pk = math.sqrt(I0**2 + (IqN * M_max / MN)**2)
print(f"\n=== Thiet_bi check ===")
print(f"phi_N={phi_N:.6f}, b={b:.6f}, I0={I0:.6f}, IqN={IqN:.6f}, I_pk={I_pk:.6f} (xls {val('Thiet_bi','D8'):.6f})")

Dc = 2 * lamK * IN * cosphi
I0_circle = IN * math.sin(phi_N) - Dc/2 + math.sqrt((Dc/2)**2 - (IN * cosphi)**2)
print(f"Exact circle geometry I0 = {I0_circle:.8f} vs Excel {I0:.8f} (diff {abs(I0_circle - I0):.2e})")

# Braking power with and without J_B at a_max = 0.5
delta = val("Params", "D28")
M_sig = val("Params", "D6")
a_max = val("Params", "D13")
Fc = val("Phu_tai", "D5")
v_max = val("Params", "D12")
eta = val("Params", "D18")
eta_inv = val("Params", "D36")
k_qd = val("Phu_tai", "D16")
JB = val("Catalogue", "H15")
wm = val("Phu_tai", "D17")

Fh = delta * M_sig * a_max - Fc
Pdc = Fh * v_max * eta * eta_m * eta_inv
P_JB_amax = (JB * a_max / k_qd) * wm * eta_m * eta_inv
print(f"Fh={Fh:.4f}, Pdc(no JB)={Pdc:.4f} (xls {val('Thiet_bi','D12'):.4f})")
print(f"P_JB at a_max={P_JB_amax:.4f} W => Pdc(with JB)={Pdc + P_JB_amax:.4f} W vs PBRmax=560 W!")

t_acc = val("Phu_tai", "D27")
print(f"Average power on R_h over 600s cycle at a* (no-load): {val('Thiet_bi','D13') * t_acc / 600:.4f} W << 200 W")
print(f"Average power on R_h over 600s cycle at a_max (2 stops, no JB): {2 * Pdc * (v_max / a_max) / 600:.4f} W << 200 W")
