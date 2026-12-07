# Luồng tính toán Excel (`00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx`)

> Luồng tính đi một chiều theo 7 tầng phụ thuộc từ thông số đầu vào (`Params`) → phân tích phụ tải & S-curve (`Phu_tai`) → 3 giá trị yêu cầu (`P_N,yc`, `M_N,yc`, `M_K,yc`) → chọn động cơ (`Catalogue` + `Chon_DC`) → ước lượng & hiệu chỉnh 14 tham số (`Tham_so_DC`) → chọn thiết bị đi kèm (`Thiet_bi`) → 19 điều kiện nghiệm thu (`Kiem_tra`).

---

## 1. Danh sách luồng tính theo tầng (Layer-by-layer)

### Tầng 0 — Đầu vào đề bài `[A]`, giả định công nghệ `[C]` & thông số Catalogue ban đầu
- **Đề bài `[A]` (`Params`):** $Q = 12{,}222\text{ kg}$ (`F-PA-01`), $m_{nh} = 222\text{ kg}$ (`F-PA-02`), $h = 12\text{ m}$ (`F-PA-06`), $v_{\max} = 0.12\text{ m/s}$ (`F-PA-10`), $a_{\max} = 0.5\text{ m/s}^2$ (`F-PA-11`), $\rho_{\max} = 2\text{ m/s}^3$ (`F-PA-12`).
- **Giả định nhóm `[C]` (`Params`):** $m_{xc} = 1800\text{ kg}$ (`F-PA-03`), $g = 9.81\text{ m/s}^2$ (`F-PA-07`), $D_{bx} = 0.25\text{ m}$ (`F-PA-13`), $w_0 = 0.015$ (`F-PA-14`), $\varphi = 0.2$ (`F-PA-15`), $\eta = 0.9$ (`F-PA-16`), $CD = 0.4$ (`F-PA-17`), $T_{ck} = 600\text{ s}$ (`F-PA-18`), $U_{\text{lưới}} = 380\text{ V}$ (`F-PA-19`), $\Delta U = 0.1$ (`F-PA-20`), $f = 50\text{ Hz}$ (`F-PA-21`), $a^* = 0.1\text{ m/s}^2$ (`F-PA-23`), $\rho^* = 0.4\text{ m/s}^3$ (`F-PA-24`), $\delta = 1.15$ (`F-PA-25`), $k_{\text{dẫn}} = 0.5$ (`F-PA-26`), $n_{ht} = 2$ (`F-PA-27`), hệ số an toàn (`F-PA-28..30`, `F-PA-34..36`), $\eta_{inv} = 0.97$ (`F-PA-33`), $k_{Fe} = 0.3$ (`F-PA-37`), $U_{chop} = 700\text{ V}$ (`F-PA-38`), kiểm tra bánh xe (`F-PA-40..42`).
- **Thông số Catalogue đầu vào (`Params` & `Catalogue`):** $U_N = 400\text{ V}$ (`F-PA-31`), $p = 2$ (`F-PA-32`), $i_{\text{thực}} = 155.34$ (`F-PA-39`), bảng 4 động cơ `DRN71MS4..DRN80M4` (`F-CA-02`, đặc biệt $J_{BMot} = 0.00262\text{ kg·m}^2$), 3 biến tần `ACS380` (`F-CA-04`), phanh `BE1`, hộp số `R87`, điện trở `Danotherm 210 Ω` (`F-CA-05`).

### Tầng 1 — Khối lượng, lực cản tĩnh, bám ray & kiểm tra bánh xe (`Params` + `Phu_tai` Mục A, A2)
1. Tổng khối lượng đầy tải $M_\Sigma = 14{,}244\text{ kg}$ (`F-PA-04`) và không tải $m_0 = 2{,}022\text{ kg}$ (`F-PA-05`). *(Nhánh phụ con lắc: $\omega_p$ `F-PA-08`, $T_p$ `F-PA-09` không đi tiếp vào chọn thiết bị).*
2. Động học bánh xe: $\omega_{bx} = 0.96\text{ rad/s}$ (`F-PT-01`), $n_{bx} = 9.17\text{ vg/ph}$ (`F-PT-02`).
3. Lực cản lăn & bám: $F_c = 2096.0\text{ N}$ (`F-PA-22` → `F-PT-03`), $F_{c,0} = 297.5\text{ N}$ (`F-PT-04`), $P_{\text{tĩnh}} = 279.5\text{ W}$ (`F-PT-05`), $F_{\text{bám}} = 13{,}973.4\text{ N}$ (`F-PT-06`).
4. Kiểm tra bánh xe $D_{bx} = 0.25\text{ m}$: $R_{tb}$ (`F-PT-07`), $R_{\max} = 41{,}037.2\text{ N}$ (`F-PT-08`), $R_{cp} = 50{,}000\text{ N}$ (`F-PT-09`), $k_{bx} = 1.218$ (`F-PT-10`) → **`KT-19` (`F-KT-19`)**.

### Tầng 2 — Quy đổi về trục động cơ & Quỹ đạo S-curve (`Phu_tai` Mục B, C)
1. Quy đổi cơ khí: $k_{qđ} = D_{bx}/(2i_{\text{thực}}) = 8.047\times 10^{-4}\text{ m/rad}$ (`F-PT-11`) → $\omega_m = 149.13\text{ rad/s}$ (`F-PT-12`), $n_m = 1424.05\text{ vg/ph}$ (`F-PT-13`), $M_c = 1.874\text{ N·m}$ (`F-PT-14`), $M_{c,0} = 0.266\text{ N·m}$ (`F-PT-15`), $J_{\text{tải}}$ (`F-PT-16`), $J_{\text{tải},0}$ (`F-PT-17`).
2. Thông số S-curve 7 đoạn: $T_j = 0.25\text{ s}$ (`F-PT-18`), $v_{\lim} = 0.025\text{ m/s}$ (`F-PT-19`) → **`KT-01..03`**, $T_a = 0.95\text{ s}$ (`F-PT-20`), $t_{acc} = 1.45\text{ s}$ (`F-PT-21`), $s_{acc} = 0.087\text{ m}$ (`F-PT-22`), hệ số tích phân bình phương gia tốc $f_2 = 0.7701$ (`F-PT-23`), $\theta_0 = 0.584^\circ$ (`F-PT-24`).

### Tầng 3 — Mô-men động, chu trình S3-40%, mô-men đẳng trị & 3 giá trị yêu cầu (`Phu_tai` Mục D, E, F, G)
1. Mô-men động (có dùng $J_{BMot}$ từ `Catalogue!H15`): $M_{\text{đg}} = 1.790\text{ N·m}$ (`F-PT-25`), $M_{\text{đg},0} = 0.533\text{ N·m}$ (`F-PT-26`).
2. Mô-men từng pha: $M_{\max} = 3.664\text{ N·m}$ (`F-PT-27`), $M_h = +0.084\text{ N·m}$ (`F-PT-28`), $M_{\max,0} = 0.800\text{ N·m}$ (`F-PT-29`), $M_{h,0} = -0.267\text{ N·m}$ (`F-PT-30`).
3. Chu trình S3-40% ($T_{ck} = 600\text{ s}$): $\Sigma t_{lv} = 240\text{ s}$ (`F-PT-31`), $\Sigma t_0 = 360\text{ s}$ (`F-PT-32`), $t_{ht} = 120\text{ s}$ (`F-PT-33`), $t_{\text{đều}} = 117.1\text{ s}$ (`F-PT-34`), $L_{ht} = 14.23\text{ m}$ (`F-PT-35`). Bảng 7 bước (`F-PT-43`) và chuỗi đồ thị 230 điểm $t_k, a(t_k), v(t_k), M_{\text{đầy}}(t_k), M_0(t_k)$ (`F-PT-44..48`).
4. Đẳng trị nhiệt: $\Sigma M^2 t = 428.60$ (`F-PT-36`), $\Sigma M^2 t_{,0} = 9.13$ (`F-PT-37`) → $M_{\text{đt}} = 1.3505\text{ N·m}$ (`F-PT-38`) → $P_{\text{đt}} = 201.40\text{ W}$ (`F-PT-39`).
5. **Ba giá trị yêu cầu chọn động cơ:**
   - $P_{N,yc} = 0.2417\text{ kW}$ (`F-PT-40`)
   - $M_{N,yc} = 1.8740\text{ N·m}$ (`F-PT-41`)
   - $M_{K,yc} = 4.3970\text{ N·m}$ (`F-PT-42`)

### Tầng 4 — So sánh & Chọn động cơ (`Catalogue` + `Chon_DC`)
1. Tính $M_K(-10\%)$ cho 4 ứng viên (`F-CD-04`).
2. So sánh 4 ứng viên với 3 điều kiện (`F-CD-01..03`, `F-CD-05..06`) + hệ số dự trữ `k_dt`, `k_λ`, `M_c/M_N`, `i_yc` (`F-CD-07..10`) + độ nhạy $a^*$ (`F-CD-11..14`).
3. Kết luận chọn ứng viên nhỏ nhất đạt 3 điều kiện: **`DRN71M4` (`sel_mot = 2`, `F-CA-01`)** → **`KT-06..09`**.
4. Hàm `INDEX` tại `Catalogue!H6:H15` (`F-CA-02`) xuất toàn bộ thông số `DRN71M4` sang Tầng 5 và Tầng 6.

### Tầng 5 — Ước lượng 14 tham số, hiệu chỉnh Solver & kiểm chứng mạch T (`Tham_so_DC`)
1. Nhãn máy & đại lượng lưới: $U_{ph}, I_{ph}, N_n, \cos\varphi, M_N, \lambda_K$ (`F-TS-01`), $\omega_s$ (`F-TS-02`), $N_s$ (`F-TS-03`).
2. 14 công thức ước lượng ban đầu (`F-TS-04..19`): $P_{e,n}, Z_{ph}, s_n, R_r, I_{sd,n}, I_{sq,n}, \omega_{sl,n}, T_r, X_\sigma, X_s, R_s, \sigma, T_s, L_r, L_s, L_m$.
3. Tách $R_{s,\text{hc}} = 17.247\,\Omega$ từ cân bằng tổn hao (`F-TS-20..23`).
4. Excel Solver tìm $(R_r', L_\sigma, L_m) = (17.312\,\Omega,\; 0.0731\text{ H},\; 0.9049\text{ H})$ (`F-TS-24`) tối thiểu hóa hàm mục tiêu $SS = 7.98\times 10^{-4}$ (`F-TS-40`) qua mạch thay thế hình T (`F-TS-25..39`).
5. Sai số lớn nhất bộ hiệu chỉnh $\varepsilon_{\max} = 1.86\% \le 5\%$ → **`KT-18` (`F-KT-18`)**.

### Tầng 6 — Chọn & kiểm tra thiết bị phụ trợ (`Thiet_bi`)
1. **Biến tần (`sel_inv = 1`, `ACS380-04xS-01A8-4`):** sơ đồ vòng tròn $\varphi_N, b, I_0, I_{q,N}$ → dòng đỉnh $I_{\text{đỉnh}} = 1.327\text{ A}$ (`F-TB-01..06`) → **`KT-10..11`**.
2. **Điện trở hãm (`Danotherm 210 Ω, 200 W`):** lực & công suất hãm ở $a_{\max}$ ($F_h, P_{dc} = 493.5\text{ W}$), công suất ở $a^*$ ($P_{dc}^* = 29.9\text{ W}$), khoảng chọn $[R_{h,\min}, R_{h,\max}] = [99, 933]\,\Omega$, $P_{\text{chop}}$ (`F-TB-07..13`) → **`KT-12..14`**.
3. **Phanh cơ (`SEW BE1 = 5 N·m`):** $M_{B,\min} = 3\text{ N·m}$, $M_{B,\max} = 10.12\text{ N·m}$ (`F-TB-14..16`) → **`KT-15..16`**.
4. **Hộp số & đóng cắt (`SEW R87`, cầu chì `4 A`, contactor `AF09`):** $M_{\text{ra}} = 512.3\text{ N·m} \le M_{a,\max} = 1550\text{ N·m}$ (`F-TB-17..18`) → **`KT-17`**.

### Tầng 7 — Bảng nghiệm thu tổng hợp 19 tiêu chí (`Kiem_tra`)
- Tổng hợp `KT-01` .. `KT-19` (`F-KT-01..19`) và đếm điều kiện lỗi `COUNTIF = 0` (`F-KT-20`) → **19/19 ĐẠT**.

---

## 2. Sơ đồ luồng tính (Mermaid)

```mermaid
flowchart TD
    PA["Tầng 0: Params [A] Đề bài & [C] Giả định<br/>(F-PA-01..42)"] --> PT_A["Tầng 1: Lực cản F_c, F_c0, F_bám & Bánh xe R_max, R_cp<br/>(F-PT-01..10)"]
    PT_A --> KT19["KT-19: Bánh xe R_max ≤ R_cp"]
    PT_A --> PT_B["Tầng 2: Quy đổi k_qđ, ω_m, M_c, M_c0<br/>(F-PT-11..17)"]
    PA --> PT_C["Tầng 2: Quỹ đạo S-curve T_j, v_lim, T_a, t_acc, f_2<br/>(F-PT-18..24)"]
    PT_C --> KT13["KT-01..03: Điều kiện S-curve & giới hạn a*, ρ*"]
    PT_A --> KT45["KT-04..05: Chống trượt bánh-ray"]

    CA_JB["Catalogue: J_BMot & 4 ứng viên DRN<br/>(F-CA-02)"] --> PT_D
    PT_B --> PT_D["Tầng 3: Mô-men động M_đg, M_max, M_h<br/>(F-PT-25..30)"]
    PT_C --> PT_E["Tầng 3: Chu trình S3-40% & Đẳng trị M_đt, P_đt<br/>(F-PT-31..39, F-PT-43..48)"]
    PT_D --> PT_E
    PT_E --> REQ["3 Giá trị yêu cầu:<br/>P_N,yc (0.242 kW) | M_N,yc (1.874 N·m) | M_K,yc (4.397 N·m)<br/>(F-PT-40..42)"]

    REQ --> CD["Tầng 4: Chon_DC — So sánh 4 ứng viên & Độ nhạy a*<br/>(F-CD-01..14)"]
    CA_JB --> CD
    CD --> SEL_M["Chọn DRN71M4 (sel_mot = 2)<br/>(F-CA-01 → INDEX H6:H15)"]
    SEL_M --> KT69["KT-06..09: Sai lệch v & 3 ĐK chọn ĐC"]

    SEL_M --> TS_14["Tầng 5: Tham_so_DC — 14 công thức ban đầu<br/>(F-TS-01..19)"]
    SEL_M --> TS_HC["Tầng 5: Tách R_s từ ΣΔP & Excel Solver (R_r', L_σ, L_m)<br/>(F-TS-20..24)"]
    TS_14 --> TS_T["Kiểm chứng Mạch T & Sai số ε_max = 1.86%<br/>(F-TS-25..40)"]
    TS_HC --> TS_T
    TS_T --> KT18["KT-18: ε_max ≤ 5%"]

    SEL_M --> TB_INV["Tầng 6: Thiet_bi — Biến tần ACS380-01A8-4 & I_đỉnh<br/>(F-CA-03..04, F-TB-01..06)"]
    PT_D --> TB_INV
    TB_INV --> KT1011["KT-10..11: I_N ≤ I_Hd & I_đỉnh ≤ 1.5·I_Hd"]

    PT_A --> TB_RH["Tầng 6: Điện trở hãm R_h = 210 Ω<br/>(F-TB-07..13)"]
    TB_INV --> TB_RH
    TB_RH --> KT1214["KT-12..14: P_dc ≤ P_BRmax & R_min ≤ R_h ≤ R_max"]

    PT_B --> TB_PH["Tầng 6: Phanh BE1 (5 N·m) & Hộp số R87 (M_ra)<br/>(F-CA-05, F-TB-14..18)"]
    PT_D --> TB_PH
    TB_PH --> KT1517["KT-15..17: M_B ∈ [M_B,min, M_B,max] & M_ra ≤ M_a,max"]

    KT19 --> KT_ALL["Tầng 7: Kiem_tra tổng hợp — 19/19 ĐẠT<br/>(F-KT-20: COUNTIF = 0)"]
    KT13 --> KT_ALL
    KT45 --> KT_ALL
    KT69 --> KT_ALL
    KT18 --> KT_ALL
    KT1011 --> KT_ALL
    KT1214 --> KT_ALL
    KT1517 --> KT_ALL
```
