# -*- coding: utf-8 -*-
"""
Vẽ lại Hình 13 (kiểm chứng tham số SEW DRN80M4 ở chế độ định mức) có chú thích,
theo phong cách MATLAB Scope: các ô xếp chồng, tiêu đề giữa mỗi ô, lưới xám liền nét.

Dữ liệu: CSV xuất từ PSIM SIMVIEW  (Time,Isa,Isc,Isb,Wm,nm,Va,Tem_IM1)
Chạy:    py ve_hinh_kiem_chung_tham_so.py  [đường_dẫn_csv]
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
from matplotlib.patches import Rectangle, ConnectionPatch

CSV = sys.argv[1] if len(sys.argv) > 1 else r"D:\Dép lào\Kiem_chung_tham_so.csv"
OUT = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------- Thông số nhãn
N_N, P_N, I_N, PF_N, F_S = 1440.0, 750.0, 1.75, 0.74, 50.0
T0, T1 = 1.90, 2.00                     # cửa sổ xác lập dùng để đo

# ----------------------------------------------------------------- Phong cách
C_GRAY, C_BLUE, C_GREEN = "#404040", "#0072BD", "#20B020"
C_RED, C_PURPLE, C_REF = "#E8202A", "#9B30D9", "#C00000"
plt.rcParams.update({
    "font.family": "Arial", "font.size": 10,
    "mathtext.fontset": "custom", "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic", "mathtext.bf": "Arial:bold",
    "axes.linewidth": 0.8, "axes.edgecolor": "#262626",
    "axes.titlesize": 11, "axes.titlepad": 3,
    "axes.grid": True, "grid.color": "#C8C8C8", "grid.linewidth": 0.7,
    "grid.linestyle": "-", "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.size": 3, "ytick.major.size": 3, "savefig.dpi": 300,
})
comma = FuncFormatter(lambda v, p: f"{v:.10g}".replace(".", ","))
BOX = dict(boxstyle="round,pad=0.25", fc="white", ec="#808080", lw=0.6)


def vn(x, nd):                           # số kiểu Việt Nam: dấu phẩy thập phân
    return f"{x:.{nd}f}".replace(".", ",")


def style(ax, xlabel=False):
    ax.xaxis.set_major_formatter(comma)
    ax.yaxis.set_major_formatter(comma)
    if not xlabel:
        ax.tick_params(labelbottom=False)


def darrow(ax, xy1, xy2, color=C_REF):
    ax.annotate("", xy=xy2, xytext=xy1,
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=1.1,
                                shrinkA=0, shrinkB=0, mutation_scale=8))


def rising(x, t):
    i = np.where((x[:-1] < 0) & (x[1:] >= 0))[0]
    return t[i] - x[i] * (t[i + 1] - t[i]) / (x[i + 1] - x[i])


# ----------------------------------------------------------------- Dữ liệu
cache = os.path.join(OUT, "_cache_kc.npy")
if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(CSV):
    d = np.load(cache)
else:
    d = np.loadtxt(CSV, delimiter=",", skiprows=1)
    np.save(cache, d)
t, Isa, Isc, Isb, Wm, nm, Va, Tem = d.T
P = Tem * Wm

w = (t >= T0) & (t <= T1)
n_mp = nm[w].mean()
P_mp = P[w].mean()
I_rms = np.sqrt(np.mean(Isa[w] ** 2))
V_rms = np.sqrt(np.mean(Va[w] ** 2))
PF_mp = np.mean(Va[w] * Isa[w]) / (V_rms * I_rms)
I_pk, I_pkN = Isa[w].max(), np.sqrt(2) * I_N

tv, ti = rising(Va[w], t[w]), rising(Isa[w], t[w])
tv0 = tv[np.argmin(abs(tv - 1.98))]
ti0 = ti[ti > tv0][0]
dt_mp = ti0 - tv0
phi_mp = np.degrees(2 * np.pi * F_S * dt_mp)
dt_N = np.arccos(PF_N) / (2 * np.pi * F_S)
t_pk = ti0 + 0.25 / F_S - 1 / F_S      # đỉnh dương i_sa ở chu kỳ trước, ~1,9675 s

err = lambda a, b: abs(a - b) / b * 100
print(f"n  = {n_mp:.2f} rpm   lệch {err(n_mp, N_N):.2f} %")
print(f"P  = {P_mp:.2f} W     lệch {err(P_mp, P_N):.2f} %")
print(f"I  = {I_rms:.4f} A    lệch {err(I_rms, I_N):.2f} % (làm tròn 1,67 A -> {err(1.67, I_N):.2f} %)")
print(f"PF = {PF_mp:.4f}      lệch {err(PF_mp, PF_N):.2f} % (làm tròn 0,71 -> {err(0.71, PF_N):.2f} %)")
print(f"dt = {dt_mp*1e3:.3f} ms  phi = {phi_mp:.2f} deg ; nhãn dt = {dt_N*1e3:.3f} ms")

# =================================================================== HÌNH 13 mới
fig = plt.figure(figsize=(12.1, 5.43))
gs = fig.add_gridspec(4, 2, width_ratios=[2.35, 1], hspace=0.42, wspace=0.13,
                      left=0.055, right=0.985, top=0.955, bottom=0.085)
ax1, ax2, ax3, ax4 = [fig.add_subplot(gs[i, 0]) for i in range(4)]
for a in (ax2, ax3, ax4):
    a.sharex(ax1)
axA = fig.add_subplot(gs[0:2, 1])
axB = fig.add_subplot(gs[2:4, 1])
tw = t[w]
xa = T0 + 0.006                          # vị trí chữ bên trái

# --- (1) Tốc độ
ax1.plot(tw, nm[w], color=C_GRAY, lw=2.2)
ax1.axhline(N_N, color=C_REF, ls="--", lw=1.4)
ax1.set_ylim(1430, 1460); ax1.yaxis.set_major_locator(MultipleLocator(10))
ax1.set_title("Tốc độ quay $n_m$ (vòng/phút)")
xr = 1.990
darrow(ax1, (xr, N_N), (xr, n_mp))
ax1.text(xr - 0.0015, (N_N + n_mp) / 2, f"Δn = {vn(n_mp - N_N, 0)} vg/ph  (lệch {vn(err(round(n_mp), N_N), 2)}%)",
         ha="right", va="center", color=C_REF, fontsize=9.5, bbox=BOX)
ax1.text(xa, n_mp + 2.5, f"Mô phỏng: $n_m$ = {vn(n_mp, 0)} vg/ph", color=C_GRAY, fontsize=9.5, va="bottom")
ax1.text(xa, N_N - 2.5, f"Nhãn: $n_N$ = {vn(N_N, 0)} vg/ph", color=C_REF, fontsize=9.5, va="top")

# --- (2) Công suất hữu ích
ax2.plot(tw, P[w], color=C_BLUE, lw=2.2)
ax2.axhline(P_N, color=C_REF, ls="--", lw=1.4)
ax2.set_ylim(740, 760); ax2.yaxis.set_major_locator(MultipleLocator(10))
ax2.set_title("Công suất hữu ích $P = T_{em}\\,\\omega_m$ (W)")
ax2.text(xa, P_mp + 1.6, f"Mô phỏng: $P$ = {vn(P_mp, 1)} W ≈ 0,75 kW", color=C_BLUE, fontsize=9.5, va="bottom")
ax2.text(xa, P_N - 1.6, f"Nhãn: $P_N$ = {vn(P_N/1000, 2)} kW", color=C_REF, fontsize=9.5, va="top")
ax2.text(xr - 0.0015, 745.5, f"lệch {vn(err(P_mp, P_N), 2)}% ≈ 0%", ha="right", va="center",
         color=C_REF, fontsize=9.5, bbox=BOX)

# --- (3) Dòng pha
ax3.plot(tw, Isa[w], color=C_GREEN, lw=2.0)
for s in (1, -1):
    ax3.axhline(s * I_pkN, color=C_REF, ls="--", lw=1.1)
ax3.set_ylim(-3.2, 3.2); ax3.yaxis.set_major_locator(MultipleLocator(2))
ax3.set_title("Dòng điện pha A  $i_{sa}$ (A)")
zA = (t_pk - 0.004, t_pk + 0.004, 2.22, 2.58)       # vùng phóng to (A)
ax3.add_patch(Rectangle((zA[0], zA[2]), zA[1] - zA[0], zA[3] - zA[2], fill=False,
                        ec="black", lw=1.0, zorder=5))
ax3.text(zA[0] - 0.0006, zA[3] - 0.9, "(A)", fontsize=9.5, fontweight="bold", va="center", ha="right", bbox=BOX)

# --- (4) v_a và i_sa
ax4.plot(tw, Va[w], color=C_PURPLE, lw=1.6)
ax4.set_ylim(-400, 400); ax4.yaxis.set_major_locator(MultipleLocator(400))
ax4.set_title("Điện áp pha $v_a$ (V) và dòng điện pha $i_{sa}$ (A)")
ax4b = ax4.twinx()
ax4b.plot(tw, Isa[w], color=C_RED, lw=2.2)
ax4b.set_ylim(-3.2, 3.2); ax4b.yaxis.set_major_locator(MultipleLocator(3))
ax4b.grid(False); ax4b.yaxis.set_major_formatter(comma)
ax4b.tick_params(axis="y", colors=C_RED, direction="in")
ax4.tick_params(axis="y", colors=C_PURPLE)
zB = (tv0 - 0.0007, ti0 + 0.0009)                    # vùng phóng to (B)
ax4.add_patch(Rectangle((zB[0], -390), zB[1] - zB[0], 780, fill=False, ec="black", lw=1.0, zorder=5))
ax4.text(zB[0] - 0.0006, 250, "(B)", fontsize=9.5, fontweight="bold", va="center", ha="right", bbox=BOX)
ax4.set_xlim(T0, T1); ax4.xaxis.set_major_locator(MultipleLocator(0.01))
ax4.set_xlabel("Time (s)", labelpad=1)
for a in (ax1, ax2, ax3):
    style(a)
style(ax4, xlabel=True)

# --- Phóng to (A): đỉnh dòng
m = (t >= zA[0]) & (t <= zA[1])
axA.plot(t[m], Isa[m], color=C_GREEN, lw=2.4, label="$i_{sa}$ mô phỏng")
axA.axhline(I_pk, color=C_GREEN, ls=":", lw=1.4)
axA.axhline(I_pkN, color=C_REF, ls="--", lw=1.4)
axA.set_xlim(zA[0], zA[1]); axA.set_ylim(zA[2], zA[3])
axA.set_title("(A) Phóng to đỉnh dòng pha $i_{sa}$", fontweight="bold")
axA.xaxis.set_major_locator(MultipleLocator(0.002)); style(axA, xlabel=True)
xA = t_pk + 0.0022
darrow(axA, (xA, I_pk), (xA, I_pkN))
axA.text(zA[0] + 0.0004, I_pkN + 0.012, f"Nhãn: $\\hat{{I}}_N$ = √2·{vn(I_N, 2)} = {vn(I_pkN, 2)} A",
         color=C_REF, fontsize=9, va="bottom")
axA.text(zA[0] + 0.0004, I_pk - 0.012, f"Mô phỏng: $\\hat{{I}}$ = {vn(I_pk, 2)} A",
         color="#107010", fontsize=9, va="top")
axA.text(xA - 0.0003, (I_pk + I_pkN) / 2,
         f"$I_{{rms}}$ = {vn(I_rms, 2)} A\nso với $I_N$ = {vn(I_N, 2)} A\n→ lệch {vn(err(1.67, I_N), 2)}%",
         color=C_REF, fontsize=9, va="center", ha="right", bbox=BOX)


# --- Phóng to (B): lệch pha
m = (t >= zB[0]) & (t <= zB[1])
axB.plot(t[m], Va[m], color=C_PURPLE, lw=1.8)
axB.set_xlim(zB[0], zB[1]); axB.set_ylim(-400, 400)
axB.set_title("(B) Phóng to lệch pha $v_a$ – $i_{sa}$ (cosφ)", fontweight="bold")
axB.yaxis.set_major_locator(MultipleLocator(200)); axB.tick_params(axis="y", colors=C_PURPLE)
axB.xaxis.set_major_locator(MultipleLocator(0.001)); style(axB, xlabel=True)
axB.set_xlabel("Time (s)", labelpad=1)
axBb = axB.twinx()
axBb.plot(t[m], Isa[m], color=C_RED, lw=2.4)
axBb.set_ylim(-3.2, 3.2); axBb.grid(False); axBb.yaxis.set_major_formatter(comma)
axBb.tick_params(axis="y", colors=C_RED, direction="in")
axB.plot([tv0], [0], "o", ms=5, color=C_PURPLE, zorder=6)
axBb.plot([ti0], [0], "o", ms=5, color=C_RED, zorder=6)
axB.axvline(tv0, color=C_PURPLE, lw=0.9, ls=":")
axB.axvline(ti0, color=C_RED, lw=0.9, ls=":")
axB.axvline(tv0 + dt_N, color=C_REF, lw=1.2, ls="--")
darrow(axB, (tv0, -150), (ti0, -150), color="black")
axB.text((tv0 + ti0) / 2, -185, f"Δt = {vn(dt_mp*1e3, 2)} ms (mô phỏng)", ha="center", va="top", fontsize=9, bbox=BOX)
axB.text(tv0 + dt_N - 0.0001, 250, f"nhãn cosφ = {vn(PF_N, 2)}\n(Δt = {vn(dt_N*1e3, 2)} ms)",
         color=C_REF, fontsize=8.5, ha="right", va="center", bbox=BOX)
axB.text(zB[1] - 0.0001, -330,
         f"φ = 360°·f·Δt = {vn(phi_mp, 1)}°\ncosφ = {vn(PF_mp, 2)}  (lệch {vn(err(0.71, PF_N), 2)}%)",
         color="black", fontsize=9, ha="right", va="center", bbox=BOX)

# đường nối từ khung trong ô chính sang ô phóng to
for (src, xy, dst, xyd) in [(ax3, (zA[1], zA[3]), axA, (zA[0], zA[2])),
                            (ax4, (zB[1], 390), axB, (zB[0], 400))]:
    fig.add_artist(ConnectionPatch(xyA=xy, coordsA=src.transData, xyB=xyd, coordsB=dst.transData,
                                   color="#7F7F7F", lw=0.8, ls="-"))

for ext in ("png", "svg"):
    fig.savefig(os.path.join(OUT, f"Hinh13_kiem_chung_tham_so_chu_thich.{ext}"))
plt.close(fig)

# =================================================================== Hình tổng quan
step = 10                                        # giảm mẫu cho đồ thị toàn cảnh
fig, axs = plt.subplots(3, 1, figsize=(12.1, 5.43), sharex=True,
                        gridspec_kw=dict(hspace=0.42, left=0.055, right=0.985, top=0.955, bottom=0.085))
series = [(nm, C_GRAY, "Tốc độ quay $n_m$ (vòng/phút)", N_N, f"$n_N$ = {vn(N_N,0)} vg/ph (nhãn)"),
          (Tem, C_BLUE, "Mô-men điện từ $T_{em}$ (N·m)", P_N / (N_N * np.pi / 30), "$T_N$ = $P_N/\\omega_N$ = 4,97 N·m"),
          (Isa, C_GREEN, "Dòng điện pha A  $i_{sa}$ (A)", None, None)]
for a, (y, c, ttl, ref, lab) in zip(axs, series):
    a.plot(t[::step], y[::step], color=c, lw=1.6)
    a.set_title(ttl)
    a.axvspan(T0, T1, color="#FFD54F", alpha=0.35, lw=0)
    if ref is not None:
        a.axhline(ref, color=C_REF, ls="--", lw=1.2)
        a.text(1.2, ref + 0.06 * np.ptp(a.get_ylim()), lab, color=C_REF, fontsize=9, va="bottom", ha="left", bbox=BOX)
    style(a)
axs[2].axhline(I_pkN, color=C_REF, ls="--", lw=1.0); axs[2].axhline(-I_pkN, color=C_REF, ls="--", lw=1.0)
axs[2].text(0.25, -I_pkN - 0.6, f"±$\\hat{{I}}_N$ = ±{vn(I_pkN,2)} A (nhãn)", color=C_REF, fontsize=9, va="top")
axs[0].text((T0 + T1) / 2, 300, "Cửa sổ đo\nxác lập\n1,9–2,0 s\n(Hình 13)", ha="center", va="bottom", fontsize=8.5)
i_pk = np.argmax(abs(Isa))
axs[2].annotate(f"Dòng khởi động trực tiếp\n|$i_{{sa}}$|max = {vn(abs(Isa[i_pk]),1)} A",
                xy=(t[i_pk], Isa[i_pk]), xytext=(0.18, 10), fontsize=9, va="center",
                arrowprops=dict(arrowstyle="->", color="black", lw=0.8), bbox=BOX)
axs[2].set_xlim(0, 2); axs[2].set_xlabel("Time (s)", labelpad=1)
for a in axs:
    a.axvline(0.5, color="black", lw=0.9, ls=":")
axs[1].annotate("Đóng tải định mức\ntại t = 0,5 s", xy=(0.5, 7.5), xytext=(0.62, 11), fontsize=9, va="center",
                arrowprops=dict(arrowstyle="->", color="black", lw=0.8), bbox=BOX)
axs[0].text(0.25, 1000, "Khởi động không tải", fontsize=9, va="center", bbox=BOX)
style(axs[2], xlabel=True)
axs[2].tick_params(labelbottom=True); axs[2].xaxis.set_major_locator(MultipleLocator(0.25))
for ext in ("png", "svg"):
    fig.savefig(os.path.join(OUT, f"Hinh13_tong_quan_0-2s.{ext}"))
plt.close(fig)
print("Đã lưu hình vào:", OUT)
