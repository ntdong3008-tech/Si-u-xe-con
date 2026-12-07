# Danh mục công thức & thông số Excel (`00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx`)

> **Phạm vi trích xuất:** Toàn bộ 8 sheet (`Info`, `Params`, `Phu_tai`, `Catalogue`, `Chon_DC`, `Tham_so_DC`, `Thiet_bi`, `Kiem_tra`) với **2.898 ô có giá trị**, trong đó có **1.483 ô công thức**.  
> **Defined Names (Named Ranges):** Không có (`xl/workbook.xml` không chứa thẻ `<definedNames>`). Thay vào đó, cột `A` mỗi sheet dùng mã nội bộ (vd `Q`, `mnh`, `Fc`, `CT1..CT14`, `KT-01..KT-19`).  
> **Biểu đồ:** Sheet `Phu_tai` chứa 3 đồ thị Scatter (`Vận tốc v(t)`, `Gia tốc a(t)`, `Mô-men trục động cơ`) vẽ từ bảng `Phu_tai!I2:M231`.

## Tổng hợp số lượng mã công thức theo sheet

| Sheet | Tiền tố | Số mã | Số ô công thức | Ghi chú gộp |
|---|---|---:|---:|---|
| `Info` | — | 0 | 0 | Sheet giới thiệu, quy ước nguồn `[A]/[B]/[C]/[W-xx]/[R..]` |
| `Params` | `F-PA` | 42 | 5 | 7 đầu vào đề bài `[A]`, 30 giả định/catalogue `[C]`, 5 công thức tính `[B]` |
| `Phu_tai` | `F-PT` | 48 | 1.213 | Gộp bảng chu trình `C64:E71` (22 ô) và bảng S-curve `I2:M231` (1.148 ô) thành 6 mã (`F-PT-43`..`F-PT-48`) |
| `Catalogue` | `F-CA` | 5 | 20 | Gộp 10 ô `INDEX` động cơ (`H6:H15`) và 10 ô `INDEX` biến tần (`H17:H26`) |
| `Chon_DC` | `F-CD` | 14 | 79 | Gộp 4 cột ứng viên (`E..H`) và 5 dòng bảng độ nhạy `a*` (`B21:G25`) |
| `Tham_so_DC` | `F-TS` | 40 | 87 | 14 công thức + `L_s`, 4 công thức cân bằng tổn hao + 3 biến Solver, gộp cặp cột D/G mạch T (`D38:G66`) |
| `Thiet_bi` | `F-TB` | 18 | 21 | Tính dòng đỉnh biến tần, `R_h`, phanh `BE1`, hộp số `R87`, cầu chì/contactor |
| `Kiem_tra` | `F-KT` | 20 | 58 | 19 điều kiện `KT-01`..`KT-19` (mỗi dòng gồm C, D, E) + ô tổng hợp `COUNTIF` (`E22`) |
| **Tổng** | — | **187** | **1.483** | Toàn bộ ô công thức được ánh xạ đầy đủ, không sót ô nào |

---

## 1. Sheet `Params` — Thông số đầu vào, giả định và tính toán sơ bộ (`F-PA-01` .. `F-PA-42`)

> **Quy ước ô trong sheet:** Cột `D` có 37 ô nền vàng (`#FFF2CC`) là ô nhập hằng số/đầu vào; 5 ô công thức (`D6, D7, D10, D11, D24`) mang loại `[B]`.

### Bảng tổng hợp hằng số & giả định đầu vào (37 ô nền vàng trong `Params`)

| Mã | Ký hiệu | Tên đại lượng | Ô | Giá trị ($x=2$) | Đơn vị | Nguồn ghi trong Excel | Loại |
|---|---|---|---|---:|---|---|---|
| `F-PA-01` | $Q$ | Tải trọng nâng định mức (P-01) | `Params!D3` | `12222` | `kg` | Đề bài x = 2 / `[A]` | đầu vào đề bài |
| `F-PA-02` | $m_{nh}$ | Khối lượng cơ cấu nâng hạ (P-02) | `Params!D4` | `222` | `kg` | Đề bài x = 2 / `[A]` | đầu vào đề bài |
| `F-PA-03` | $m_{xc}$ | Khối lượng xe con (P-03) | `Params!D5` | `1800` | `kg` | SSoT P-03 (`≈ 15% Q`) / `[C]` | giả định nhóm |
| `F-PA-06` | $h$ | Chiều dài cáp lớn nhất (P-06) | `Params!D8` | `12` | `m` | Đề bài x = 2 / `[A]` | đầu vào đề bài |
| `F-PA-07` | $g$ | Gia tốc trọng trường (P-18) | `Params!D9` | `9.81` | `m/s²` | `[C]` | giả định nhóm |
| `F-PA-10` | $v_{\max}$ | Vận tốc di chuyển lớn nhất (P-09) | `Params!D12` | `0.12` | `m/s` | Đề bài x = 2 (`SRS-PERM-02 ±5%`) / `[A]` | đầu vào đề bài |
| `F-PA-11` | $a_{\max}$ | Gia tốc cho phép lớn nhất (P-10) | `Params!D13` | `0.5` | `m/s²` | Đề bài (`CR-09`) / `[A]` | đầu vào đề bài |
| `F-PA-12` | $\rho_{\max}$ | Độ giật cho phép lớn nhất (P-11) | `Params!D14` | `2` | `m/s³` | Đề bài (`CR-09`) / `[A]` | đầu vào đề bài |
| `F-PA-13` | $D_{bx}$ | Đường kính bánh xe (P-12) | `Params!D15` | `0.25` | `m` | SSoT P-12 / `[C]` | giả định nhóm |
| `F-PA-14` | $w_0$ | Suất cản lăn (P-13) | `Params!D16` | `0.015` | `-` | SSoT P-13 (`0.013–0.018`) / `[C]` | giả định nhóm |
| `F-PA-15` | $\varphi$ | Hệ số bám bánh thép/ray (P-14) | `Params!D17` | `0.2` | `-` | SSoT P-14 / `[C]` | giả định nhóm |
| `F-PA-16` | $\eta$ | Hiệu suất cơ khí (P-15) | `Params!D18` | `0.9` | `-` | SSoT P-15 / `[C]` | giả định nhóm |
| `F-PA-17` | $CD$ | Hệ số đóng điện S3 (P-17) | `Params!D19` | `0.4` | `-` | IEC 60034-1 `[R4]` tr.23 (`S3-40%`) / `[C]` | giả định nhóm |
| `F-PA-18` | $T_{ck}$ | Chu kỳ chuẩn S3 (P-17) | `Params!D20` | `600` | `s` | IEC 60034-1 `[R4]` tr.23 (`10 phút`) / `[C]` | giả định nhóm |
| `F-PA-19` | $U_{\text{lưới}}$ | Điện áp lưới danh định (P-19) | `Params!D21` | `380` | `V` | SSoT P-19 (`Dao động ±10%`) / `[C]` | giả định nhóm |
| `F-PA-20` | $\Delta U$ | Dao động điện áp lưới (P-19) | `Params!D22` | `0.1` | `-` | SSoT P-19 / `[C]` | giả định nhóm |
| `F-PA-21` | $f$ | Tần số lưới (P-19) | `Params!D23` | `50` | `Hz` | SSoT P-19 / `[C]` | giả định nhóm |
| `F-PA-23` | $a^*$ | Gia tốc đặt S-curve (CR-19) | `Params!D26` | `0.1` | `m/s²` | CR-19 / `[C]` | giả định nhóm |
| `F-PA-24` | $\rho^*$ | Độ giật đặt S-curve (CR-19) | `Params!D27` | `0.4` | `m/s³` | CR-19 (`ρ*/a*=4 s⁻¹ ⇒ Tj=0.25s`) / `[C]` | giả định nhóm |
| `F-PA-25` | $\delta$ | Hệ số kể quán tính hộp số, khớp nối | `Params!D28` | `1.15` | `-` | WORKFLOW §4.2-B4 (`J_B` cộng riêng) / `[C]` | giả định nhóm |
| `F-PA-26` | $k_{\text{dẫn}}$ | Tỷ lệ trọng lượng trên bánh dẫn | `Params!D29` | `0.5` | `-` | SAD §3.2 (`2/4 bánh dẫn`) / `[C]` | giả định nhóm |
| `F-PA-27` | $n_{ht}$ | Số hành trình mỗi chu kỳ S3 | `Params!D30` | `2` | `-` | SSoT Phần 1b (`1 Tiến đầy + 1 Lùi không`) / `[C]` | giả định nhóm |
| `F-PA-28` | $k_{\text{bám},\min}$ | Hệ số an toàn bám tối thiểu | `Params!D31` | `1.2` | `-` | SRS-PERM-01 / `[C]` | giả định nhóm |
| `F-PA-29` | $k_{dt,\min}$ | Hệ số dự trữ nhiệt tối thiểu | `Params!D32` | `1.2` | `-` | SRS-PERM-04 / `[C]` | giả định nhóm |
| `F-PA-30` | $k_{\lambda,\min}$ | Hệ số dự trữ quá tải mô-men tối thiểu | `Params!D33` | `1.2` | `-` | Giả định nhóm / `[C]` | giả định nhóm |
| `F-PA-31` | $U_N$ | Điện áp định mức động cơ | `Params!D34` | `400` | `V` | `[W-01]` (`Động cơ DRN 400 V/50 Hz`) / `[C]` | tra catalogue |
| `F-PA-32` | $p$ | Số đôi cực | `Params!D35` | `2` | `-` | `[W-01]` (`Động cơ 4 cực`) / `[C]` | tra catalogue |
| `F-PA-33` | $\eta_{inv}$ | Hiệu suất biến tần | `Params!D36` | `0.97` | `-` | Giả định (`Giá trị điển hình`) / `[C]` | giả định nhóm |
| `F-PA-34` | $k_p$ | Hệ số an toàn phanh giữ | `Params!D37` | `1.25` | `-` | TCVN 4244 §1.5.3.3 `[R1]` / `[C]` | giả định nhóm |
| `F-PA-35` | $M_{hold}/M_N$ | Mô-men thử trước khi nhả phanh | `Params!D38` | `1` | `-` | SDD §5 / `[C]` | giả định nhóm |
| `F-PA-36` | $k_{\text{thử}}$ | Hệ số dự trữ phanh khi thử mô-men | `Params!D39` | `1.2` | `-` | SDD §5 / `[C]` | giả định nhóm |
| `F-PA-37` | $k_{Fe}$ | Tỷ lệ tổn hao sắt + cơ + phụ / tổng tổn hao | `Params!D40` | `0.3` | `-` | Giả định (`tách R_s`) / `[C]` | giả định nhóm |
| `F-PA-38` | $U_{chop}$ | Ngưỡng mở chopper | `Params!D41` | `700` | `V` | SRS Baseline A §4 #3 (`CR-17`) / `[C]` | giả định nhóm |
| `F-PA-39` | $i_{\text{thực}}$ | Tỷ số truyền hộp số SEW R87 | `Params!D42` | `155.34` | `-` | `[W-06]` (`SEW Drive Selection`) / `[C]` | tra catalogue |
| `F-PA-40` | $k_{\text{lệch}}$ | Tỷ lệ tải treo dồn về một phía ray | `Params!D44` | `0.6` | `-` | Giả định nhóm (`0.6 = lệch bảo thủ`) / `[C]` | giả định nhóm |
| `F-PA-41` | $p_{cp}$ | Áp lực đường tiếp xúc cho phép bánh/ray | `Params!D45` | `5` | `N/mm²` | Giả định nhóm — cần đối chiếu giáo trình máy trục / `[C]` | giả định nhóm |
| `F-PA-42` | $b_{hd}$ | Bề rộng tiếp xúc hữu ích đầu ray | `Params!D46` | `40` | `mm` | Giả định nhóm (`Ray ≈ 45 mm trừ bán kính lượn`) / `[C]` | giả định nhóm |

*(Lưu ý: `F-PA-11` (`Params!D13`, $a_{\max}$) được gán loại `[A]` theo ghi chú "Đề bài" và "Giới hạn trên (CR-09)" trong Excel, dù thực tế $a \le 0.5\text{ m/s}^2$ là ngưỡng chung đề bài.)*

### Các công thức tính toán trong `Params` (5 ô công thức `[B]`)

- **Mã:** `F-PA-04`
  - **Tên đại lượng:** Tổng khối lượng đầy tải (P-04)
  - **Ký hiệu:** $M_\Sigma$
  - **Ô Excel:** `Params!D6`
  - **Công thức Excel:** `=Params!$D$3+Params!$D$4+Params!$D$5`
  - **Công thức toán:** $M_\Sigma = Q + m_{nh} + m_{xc}$
  - **Giá trị ($x=2$):** `14244` `kg`
  - **Phụ thuộc:** `F-PA-01`, `F-PA-02`, `F-PA-03`
  - **Ghi chú nguồn (Excel):** `M_Σ = Q + m_nh + m_xc` | `[B]`
  - **Loại:** tính toán

- **Mã:** `F-PA-05`
  - **Tên đại lượng:** Tổng khối lượng không tải (P-05)
  - **Ký hiệu:** $m_0$
  - **Ô Excel:** `Params!D7`
  - **Công thức Excel:** `=Params!$D$4+Params!$D$5`
  - **Công thức toán:** $m_0 = m_{nh} + m_{xc}$
  - **Giá trị ($x=2$):** `2022` `kg`
  - **Phụ thuộc:** `F-PA-02`, `F-PA-03`
  - **Ghi chú nguồn (Excel):** `m_0 = m_nh + m_xc` | `[B]`
  - **Loại:** tính toán

- **Mã:** `F-PA-08`
  - **Tên đại lượng:** Tần số góc con lắc (P-07)
  - **Ký hiệu:** $\omega_p$
  - **Ô Excel:** `Params!D10`
  - **Công thức Excel:** `=SQRT(Params!$D$9/Params!$D$8)`
  - **Công thức toán:** $\omega_p = \sqrt{\dfrac{g}{h}}$
  - **Giá trị ($x=2$):** `0.9041570660012562` `rad/s`
  - **Phụ thuộc:** `F-PA-07`, `F-PA-06`
  - **Ghi chú nguồn (Excel):** `ω_p = √(g/h)` | `[B]`
  - **Loại:** tính toán

- **Mã:** `F-PA-09`
  - **Tên đại lượng:** Chu kỳ con lắc (P-08)
  - **Ký hiệu:** $T_p$
  - **Ô Excel:** `Params!D11`
  - **Công thức Excel:** `=2*PI()/Params!$D$10`
  - **Công thức toán:** $T_p = \dfrac{2\pi}{\omega_p}$
  - **Giá trị ($x=2$):** `6.9492188287237875` `s`
  - **Phụ thuộc:** `F-PA-08`
  - **Ghi chú nguồn (Excel):** `T_p = 2π/ω_p` | `[B]` *(Không có ô nào khác tham chiếu `T_p` trong bản rút gọn)*
  - **Loại:** tính toán

- **Mã:** `F-PA-22`
  - **Tên đại lượng:** Lực cản tĩnh đầy tải (P-20)
  - **Ký hiệu:** $F_c$
  - **Ô Excel:** `Params!D24`
  - **Công thức Excel:** `=Params!$D$6*Params!$D$9*Params!$D$16`
  - **Công thức toán:** $F_c = M_\Sigma \cdot g \cdot w_0$
  - **Giá trị ($x=2$):** `2096.0046` `N`
  - **Phụ thuộc:** `F-PA-04`, `F-PA-07`, `F-PA-14`
  - **Ghi chú nguồn (Excel):** `F_c = M_Σ·g·w_0` | `[B]`
  - **Loại:** tính toán

---

## 2. Sheet `Phu_tai` — Phụ tải, kiểm tra bánh xe, quy đổi, S-curve, S3 và yêu cầu (`F-PT-01` .. `F-PT-48`)

### Mục A. Động học và phụ tải tĩnh

- **Mã:** `F-PT-01`
  - **Tên đại lượng:** Tốc độ góc trục bánh xe
  - **Ký hiệu:** $\omega_{bx}$
  - **Ô Excel:** `Phu_tai!D3`
  - **Công thức Excel:** `=2*Params!$D$12/Params!$D$15`
  - **Công thức toán:** $\omega_{bx} = \dfrac{2 v_{\max}}{D_{bx}}$
  - **Giá trị ($x=2$):** `0.96` `rad/s`
  - **Phụ thuộc:** `F-PA-10`, `F-PA-13`
  - **Ghi chú nguồn (Excel):** `ω_bx = 2·v_max/D_bx` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-02`
  - **Tên đại lượng:** Tốc độ quay bánh xe
  - **Ký hiệu:** $n_{bx}$
  - **Ô Excel:** `Phu_tai!D4`
  - **Công thức Excel:** `=Phu_tai!$D$3*60/(2*PI())`
  - **Công thức toán:** $n_{bx} = \dfrac{60 \omega_{bx}}{2\pi}$
  - **Giá trị ($x=2$):** `9.16732472209317` `vg/ph`
  - **Phụ thuộc:** `F-PT-01`
  - **Ghi chú nguồn (Excel):** `n_bx = 60·ω_bx/(2π)` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-03`
  - **Tên đại lượng:** Lực cản tĩnh đầy tải
  - **Ký hiệu:** $F_c$
  - **Ô Excel:** `Phu_tai!D5`
  - **Công thức Excel:** `=Params!$D$24`
  - **Công thức toán:** $F_c = M_\Sigma \cdot g \cdot w_0$
  - **Giá trị ($x=2$):** `2096.0046` `N`
  - **Phụ thuộc:** `F-PA-22`
  - **Ghi chú nguồn (Excel):** `F_c = M_Σ·g·w_0 (= P-20)` | `TCVN 4244 §2.4.7.2.2 [R1]`
  - **Loại:** tính toán

- **Mã:** `F-PT-04`
  - **Tên đại lượng:** Lực cản tĩnh không tải
  - **Ký hiệu:** $F_{c,0}$
  - **Ô Excel:** `Phu_tai!D6`
  - **Công thức Excel:** `=Params!$D$7*Params!$D$9*Params!$D$16`
  - **Công thức toán:** $F_{c,0} = m_0 \cdot g \cdot w_0$
  - **Giá trị ($x=2$):** `297.53729999999996` `N`
  - **Phụ thuộc:** `F-PA-05`, `F-PA-07`, `F-PA-14`
  - **Ghi chú nguồn (Excel):** `F_c,0 = m_0·g·w_0` | `TCVN 4244 §2.4.7.2.2 [R1]`
  - **Loại:** tính toán

- **Mã:** `F-PT-05`
  - **Tên đại lượng:** Công suất cản tĩnh đầy tải
  - **Ký hiệu:** $P_{\text{tĩnh}}$
  - **Ô Excel:** `Phu_tai!D7`
  - **Công thức Excel:** `=Phu_tai!$D$5*Params!$D$12/Params!$D$18`
  - **Công thức toán:** $P_{\text{tĩnh}} = \dfrac{F_c \cdot v_{\max}}{\eta}$
  - **Giá trị ($x=2$):** `279.46728` `W`
  - **Phụ thuộc:** `F-PT-03`, `F-PA-10`, `F-PA-16`
  - **Ghi chú nguồn (Excel):** `P_tĩnh = F_c·v_max/η` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-06`
  - **Tên đại lượng:** Lực bám bánh dẫn đầy tải
  - **Ký hiệu:** $F_{\text{bám}}$
  - **Ô Excel:** `Phu_tai!D8`
  - **Công thức Excel:** `=Params!$D$17*Params!$D$29*Params!$D$6*Params!$D$9`
  - **Công thức toán:** $F_{\text{bám}} = \varphi \cdot k_{\text{dẫn}} \cdot M_\Sigma \cdot g$
  - **Giá trị ($x=2$):** `13973.364000000001` `N`
  - **Phụ thuộc:** `F-PA-15`, `F-PA-26`, `F-PA-04`, `F-PA-07`
  - **Ghi chú nguồn (Excel):** `F_bám = φ·k_dẫn·M_Σ·g` | `Bài 4 [R5] slide 43`
  - **Loại:** tính toán

### Mục A2. Kiểm tra đường kính bánh xe $D_{bx} = 0.25\text{ m}$ (4 bánh, 2 ray)

- **Mã:** `F-PT-07`
  - **Tên đại lượng:** Tải trọng bánh xe trung bình (đầy tải)
  - **Ký hiệu:** $R_{tb}$
  - **Ô Excel:** `Phu_tai!D10`
  - **Công thức Excel:** `=Params!$D$6*Params!$D$9/4`
  - **Công thức toán:** $R_{tb} = \dfrac{M_\Sigma \cdot g}{4}$
  - **Giá trị ($x=2$):** `34933.41` `N`
  - **Phụ thuộc:** `F-PA-04`, `F-PA-07`
  - **Ghi chú nguồn (Excel):** `R_tb = M_Σ·g/4`
  - **Loại:** tính toán

- **Mã:** `F-PT-08`
  - **Tên đại lượng:** Tải trọng bánh xe lớn nhất (móc lệch về một ray)
  - **Ký hiệu:** $R_{\max}$
  - **Ô Excel:** `Phu_tai!D11`
  - **Công thức Excel:** `=(Params!$D$44*(Params!$D$3+Params!$D$4)+0.5*Params!$D$5)*Params!$D$9/2`
  - **Công thức toán:** $R_{\max} = \dfrac{\left[k_{\text{lệch}}(Q + m_{nh}) + 0.5\, m_{xc}\right] g}{2}$
  - **Giá trị ($x=2$):** `41037.192` `N`
  - **Phụ thuộc:** `F-PA-40`, `F-PA-01`, `F-PA-02`, `F-PA-03`, `F-PA-07`
  - **Ghi chú nguồn (Excel):** `R_max = [k_lệch·(Q + m_nh) + 0.5·m_xc]·g/2`
  - **Loại:** tính toán

- **Mã:** `F-PT-09`
  - **Tên đại lượng:** Tải trọng bánh xe cho phép (áp lực đường tiếp xúc)
  - **Ký hiệu:** $R_{cp}$
  - **Ô Excel:** `Phu_tai!D12`
  - **Công thức Excel:** `=Params!$D$45*Params!$D$15*1000*Params!$D$46`
  - **Công thức toán:** $R_{cp} = p_{cp} \cdot (1000\,D_{bx}) \cdot b_{hd}$
  - **Giá trị ($x=2$):** `50000` `N`
  - **Phụ thuộc:** `F-PA-41`, `F-PA-13`, `F-PA-42`
  - **Ghi chú nguồn (Excel):** `R_cp = p_cp·D_bx·b_hd (D tính bằng mm)` | `Dạng kiểm tra áp lực đường (bánh trụ/ray đầu phẳng)`
  - **Loại:** tính toán

- **Mã:** `F-PT-10`
  - **Tên đại lượng:** Hệ số dự trữ bánh xe
  - **Ký hiệu:** $k_{bx} = R_{cp}/R_{\max}$
  - **Ô Excel:** `Phu_tai!D13` *(ô nền xanh lá)*
  - **Công thức Excel:** `=Phu_tai!$D$12/Phu_tai!$D$11`
  - **Công thức toán:** $k_{bx} = \dfrac{R_{cp}}{R_{\max}}$
  - **Giá trị ($x=2$):** `1.2184069514307898` `-`
  - **Phụ thuộc:** `F-PT-09`, `F-PT-08`
  - **Ghi chú nguồn (Excel):** `≥ 1: D_bx = 0.25 m đủ` *(Ghi chú `Phu_tai!D14`: `Dnote = "Không"` — $D_{bx}$ không ảnh hưởng tới chọn cỡ động cơ vì $M_c = F_c v/(\eta\omega_N)$)*
  - **Loại:** kiểm tra

### Mục B. Quy đổi về trục động cơ

- **Mã:** `F-PT-11`
  - **Tên đại lượng:** Hệ số quy đổi tịnh tiến – quay
  - **Ký hiệu:** $k_{qđ}$
  - **Ô Excel:** `Phu_tai!D16`
  - **Công thức Excel:** `=Params!$D$15/(2*Params!$D$42)`
  - **Công thức toán:** $k_{qđ} = \dfrac{D_{bx}}{2\, i_{\text{thực}}}$
  - **Giá trị ($x=2$):** `0.0008046864941418823` `m/rad`
  - **Phụ thuộc:** `F-PA-13`, `F-PA-39`
  - **Ghi chú nguồn (Excel):** `k = D_bx/(2·i)` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-12`
  - **Tên đại lượng:** Tốc độ góc động cơ khi xe chạy $v_{\max}$
  - **Ký hiệu:** $\omega_m$
  - **Ô Excel:** `Phu_tai!D17`
  - **Công thức Excel:** `=Params!$D$12/Phu_tai!$D$16`
  - **Công thức toán:** $\omega_m = \dfrac{v_{\max}}{k_{qđ}}$
  - **Giá trị ($x=2$):** `149.1264` `rad/s`
  - **Phụ thuộc:** `F-PA-10`, `F-PT-11`
  - **Ghi chú nguồn (Excel):** `ω_m = v_max/k` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-13`
  - **Tên đại lượng:** Tốc độ quay động cơ khi xe chạy $v_{\max}$
  - **Ký hiệu:** $n_m$
  - **Ô Excel:** `Phu_tai!D18`
  - **Công thức Excel:** `=Phu_tai!$D$17*60/(2*PI())`
  - **Công thức toán:** $n_m = \dfrac{60\, \omega_m}{2\pi}$
  - **Giá trị ($x=2$):** `1424.052222329953` `vg/ph`
  - **Phụ thuộc:** `F-PT-12`
  - **Ghi chú nguồn (Excel):** `n_m = 60·ω_m/(2π)`
  - **Loại:** tính toán

- **Mã:** `F-PT-14`
  - **Tên đại lượng:** Mô-men cản đầy tải quy về trục động cơ
  - **Ký hiệu:** $M_c$
  - **Ô Excel:** `Phu_tai!D19`
  - **Công thức Excel:** `=Phu_tai!$D$5*Phu_tai!$D$16/Params!$D$18`
  - **Công thức toán:** $M_c = \dfrac{F_c \cdot k_{qđ}}{\eta}$
  - **Giá trị ($x=2$):** `1.874029548088065` `N·m`
  - **Phụ thuộc:** `F-PT-03`, `F-PT-11`, `F-PA-16`
  - **Ghi chú nguồn (Excel):** `M_c = F_c·k/η` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-15`
  - **Tên đại lượng:** Mô-men cản không tải quy về trục động cơ
  - **Ký hiệu:** $M_{c,0}$
  - **Ô Excel:** `Phu_tai!D20`
  - **Công thức Excel:** `=Phu_tai!$D$6*Phu_tai!$D$16/Params!$D$18`
  - **Công thức toán:** $M_{c,0} = \dfrac{F_{c,0} \cdot k_{qđ}}{\eta}$
  - **Giá trị ($x=2$):** `0.26602694090382384` `N·m`
  - **Phụ thuộc:** `F-PT-04`, `F-PT-11`, `F-PA-16`
  - **Ghi chú nguồn (Excel):** `M_c,0 = F_c,0·k/η` | `Bài 3 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-16`
  - **Tên đại lượng:** Quán tính tải quy đổi đầy tải
  - **Ký hiệu:** $J_{\text{tải}}$
  - **Ô Excel:** `Phu_tai!D21`
  - **Công thức Excel:** `=Params!$D$28*Params!$D$6*Phu_tai!$D$16^2`
  - **Công thức toán:** $J_{\text{tải}} = \delta \cdot M_\Sigma \cdot k_{qđ}^2$
  - **Giá trị ($x=2$):** `0.010606771908346625` `kg·m²`
  - **Phụ thuộc:** `F-PA-25`, `F-PA-04`, `F-PT-11`
  - **Ghi chú nguồn (Excel):** `J_tải = δ·M_Σ·k²` | `Bài 3 [R5]` *(Xem mục Nghi vấn #3: không chia $\eta$, không được `F-PT-25` tham chiếu trực tiếp)*
  - **Loại:** tính toán

- **Mã:** `F-PT-17`
  - **Tên đại lượng:** Quán tính tải quy đổi không tải
  - **Ký hiệu:** $J_{\text{tải},0}$
  - **Ô Excel:** `Phu_tai!D22`
  - **Công thức Excel:** `=Params!$D$28*Params!$D$7*Phu_tai!$D$16^2`
  - **Công thức toán:** $J_{\text{tải},0} = \delta \cdot m_0 \cdot k_{qđ}^2$
  - **Giá trị ($x=2$):** `0.0015056790788175282` `kg·m²`
  - **Phụ thuộc:** `F-PA-25`, `F-PA-05`, `F-PT-11`
  - **Ghi chú nguồn (Excel):** `J_tải,0 = δ·m_0·k²` | `Bài 3 [R5]`
  - **Loại:** tính toán

### Mục C. Quỹ đạo S-curve 7 đoạn với lượng đặt $a^*, \rho^*$

- **Mã:** `F-PT-18`
  - **Tên đại lượng:** Thời gian tăng/giảm độ giật
  - **Ký hiệu:** $T_j$
  - **Ô Excel:** `Phu_tai!D24`
  - **Công thức Excel:** `=Params!$D$26/Params!$D$27`
  - **Công thức toán:** $T_j = \dfrac{a^*}{\rho^*}$
  - **Giá trị ($x=2$):** `0.25` `s`
  - **Phụ thuộc:** `F-PA-23`, `F-PA-24`
  - **Ghi chú nguồn (Excel):** `T_j = a*/ρ*` | `[R9-11]`
  - **Loại:** tính toán

- **Mã:** `F-PT-19`
  - **Tên đại lượng:** Vận tốc ngưỡng để có đoạn gia tốc không đổi
  - **Ký hiệu:** $v_{\lim}$
  - **Ô Excel:** `Phu_tai!D25`
  - **Công thức Excel:** `=Params!$D$26^2/Params!$D$27`
  - **Công thức toán:** $v_{\lim} = \dfrac{(a^*)^2}{\rho^*}$
  - **Giá trị ($x=2$):** `0.025000000000000005` `m/s`
  - **Phụ thuộc:** `F-PA-23`, `F-PA-24`
  - **Ghi chú nguồn (Excel):** `v_lim = a*²/ρ* (phải < v_max)` | `[R9-11]`
  - **Loại:** tính toán

- **Mã:** `F-PT-20`
  - **Tên đại lượng:** Thời gian gia tốc không đổi
  - **Ký hiệu:** $T_a$
  - **Ô Excel:** `Phu_tai!D26`
  - **Công thức Excel:** `=Params!$D$12/Params!$D$26-Phu_tai!$D$24`
  - **Công thức toán:** $T_a = \dfrac{v_{\max}}{a^*} - T_j$
  - **Giá trị ($x=2$):** `0.95` `s`
  - **Phụ thuộc:** `F-PA-10`, `F-PA-23`, `F-PT-18`
  - **Ghi chú nguồn (Excel):** `T_a = v_max/a* − T_j` | `[R9-11]`
  - **Loại:** tính toán

- **Mã:** `F-PT-21`
  - **Tên đại lượng:** Thời gian tăng tốc (= thời gian giảm tốc)
  - **Ký hiệu:** $t_{acc}$
  - **Ô Excel:** `Phu_tai!D27`
  - **Công thức Excel:** `=2*Phu_tai!$D$24+Phu_tai!$D$26`
  - **Công thức toán:** $t_{acc} = 2 T_j + T_a$
  - **Giá trị ($x=2$):** `1.45` `s`
  - **Phụ thuộc:** `F-PT-18`, `F-PT-20`
  - **Ghi chú nguồn (Excel):** `t_acc = 2·T_j + T_a` | `[R9-11]`
  - **Loại:** tính toán

- **Mã:** `F-PT-22`
  - **Tên đại lượng:** Quãng đường tăng tốc
  - **Ký hiệu:** $s_{acc}$
  - **Ô Excel:** `Phu_tai!D28`
  - **Công thức Excel:** `=Params!$D$12*Phu_tai!$D$27/2`
  - **Công thức toán:** $s_{acc} = \dfrac{v_{\max} \cdot t_{acc}}{2}$
  - **Giá trị ($x=2$):** `0.087` `m`
  - **Phụ thuộc:** `F-PA-10`, `F-PT-21`
  - **Ghi chú nguồn (Excel):** `s_acc = v_max·t_acc/2 (đối xứng)`
  - **Loại:** tính toán

- **Mã:** `F-PT-23`
  - **Tên đại lượng:** Hệ số trung bình $a^2(t)/(a^*)^2$ trong pha tăng tốc
  - **Ký hiệu:** $f_2$
  - **Ô Excel:** `Phu_tai!D29`
  - **Công thức Excel:** `=(2*Phu_tai!$D$24/3+Phu_tai!$D$26)/Phu_tai!$D$27`
  - **Công thức toán:** $f_2 = \dfrac{\frac{2}{3} T_j + T_a}{t_{acc}}$
  - **Giá trị ($x=2$):** `0.7701149425287357` `-`
  - **Phụ thuộc:** `F-PT-18`, `F-PT-20`, `F-PT-21`
  - **Ghi chú nguồn (Excel):** `f₂ = (2T_j/3 + T_a)/t_acc` | `Tích phân a² trên các đoạn tuyến tính`
  - **Loại:** tính toán

- **Mã:** `F-PT-24`
  - **Tên đại lượng:** Góc lệch cáp tựa tĩnh ứng $a^*$
  - **Ký hiệu:** $\theta_0$
  - **Ô Excel:** `Phu_tai!D30`
  - **Công thức Excel:** `=DEGREES(ATAN(Params!$D$26/Params!$D$9))`
  - **Công thức toán:** $\theta_0 = \arctan\!\left(\dfrac{a^*}{g}\right) \cdot \dfrac{180^\circ}{\pi}$
  - **Giá trị ($x=2$):** `0.5840346083667932` `°`
  - **Phụ thuộc:** `F-PA-23`, `F-PA-07`
  - **Ghi chú nguồn (Excel):** `θ_0 = atan(a*/g)` | `[R9-01]`
  - **Loại:** tính toán

### Mục D. Mô-men động và mô-men từng pha

- **Mã:** `F-PT-25`
  - **Tên đại lượng:** Mô-men động đầy tải tại $a^*$
  - **Ký hiệu:** $M_{\text{đg}}$
  - **Ô Excel:** `Phu_tai!D32`
  - **Công thức Excel:** `=Params!$D$28*Params!$D$6*Params!$D$26*Phu_tai!$D$16/Params!$D$18+Catalogue!$H$15*Params!$D$26/Phu_tai!$D$16`
  - **Công thức toán:** $M_{\text{đg}} = \dfrac{\delta \cdot M_\Sigma \cdot a^* \cdot k_{qđ}}{\eta} + \dfrac{J_{BMot} \cdot a^*}{k_{qđ}}$
  - **Giá trị ($x=2$):** `1.7901757051045017` `N·m`
  - **Phụ thuộc:** `F-PA-25`, `F-PA-04`, `F-PA-23`, `F-PT-11`, `F-PA-16`, `F-CA-02` (`Catalogue!H15`)
  - **Ghi chú nguồn (Excel):** `M_đg = δ·M_Σ·a*·k/η + J_B·a*/k` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-26`
  - **Tên đại lượng:** Mô-men động không tải tại $a^*$
  - **Ký hiệu:** $M_{\text{đg},0}$
  - **Ô Excel:** `Phu_tai!D33`
  - **Công thức Excel:** `=Params!$D$28*Params!$D$7*Params!$D$26*Phu_tai!$D$16/Params!$D$18+Catalogue!$H$15*Params!$D$26/Phu_tai!$D$16`
  - **Công thức toán:** $M_{\text{đg},0} = \dfrac{\delta \cdot m_0 \cdot a^* \cdot k_{qđ}}{\eta} + \dfrac{J_{BMot} \cdot a^*}{k_{qđ}}$
  - **Giá trị ($x=2$):** `0.5334968072031243` `N·m`
  - **Phụ thuộc:** `F-PA-25`, `F-PA-05`, `F-PA-23`, `F-PT-11`, `F-PA-16`, `F-CA-02` (`Catalogue!H15`)
  - **Ghi chú nguồn (Excel):** `M_đg,0 = δ·m_0·a*·k/η + J_B·a*/k` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-27`
  - **Tên đại lượng:** Mô-men đỉnh khi tăng tốc đầy tải
  - **Ký hiệu:** $M_{\max}$
  - **Ô Excel:** `Phu_tai!D34`
  - **Công thức Excel:** `=Phu_tai!$D$19+Phu_tai!$D$32`
  - **Công thức toán:** $M_{\max} = M_c + M_{\text{đg}}$
  - **Giá trị ($x=2$):** `3.664205253192567` `N·m`
  - **Phụ thuộc:** `F-PT-14`, `F-PT-25`
  - **Ghi chú nguồn (Excel):** `M_max = M_c + M_đg` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-28`
  - **Tên đại lượng:** Mô-men nhỏ nhất khi giảm tốc đầy tải
  - **Ký hiệu:** $M_h$
  - **Ô Excel:** `Phu_tai!D35`
  - **Công thức Excel:** `=Phu_tai!$D$19-Phu_tai!$D$32`
  - **Công thức toán:** $M_h = M_c - M_{\text{đg}}$
  - **Giá trị ($x=2$):** `0.08385384298356335` `N·m`
  - **Phụ thuộc:** `F-PT-14`, `F-PT-25`
  - **Ghi chú nguồn (Excel):** `M_h = M_c − M_đg (> 0: lực cản đủ hãm, không có năng lượng tái sinh)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-29`
  - **Tên đại lượng:** Mô-men đỉnh khi tăng tốc không tải
  - **Ký hiệu:** $M_{\max,0}$
  - **Ô Excel:** `Phu_tai!D36`
  - **Công thức Excel:** `=Phu_tai!$D$20+Phu_tai!$D$33`
  - **Công thức toán:** $M_{\max,0} = M_{c,0} + M_{\text{đg},0}$
  - **Giá trị ($x=2$):** `0.7995237481069482` `N·m`
  - **Phụ thuộc:** `F-PT-15`, `F-PT-26`
  - **Ghi chú nguồn (Excel):** `M_max,0 = M_c,0 + M_đg,0` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-30`
  - **Tên đại lượng:** Mô-men nhỏ nhất khi giảm tốc không tải
  - **Ký hiệu:** $M_{h,0}$
  - **Ô Excel:** `Phu_tai!D37`
  - **Công thức Excel:** `=Phu_tai!$D$20-Phu_tai!$D$33`
  - **Công thức toán:** $M_{h,0} = M_{c,0} - M_{\text{đg},0}$
  - **Giá trị ($x=2$):** `-0.2674698662993005` `N·m`
  - **Phụ thuộc:** `F-PT-15`, `F-PT-26`
  - **Ghi chú nguồn (Excel):** `M_h,0 = M_c,0 − M_đg,0 (< 0: hãm tái sinh nhỏ do quán tính rotor)` | `Bài 4 [R5]`
  - **Loại:** tính toán

### Mục E. Chu trình S3-40%, mô-men và công suất đẳng trị

- **Mã:** `F-PT-31`
  - **Tên đại lượng:** Tổng thời gian đóng điện trong chu kỳ
  - **Ký hiệu:** $\Sigma t_{lv}$
  - **Ô Excel:** `Phu_tai!D39`
  - **Công thức Excel:** `=Params!$D$19*Params!$D$20`
  - **Công thức toán:** $\Sigma t_{lv} = CD \cdot T_{ck}$
  - **Giá trị ($x=2$):** `240` `s`
  - **Phụ thuộc:** `F-PA-17`, `F-PA-18`
  - **Ghi chú nguồn (Excel):** `Σt_lv = CD·T_ck` | `IEC 60034-1 [R4] tr.23`
  - **Loại:** tính toán

- **Mã:** `F-PT-32`
  - **Tên đại lượng:** Tổng thời gian nghỉ trong chu kỳ
  - **Ký hiệu:** $\Sigma t_0$
  - **Ô Excel:** `Phu_tai!D40`
  - **Công thức Excel:** `=Params!$D$20-Phu_tai!$D$39`
  - **Công thức toán:** $\Sigma t_0 = T_{ck} - \Sigma t_{lv}$
  - **Giá trị ($x=2$):** `360` `s`
  - **Phụ thuộc:** `F-PA-18`, `F-PT-31`
  - **Ghi chú nguồn (Excel):** `Σt_0 = T_ck − Σt_lv`
  - **Loại:** tính toán

- **Mã:** `F-PT-33`
  - **Tên đại lượng:** Thời gian một hành trình
  - **Ký hiệu:** $t_{ht}$
  - **Ô Excel:** `Phu_tai!D41`
  - **Công thức Excel:** `=Phu_tai!$D$39/Params!$D$30`
  - **Công thức toán:** $t_{ht} = \dfrac{\Sigma t_{lv}}{n_{ht}}$
  - **Giá trị ($x=2$):** `120` `s`
  - **Phụ thuộc:** `F-PT-31`, `F-PA-27`
  - **Ghi chú nguồn (Excel):** `t_ht = Σt_lv/n_ht` | `Giả định chu trình (SSoT Phần 1b)`
  - **Loại:** tính toán

- **Mã:** `F-PT-34`
  - **Tên đại lượng:** Thời gian chạy đều mỗi hành trình
  - **Ký hiệu:** $t_{\text{đều}}$
  - **Ô Excel:** `Phu_tai!D42`
  - **Công thức Excel:** `=Phu_tai!$D$41-2*Phu_tai!$D$27`
  - **Công thức toán:** $t_{\text{đều}} = t_{ht} - 2 t_{acc}$
  - **Giá trị ($x=2$):** `117.1` `s`
  - **Phụ thuộc:** `F-PT-33`, `F-PT-21`
  - **Ghi chú nguồn (Excel):** `t_đều = t_ht − 2·t_acc`
  - **Loại:** tính toán

- **Mã:** `F-PT-35`
  - **Tên đại lượng:** Chiều dài hành trình suy ra
  - **Ký hiệu:** $L_{ht}$
  - **Ô Excel:** `Phu_tai!D43`
  - **Công thức Excel:** `=Params!$D$12*(Phu_tai!$D$42+Phu_tai!$D$27)`
  - **Công thức toán:** $L_{ht} = v_{\max} \cdot (t_{\text{đều}} + t_{acc})$
  - **Giá trị ($x=2$):** `14.225999999999999` `m`
  - **Phụ thuộc:** `F-PA-10`, `F-PT-34`, `F-PT-21`
  - **Ghi chú nguồn (Excel):** `L_ht = v_max·(t_đều + t_acc)`
  - **Loại:** tính toán

- **Mã:** `F-PT-36`
  - **Tên đại lượng:** Tích phân $\Sigma M^2 t$ hành trình đầy tải
  - **Ký hiệu:** $\Sigma M^2 t$
  - **Ô Excel:** `Phu_tai!D44`
  - **Công thức Excel:** `=Phu_tai!$D$19^2*Phu_tai!$D$41+2*Phu_tai!$D$27*Phu_tai!$D$32^2*Phu_tai!$D$29`
  - **Công thức toán:** $\Sigma M^2 t = M_c^2 \cdot t_{ht} + 2\, t_{acc} \cdot M_{\text{đg}}^2 \cdot f_2$
  - **Giá trị ($x=2$):** `428.59563787601917` `N²m²s`
  - **Phụ thuộc:** `F-PT-14`, `F-PT-33`, `F-PT-21`, `F-PT-25`, `F-PT-23`
  - **Ghi chú nguồn (Excel):** `ΣM²t = M_c²·t_ht + 2·t_acc·M_đg²·f₂ (số hạng chéo của pha tăng và giảm tốc triệt tiêu)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-37`
  - **Tên đại lượng:** Tích phân $\Sigma M^2 t$ hành trình không tải
  - **Ký hiệu:** $\Sigma M^2 t_{,0}$
  - **Ô Excel:** `Phu_tai!D45`
  - **Công thức Excel:** `=Phu_tai!$D$20^2*Phu_tai!$D$41+2*Phu_tai!$D$27*Phu_tai!$D$33^2*Phu_tai!$D$29`
  - **Công thức toán:** $\Sigma M^2 t_{,0} = M_{c,0}^2 \cdot t_{ht} + 2\, t_{acc} \cdot M_{\text{đg},0}^2 \cdot f_2$
  - **Giá trị ($x=2$):** `9.128088744425163` `N²m²s`
  - **Phụ thuộc:** `F-PT-15`, `F-PT-33`, `F-PT-21`, `F-PT-26`, `F-PT-23`
  - **Ghi chú nguồn (Excel):** `ΣM²t,0 = M_c,0²·t_ht + 2·t_acc·M_đg,0²·f₂` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-38`
  - **Tên đại lượng:** Mô-men đẳng trị nhiệt
  - **Ký hiệu:** $M_{\text{đt}}$
  - **Ô Excel:** `Phu_tai!D46`
  - **Công thức Excel:** `=SQRT((Phu_tai!$D$44+Phu_tai!$D$45)/Phu_tai!$D$39)`
  - **Công thức toán:** $M_{\text{đt}} = \sqrt{\dfrac{\Sigma M^2 t + \Sigma M^2 t_{,0}}{\Sigma t_{lv}}}$
  - **Giá trị ($x=2$):** `1.3504994857157546` `N·m`
  - **Phụ thuộc:** `F-PT-36`, `F-PT-37`, `F-PT-31`
  - **Ghi chú nguồn (Excel):** `M_đt = √[(ΣM²t + ΣM²t,0)/Σt_lv]` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-PT-39`
  - **Tên đại lượng:** Công suất đẳng trị
  - **Ký hiệu:** $P_{\text{đt}}$
  - **Ô Excel:** `Phu_tai!D47`
  - **Công thức Excel:** `=Phu_tai!$D$46*Phu_tai!$D$17`
  - **Công thức toán:** $P_{\text{đt}} = M_{\text{đt}} \cdot \omega_m$
  - **Giá trị ($x=2$):** `201.3951265066419` `W`
  - **Phụ thuộc:** `F-PT-38`, `F-PT-12`
  - **Ghi chú nguồn (Excel):** `P_đt = M_đt·ω_m (ω_m: tốc độ ĐC khi xe chạy v_max)` | `Bài 4 [R5]`
  - **Loại:** tính toán

### Mục F. Yêu cầu chọn động cơ (3 giá trị đầu ra xanh lá)

- **Mã:** `F-PT-40`
  - **Tên đại lượng:** Công suất định mức yêu cầu
  - **Ký hiệu:** $P_{N,yc}$
  - **Ô Excel:** `Phu_tai!D49` *(ô nền xanh lá)*
  - **Công thức Excel:** `=Params!$D$32*Phu_tai!$D$47/1000`
  - **Công thức toán:** $P_{N,yc} = \dfrac{k_{dt,\min} \cdot P_{\text{đt}}}{1000}$
  - **Giá trị ($x=2$):** `0.24167415180797028` `kW`
  - **Phụ thuộc:** `F-PA-29`, `F-PT-39`
  - **Ghi chú nguồn (Excel):** `P_N ≥ k_dt,min·P_đt (SRS-PERM-04)` | `SRS-PERM-04`
  - **Loại:** tính toán

- **Mã:** `F-PT-41`
  - **Tên đại lượng:** Mô-men định mức yêu cầu
  - **Ký hiệu:** $M_{N,yc}$
  - **Ô Excel:** `Phu_tai!D50` *(ô nền xanh lá)*
  - **Công thức Excel:** `=Phu_tai!$D$19`
  - **Công thức toán:** $M_{N,yc} = M_c$
  - **Giá trị ($x=2$):** `1.874029548088065` `N·m`
  - **Phụ thuộc:** `F-PT-14`
  - **Ghi chú nguồn (Excel):** `M_N ≥ M_c: chạy đều t_đều ≈ 117 s không quá tải`
  - **Loại:** tính toán

- **Mã:** `F-PT-42`
  - **Tên đại lượng:** Mô-men tới hạn yêu cầu ở lưới −10%
  - **Ký hiệu:** $M_{K,yc}$
  - **Ô Excel:** `Phu_tai!D51` *(ô nền xanh lá)*
  - **Công thức Excel:** `=Params!$D$33*Phu_tai!$D$34`
  - **Công thức toán:** $M_{K,yc} = k_{\lambda,\min} \cdot M_{\max}$
  - **Giá trị ($x=2$):** `4.39704630383108` `N·m`
  - **Phụ thuộc:** `F-PA-30`, `F-PT-27`
  - **Ghi chú nguồn (Excel):** `λ_K·(U_min/U_N)²·M_N ≥ k_λ,min·M_max (Downstream #7)` | `SRS Baseline A §4 #7`
  - **Loại:** tính toán

*(Lưu ý: `Phu_tai!D52` chỉ là tham chiếu `=Params!$D$42` = `155.34` để tiện xem tỷ số truyền `F-PA-39`.)*

### Mục G. Bảng chu trình S3-40% và bảng số liệu đồ thị S-curve (`C64:E71` và `I2:M231`)

- **Mã:** `F-PT-43`
  - **Tên đại lượng:** Bảng tóm tắt chu trình S3-40% (7 bước, 600 s) & tham số vẽ đồ thị
  - **Ký hiệu:** $T_{ck} = \sum_{j=1}^7 t_j$; góc phần tư $Q_j$
  - **Ô Excel:** `Phu_tai!D60:D61` (hằng số nền vàng), `Phu_tai!C64:E70`, `Phu_tai!D71`
  - **Công thức Excel:**
    - Đầu vào đồ thị: `D60` ($\Delta t = 0.02\text{ s}$), `D61` ($T_{\text{hiển thị}} = 1\text{ s}$)
    - Cột `C` (Góc phần tư): `C64="I"`, `C65="I"`, `C66=IF(Phu_tai!$D$35<0,"II","I")`, `C67="III"`, `C68="III"`, `C69=IF(Phu_tai!$D$37<0,"IV","III")`, `C70="—"`
    - Cột `D` (Thời gian): `D64=D27`, `D65=D42`, `D66=D27`, `D67=D27`, `D68=D42`, `D69=D27`, `D70=D40`, `D71=SUM(D64:D70)`
    - Cột `E` (Mô-men tiêu biểu): `E64=D34`, `E65=D19`, `E66=D35`, `E67=D36`, `E68=D20`, `E69=D37`, `E70=0`
  - **Công thức toán:**
    $$T_{ck} = \sum_{j=1}^{7} t_j = 2(2t_{acc} + t_{\text{đều}}) + \Sigma t_0$$
    Logic góc phần tư: nếu $M_h < 0$ (hoặc $M_{h,0} < 0$) thì chuyển từ góc phần tư kéo (`I`/`III`) sang hãm tái sinh (`II`/`IV`).
  - **Giá trị ($x=2$):** `D71 = 600` `s`; các pha: Tiến đầy (`1.45 s / 3.664 N·m`, `117.1 s / 1.874 N·m`, `1.45 s / +0.084 N·m` → `I`), Lùi không tải (`1.45 s / 0.800 N·m`, `117.1 s / 0.266 N·m`, `1.45 s / -0.267 N·m` → `IV`), Nghỉ (`360 s / 0 N·m`).
  - **Phụ thuộc:** `F-PT-21`, `F-PT-34`, `F-PT-32`, `F-PT-14`, `F-PT-15`, `F-PT-27..F-PT-30`
  - **Ghi chú nguồn (Excel):** `Chu trình S3-40% dùng tính M_đt (một chu kỳ 600 s)`
  - **Loại:** tính toán (và 2 đầu vào đồ thị `D60, D61` là giả định nhóm)

- **Mã:** `F-PT-44`
  - **Tên đại lượng:** Trục thời gian rời rạc cho đồ thị phụ tải (230 điểm)
  - **Ký hiệu:** $t_k$
  - **Ô Excel:** `Phu_tai!I2` (giá trị `0`) và `Phu_tai!I3:I231` (229 ô công thức lặp)
  - **Công thức Excel:** `=(r-2)*Phu_tai!$D$60` *(ví dụ `I3`: `=1*Phu_tai!$D$60`, ..., `I231`: `=229*Phu_tai!$D$60`)*
  - **Công thức toán:** $t_k = k \cdot \Delta t, \quad k = 0, 1, \dots, 229$
  - **Giá trị ($x=2$):** `0` đến `4.58` `s` (bước `0.02 s`)
  - **Phụ thuộc:** `F-PT-43` (`Phu_tai!D60`)
  - **Ghi chú nguồn (Excel):** `t (s)` — Bảng số liệu đồ thị ở cột `I..M`
  - **Loại:** tính toán

- **Mã:** `F-PT-45`
  - **Tên đại lượng:** Gia tốc tức thời theo quỹ đạo S-curve 7 đoạn đối xứng (230 điểm)
  - **Ký hiệu:** $a(t_k)$
  - **Ô Excel:** `Phu_tai!J2:J231` (230 ô công thức lặp theo chỉ số dòng $r$)
  - **Công thức Excel:** `=IF(I{r}<Phu_tai!$D$24,Params!$D$27*I{r},IF(I{r}<Phu_tai!$D$24+Phu_tai!$D$26,Params!$D$26,IF(I{r}<Phu_tai!$D$27,Params!$D$26-Params!$D$27*(I{r}-Phu_tai!$D$24-Phu_tai!$D$26),0)))+IF(AND((I{r}-Phu_tai!$D$27-Phu_tai!$D$61)>=0,(I{r}-Phu_tai!$D$27-Phu_tai!$D$61)<Phu_tai!$D$27),-(IF((I{r}-Phu_tai!$D$27-Phu_tai!$D$61)<Phu_tai!$D$24,Params!$D$27*(I{r}-Phu_tai!$D$27-Phu_tai!$D$61),IF((I{r}-Phu_tai!$D$27-Phu_tai!$D$61)<Phu_tai!$D$24+Phu_tai!$D$26,Params!$D$26,Params!$D$26-Params!$D$27*((I{r}-Phu_tai!$D$27-Phu_tai!$D$61)-Phu_tai!$D$24-Phu_tai!$D$26)))),0)`
  - **Công thức toán:** Gọi $\tau = t - (t_{acc} + T_{\text{hiển thị}})$, ta có:
    $$a(t) = a_{\text{ramp}}(t) - a_{\text{ramp}}(\tau)$$
    với hàm tăng tốc đơn $a_{\text{ramp}}(u)$:
    $$a_{\text{ramp}}(u) = \begin{cases}
    \rho^* u, & 0 \le u < T_j \\
    a^*, & T_j \le u < T_j + T_a \\
    a^* - \rho^*(u - T_j - T_a), & T_j + T_a \le u < t_{acc} \\
    0, & \text{ngược lại}
    \end{cases}$$
    *(Logic `IF/AND`: phần 1 tạo pha tăng tốc $[0, t_{acc}]$; phần 2 kích hoạt khi $0 \le \tau < t_{acc}$ tạo pha giảm tốc âm đối xứng $[t_{acc}+T_{\text{hiển thị}},\, 2t_{acc}+T_{\text{hiển thị}}]$).*
  - **Giá trị ($x=2$):** Biên độ từ `-0.1` đến `+0.1` `m/s²` (đỉnh $+0.1$ trong $[0.25, 1.20]\text{ s}$, bằng $0$ trong $[1.45, 2.45]\text{ s}$, đỉnh $-0.1$ trong $[2.70, 3.65]\text{ s}$, bằng $0$ từ $3.90\text{ s}$)
  - **Phụ thuộc:** `F-PT-44`, `F-PT-18`, `F-PT-20`, `F-PT-21`, `F-PT-43`, `F-PA-23`, `F-PA-24`
  - **Ghi chú nguồn (Excel):** `a (m/s²)` — kịch bản mục G (`0 → t_acc`, chạy đều `T_hiển thị`, giảm tốc đối xứng)
  - **Loại:** tính toán

- **Mã:** `F-PT-46`
  - **Tên đại lượng:** Vận tốc tức thời theo tích phân hình thang (230 điểm)
  - **Ký hiệu:** $v(t_k)$
  - **Ô Excel:** `Phu_tai!K2` (giá trị `0`) và `Phu_tai!K3:K231` (229 ô công thức lặp)
  - **Công thức Excel:** `=MAX(0,K{r-1}+(J{r}+J{r-1})/2*Phu_tai!$D$60)`
  - **Công thức toán:** $v(t_k) = \max\!\left(0,\; v(t_{k-1}) + \dfrac{a(t_k) + a(t_{k-1})}{2}\,\Delta t\right)$
  - **Giá trị ($x=2$):** Từ `0` tăng lên `0.120000` `m/s` (tại $t \in [1.46, 2.44]\text{ s}$), rồi giảm về `≈ 0` (`1.31e-17` tại $t \ge 3.90\text{ s}$)
  - **Phụ thuộc:** `F-PT-45`, `F-PT-43` (`Phu_tai!D60`)
  - **Ghi chú nguồn (Excel):** `v (m/s)` — chặn dưới `MAX(0, ...)` tránh vận tốc âm do sai số tích phân số
  - **Loại:** tính toán

- **Mã:** `F-PT-47`
  - **Tên đại lượng:** Mô-men trục động cơ tức thời — đầy tải (230 điểm)
  - **Ký hiệu:** $M_{\text{đầy}}(t_k)$
  - **Ô Excel:** `Phu_tai!L2:L231` (230 ô công thức lặp)
  - **Công thức Excel:** `=IF(AND(K{r}<0.0001,J{r}=0,I{r}>0),0,Phu_tai!$D$19+Phu_tai!$D$32*J{r}/Params!$D$26)`
  - **Công thức toán:**
    $$M_{\text{đầy}}(t_k) = \begin{cases}
    0, & \text{khi } v(t_k) < 10^{-4},\; a(t_k) = 0,\; t_k > 0 \text{ (phanh cơ kẹp)} \\
    M_c + M_{\text{đg}} \dfrac{a(t_k)}{a^*}, & \text{ngược lại}
    \end{cases}$$
  - **Giá trị ($x=2$):** Tại $t=0$: `1.8740`; cực đại tăng tốc: `3.6642`; chạy đều: `1.8740`; cực tiểu giảm tốc: `0.0839`; đứng yên $t \ge 3.90\text{ s}$: `0` `N·m`
  - **Phụ thuộc:** `F-PT-44`, `F-PT-45`, `F-PT-46`, `F-PT-14`, `F-PT-25`, `F-PA-23`
  - **Ghi chú nguồn (Excel):** `M đầy tải (N·m)` — bước 1..5 mục G
  - **Loại:** tính toán

- **Mã:** `F-PT-48`
  - **Tên đại lượng:** Mô-men trục động cơ tức thời — không tải (230 điểm)
  - **Ký hiệu:** $M_{0}(t_k)$
  - **Ô Excel:** `Phu_tai!M2:M231` (230 ô công thức lặp)
  - **Công thức Excel:** `=IF(AND(K{r}<0.0001,J{r}=0,I{r}>0),0,Phu_tai!$D$20+Phu_tai!$D$33*J{r}/Params!$D$26)`
  - **Công thức toán:**
    $$M_0(t_k) = \begin{cases}
    0, & \text{khi } v(t_k) < 10^{-4},\; a(t_k) = 0,\; t_k > 0 \text{ (phanh cơ kẹp)} \\
    M_{c,0} + M_{\text{đg},0} \dfrac{a(t_k)}{a^*}, & \text{ngược lại}
    \end{cases}$$
  - **Giá trị ($x=2$):** Tại $t=0$: `0.2660`; cực đại tăng tốc: `0.7995`; chạy đều: `0.2660`; cực tiểu giảm tốc: `-0.2675`; đứng yên $t \ge 3.90\text{ s}$: `0` `N·m`
  - **Phụ thuộc:** `F-PT-44`, `F-PT-45`, `F-PT-46`, `F-PT-15`, `F-PT-26`, `F-PA-23`
  - **Ghi chú nguồn (Excel):** `M không tải (N·m)` — mục G (vẽ cùng chiều tiến để so sánh)
  - **Loại:** tính toán

---

## 3. Sheet `Catalogue` — Dữ liệu thiết bị & cơ chế chọn `INDEX` (`F-CA-01` .. `F-CA-05`)

> **Cơ chế lookup:** Sheet `Catalogue` dùng hai ô chỉ số nền vàng `D3` (`sel_mot = 2`) và `D4` (`sel_inv = 1`) kết hợp hàm `INDEX` tại cột `H` (`H6:H15` và `H17:H26`) để xuất toàn bộ thông số của thiết bị đang chọn sang các sheet `Tham_so_DC`, `Thiet_bi`, `Kiem_tra`.

- **Mã:** `F-CA-01`
  - **Tên đại lượng:** Chỉ số chọn động cơ ứng viên
  - **Ký hiệu:** $\text{sel}_{\text{mot}}$
  - **Ô Excel:** `Catalogue!D3` *(ô nền vàng)*
  - **Công thức Excel:** *(hằng số nhập: `2`)*
  - **Công thức toán:** $\text{sel}_{\text{mot}} \in \{1, 2, 3, 4\}$
  - **Giá trị ($x=2$):** `2` `-` (`2 = DRN71M4`, từ kết quả `Chon_DC`)
  - **Phụ thuộc:** *(quyết định từ `F-CD-06`)*
  - **Ghi chú nguồn (Excel):** `2 = DRN71M4 (kết quả sheet Chon_DC)`
  - **Loại:** giả định nhóm (ô điều khiển chọn cấu hình)

- **Mã:** `F-CA-02`
  - **Tên đại lượng:** Bảng thông số 4 động cơ SEW DRN.. IE3 (400 V, 50 Hz, 4 cực, S1) & hàm `INDEX` xuất động cơ đang chọn
  - **Ký hiệu:** Bộ thông số $(P_N, M_N, n_N, I_N, \cos\varphi_N, \eta_{\text{đc}}, M_A/M_N, \lambda_K, J_{BMot})$
  - **Ô Excel:** Đầu vào `Catalogue!D6:G15` (40 ô nền vàng); công thức `Catalogue!H6:H15` (10 ô công thức lặp)
  - **Công thức Excel:** `=INDEX($D${r}:$G${r},Catalogue!$D$3)` với $r = 6 \dots 15$
  - **Công thức toán:** $X_{\text{chọn}} = X_{[\text{sel}_{\text{mot}}]}$ (truy xuất cột thứ $\text{sel}_{\text{mot}}$ trong 4 ứng viên)
  - **Giá trị ($x=2$, cột `H` = `DRN71M4`) + bảng 4 ứng viên:**

| Dòng | Ký hiệu | `D` (1: DRN71MS4) | `E` (2: DRN71M4 — chọn `H`) | `F` (3: DRN80MK4) | `G` (4: DRN80M4) | Đơn vị |
|---|---|---:|---:|---:|---:|---|
| 6 | Mã ĐC | `DRN71MS4` | **`DRN71M4`** | `DRN80MK4` | `DRN80M4` | — |
| 7 | $P_N$ | `0.25` | **`0.37`** | `0.55` | `0.75` | `kW` |
| 8 | $M_N$ | `1.7` | **`2.5`** | `3.65` | `4.95` | `N·m` |
| 9 | $n_N$ | `1405` | **`1415`** | `1435` | `1440` | `vg/ph` |
| 10 | $I_N$ | `0.72` | **`1.02`** | `1.29` | `1.75` | `A` |
| 11 | $\cos\varphi_N$ | `0.66` | **`0.66`** | `0.75` | `0.74` | `-` |
| 12 | $\eta_{\text{đc}}$ | `0.735` | **`0.773`** | `0.808` | `0.829` | `-` |
| 13 | $M_A/M_N$ | `2.5` | **`2.8`** | `2.7` | `3.1` | `-` |
| 14 | $\lambda_K$ | `2.5` | **`2.8`** | `3.1` | `3.4` | `-` |
| 15 | $J_{BMot}$ | `0.00262` | **`0.00262`** | `0.00262` | `0.00262` | `kg·m²` |

  - **Phụ thuộc:** `F-CA-01`
  - **Ghi chú nguồn (Excel):** `[W-01] tr.866`; riêng dòng 15 (`J_BMot`): `DRN80M4: 26.2×10⁻⁴ [W-02] tr.25. Khung DRN71/80MK chưa có số trong kho → lấy bằng DRN80M4 làm cận trên [C]`
  - **Loại:** tra catalogue (riêng $J_{BMot}$ cho khung DRN71/80MK có giả định cận trên `[C]`)

- **Mã:** `F-CA-03`
  - **Tên đại lượng:** Chỉ số chọn biến tần ứng viên
  - **Ký hiệu:** $\text{sel}_{\text{inv}}$
  - **Ô Excel:** `Catalogue!D4` *(ô nền vàng)*
  - **Công thức Excel:** *(hằng số nhập: `1`)*
  - **Công thức toán:** $\text{sel}_{\text{inv}} \in \{1, 2, 3\}$
  - **Giá trị ($x=2$):** `1` `-` (`1 = ACS380-04xS-01A8-4`)
  - **Phụ thuộc:** *(kết quả chọn ở `Thiet_bi`)*
  - **Ghi chú nguồn (Excel):** `1 = ACS380-04xS-01A8-4 (kết quả sheet Thiet_bi)`
  - **Loại:** giả định nhóm (ô điều khiển chọn cấu hình)

- **Mã:** `F-CA-04`
  - **Tên đại lượng:** Bảng thông số 3 biến tần ABB ACS380 (3 pha 400 V) & hàm `INDEX` xuất biến tần đang chọn
  - **Ký hiệu:** $(I_{N,inv}, I_{Hd}, P_{Hd}, I_{\max}, R_{\min}, R_{\max}, P_{BRcont}, P_{BRmax}, \text{fuse})$
  - **Ô Excel:** Đầu vào `Catalogue!D17:F26` (30 ô nền vàng); công thức `Catalogue!H17:H26` (10 ô công thức lặp)
  - **Công thức Excel:** `=INDEX($D${r}:$F${r},Catalogue!$D$4)` với $r = 17 \dots 26$
  - **Công thức toán:** $Y_{\text{chọn}} = Y_{[\text{sel}_{\text{inv}}]}$
  - **Giá trị ($x=2$, cột `H` = `ACS380-04xS-01A8-4`) + bảng 3 ứng viên:**

| Dòng | Ký hiệu | `D` (1: 01A8-4 — chọn `H`) | `E` (2: 02A6-4) | `F` (3: 03A3-4) | Đơn vị | Nguồn |
|---|---|---:|---:|---:|---|---|
| 17 | Mã biến tần | **`ACS380-04xS-01A8-4`** | `ACS380-04xS-02A6-4` | `ACS380-04xS-03A3-4` | — | `[W-05] tr.12` |
| 18 | $I_{N,inv}$ | **`1.8`** | `2.6` | `3.3` | `A` | `[W-05] tr.12` |
| 19 | $I_{Hd}$ | **`1.2`** | `1.8` | `2.6` | `A` | `[W-05] tr.12` |
| 20 | $P_{Hd}$ | **`0.37`** | `0.55` | `0.75` | `kW` | `[W-05] tr.12` |
| 21 | $I_{\max}$ | **`2.2`** | `3.2` | `4.7` | `A` | `[W-05] tr.12` |
| 22 | $R_{\min}$ | **`99`** | `99` | `99` | `Ω` | `[W-05] tr.24` |
| 23 | $R_{\max}$ | **`933`** | `628` | `428` | `Ω` | `[W-05] tr.24` |
| 24 | $P_{BRcont}$ | **`0.37`** | `0.55` | `0.75` | `kW` | `[W-05] tr.24` |
| 25 | $P_{BRmax}$ | **`0.56`** | `0.83` | `1.13` | `kW` | `[W-05] tr.24` |
| 26 | Cầu chì gG | **`OFAF000H4 (4 A)`** | `OFAF000H6 (6 A)` | `OFAF000H6 (6 A)` | — | `[W-08]; cáp 3×1.5+1.5 mm²` |

  - **Phụ thuộc:** `F-CA-03`
  - **Ghi chú nguồn (Excel):** `[W-05] tr.12, tr.24`, `[W-08]`
  - **Loại:** tra catalogue

- **Mã:** `F-CA-05`
  - **Tên đại lượng:** Thông số phanh BE1, hộp số SEW R87 và điện trở hãm Danotherm
  - **Ký hiệu:** $(M_{B,\text{cấp}}, M_B, M_{a,\max}, R_h, P_{Rh})$
  - **Ô Excel:** `Catalogue!D28:F28`, `Catalogue!D29`, `Catalogue!D30`, `Catalogue!D31`, `Catalogue!D32` (7 ô nền vàng)
  - **Công thức Excel:** *(hằng số nhập catalogue)*
  - **Công thức toán:** —
  - **Giá trị ($x=2$):**
    - `D28:F28`: Các cấp mô-men phanh BE1 = `5`, `7`, `10` `N·m` (`[W-07] SEW B-107-04`)
    - `D29`: $M_B = 5\text{ N·m}$ (`BE1, 3 lò xo thường [W-07]`)
    - `D30`: $M_{a,\max} = 1550\text{ N·m}$ (`[W-06]`)
    - `D31`: $R_h = 210\,\Omega$ (`Danotherm CBH 360 C T 406 210R`, `[W-05] tr.24`, `[W-09]`)
    - `D32`: $P_{Rh} = 200\text{ W}$ (`ở 40 °C`, `[W-09]`)
  - **Phụ thuộc:** —
  - **Ghi chú nguồn (Excel):** `[W-05]`, `[W-06]`, `[W-07]`, `[W-09]`
  - **Loại:** tra catalogue

---

## 4. Sheet `Chon_DC` — So sánh 4 ứng viên & phân tích độ nhạy $a^*$ (`F-CD-01` .. `F-CD-14`)

### Mục A. So sánh 4 ứng viên với 3 điều kiện chọn

- **Mã:** `F-CD-01`
  - **Tên đại lượng:** Liên kết 3 giá trị yêu cầu từ `Phu_tai` và tên 4 ứng viên từ `Catalogue`
  - **Ký hiệu:** $(P_{N,yc}, M_{N,yc}, M_{K,yc})$ và tên ứng viên $1\dots 4$
  - **Ô Excel:** `Chon_DC!D4:D6` và `Chon_DC!E3:H3` (7 ô công thức)
  - **Công thức Excel:** `D4=Phu_tai!$D$49`, `D5=Phu_tai!$D$50`, `D6=Phu_tai!$D$51`, `E3:H3=Catalogue!$D$6:$G$6`
  - **Công thức toán:** Liên kết dữ liệu đầu vào cho bảng so sánh.
  - **Giá trị ($x=2$):** `P_N,yc = 0.2417 kW`, `M_N,yc = 1.8740 N·m`, `M_K,yc = 4.3970 N·m`; ứng viên: `DRN71MS4`, `DRN71M4`, `DRN80MK4`, `DRN80M4`
  - **Phụ thuộc:** `F-PT-40`, `F-PT-41`, `F-PT-42`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `Cột D: Yêu cầu (từ Phu_tai)`
  - **Loại:** tính toán (liên kết)

- **Mã:** `F-CD-02`
  - **Tên đại lượng:** Kiểm tra Điều kiện 1 — Phát nhiệt ($P_N \ge P_{N,yc}$)
  - **Ký hiệu:** $c_1$
  - **Ô Excel:** `Chon_DC!E4:H4` (giá trị `P_N`) và `Chon_DC!E7:H7` (kết quả `✓/✗`) (8 ô công thức)
  - **Công thức Excel:** `E4=Catalogue!$D$7` (tới `H4`); `E7=IF(Chon_DC!$E$4>=Chon_DC!$D$4,"✓","✗")` (tới `H7`)
  - **Công thức toán:** $\text{Đạt ĐK1} \iff P_N \ge P_{N,yc} = k_{dt,\min} P_{\text{đt}}$
  - **Giá trị ($x=2$):** `0.25 ✓`, `0.37 ✓`, `0.55 ✓`, `0.75 ✓` (`kW`)
  - **Phụ thuộc:** `F-CA-02`, `F-CD-01`
  - **Ghi chú nguồn (Excel):** `P_N,yc = k_dt,min·P_đt (SRS-PERM-04)`
  - **Loại:** kiểm tra

- **Mã:** `F-CD-03`
  - **Tên đại lượng:** Kiểm tra Điều kiện 2 — Chạy đều không quá tải ($M_N \ge M_{N,yc}$)
  - **Ký hiệu:** $c_2$
  - **Ô Excel:** `Chon_DC!E5:H5` và `Chon_DC!E8:H8` (8 ô công thức)
  - **Công thức Excel:** `E5=Catalogue!$D$8` (tới `H5`); `E8=IF(Chon_DC!$E$5>=Chon_DC!$D$5,"✓","✗")` (tới `H8`)
  - **Công thức toán:** $\text{Đạt ĐK2} \iff M_N \ge M_{N,yc} = M_c$
  - **Giá trị ($x=2$):** `1.7 ✗`, `2.5 ✓`, `3.65 ✓`, `4.95 ✓` (`N·m`)
  - **Phụ thuộc:** `F-CA-02`, `F-CD-01`
  - **Ghi chú nguồn (Excel):** `M_N,yc = M_c (chạy đều ≈ 117 s)`
  - **Loại:** kiểm tra

- **Mã:** `F-CD-04`
  - **Tên đại lượng:** Mô-men tới hạn quy đổi khi điện áp lưới sụt −10%
  - **Ký hiệu:** $M_K(-10\%)$
  - **Ô Excel:** `Chon_DC!E6:H6` (4 ô công thức lặp theo cột `D..G` của `Catalogue`)
  - **Công thức Excel:** `=Catalogue!{col}$14*(Params!$D$21*(1-Params!$D$22)/Params!$D$34)^2*Catalogue!{col}$8` với `{col} = D, E, F, G`
  - **Công thức toán:**
    $$M_K(-10\%) = \lambda_K \cdot \left(\dfrac{U_{\text{lưới}}(1 - \Delta U)}{U_N}\right)^2 \cdot M_N$$
  - **Giá trị ($x=2$):** `3.1069` (`DRN71MS4`), **`5.1172`** (`DRN71M4`), `8.2715` (`DRN80MK4`), `12.3032` (`DRN80M4`) `N·m`
  - **Phụ thuộc:** `F-CA-02`, `F-PA-19`, `F-PA-20`, `F-PA-31`
  - **Ghi chú nguồn (Excel):** `M_K(−10%) = λ_K·(U_min/U_N)²·M_N (M_K ∝ U²)`
  - **Loại:** tính toán

- **Mã:** `F-CD-05`
  - **Tên đại lượng:** Kiểm tra Điều kiện 3 — Quá tải khi tăng tốc ở lưới −10%
  - **Ký hiệu:** $c_3$
  - **Ô Excel:** `Chon_DC!E9:H9` (4 ô công thức)
  - **Công thức Excel:** `=IF(Chon_DC!{col}$6>=Chon_DC!$D$6,"✓","✗")` với `{col} = E..H`
  - **Công thức toán:** $\text{Đạt ĐK3} \iff M_K(-10\%) \ge M_{K,yc} = k_{\lambda,\min} M_{\max}$
  - **Giá trị ($x=2$):** `✗` (`3.107 < 4.397`), **`✓`** (`5.117 ≥ 4.397`), `✓` (`8.272`), `✓` (`12.303`)
  - **Phụ thuộc:** `F-CD-04`, `F-CD-01`
  - **Ghi chú nguồn (Excel):** `M_K,yc = k_λ,min·M_max`
  - **Loại:** kiểm tra

- **Mã:** `F-CD-06`
  - **Tên đại lượng:** Kết luận tổng hợp chọn động cơ
  - **Ký hiệu:** `ok`
  - **Ô Excel:** `Chon_DC!E10:H10` (4 ô công thức)
  - **Công thức Excel:** `=IF(AND(Chon_DC!{col}$7="✓",Chon_DC!{col}$8="✓",Chon_DC!{col}$9="✓"),"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $\text{Đạt} \iff c_1 \land c_2 \land c_3$; chọn ứng viên ĐẠT có $P_N$ nhỏ nhất.
  - **Giá trị ($x=2$):** `KHÔNG ĐẠT` (`DRN71MS4`), **`ĐẠT` (`DRN71M4` — được chọn)**, `ĐẠT` (`DRN80MK4`), `ĐẠT` (`DRN80M4`)
  - **Phụ thuộc:** `F-CD-02`, `F-CD-03`, `F-CD-05`
  - **Ghi chú nguồn (Excel):** `Động cơ chọn = ứng viên ĐẠT có công suất nhỏ nhất`
  - **Loại:** kiểm tra

- **Mã:** `F-CD-07`
  - **Tên đại lượng:** Hệ số dự trữ nhiệt của các ứng viên
  - **Ký hiệu:** $k_{dt}$
  - **Ô Excel:** `Chon_DC!D14` (ngưỡng) và `Chon_DC!E14:H14` (4 ô công thức)
  - **Công thức Excel:** `D14=Params!$D$32`; `{E..H}14=Catalogue!{D..G}$7*1000/Phu_tai!$D$47`
  - **Công thức toán:** $k_{dt} = \dfrac{1000\, P_N}{P_{\text{đt}}}$
  - **Giá trị ($x=2$):** Ngưỡng `1.2`; ứng viên: `1.2413`, **`1.8372`**, `2.7309`, `3.7240` `-`
  - **Phụ thuộc:** `F-PA-29`, `F-CA-02`, `F-PT-39`
  - **Ghi chú nguồn (Excel):** `Yêu cầu ≥ 1.2`
  - **Loại:** tính toán

- **Mã:** `F-CD-08`
  - **Tên đại lượng:** Hệ số dự trữ quá tải của các ứng viên
  - **Ký hiệu:** $k_\lambda$
  - **Ô Excel:** `Chon_DC!D15` (ngưỡng) và `Chon_DC!E15:H15` (4 ô công thức)
  - **Công thức Excel:** `D15=Params!$D$33`; `{E..H}15=Chon_DC!{E..H}$6/Phu_tai!$D$34`
  - **Công thức toán:** $k_\lambda = \dfrac{M_K(-10\%)}{M_{\max}}$
  - **Giá trị ($x=2$):** Ngưỡng `1.2`; ứng viên: `0.8479`, **`1.3965`**, `2.2574`, `3.3577` `-`
  - **Phụ thuộc:** `F-PA-30`, `F-CD-04`, `F-PT-27`
  - **Ghi chú nguồn (Excel):** `Yêu cầu ≥ 1.2`
  - **Loại:** tính toán

- **Mã:** `F-CD-09`
  - **Tên đại lượng:** Tỷ số tải khi chạy đều
  - **Ký hiệu:** $M_c / M_N$
  - **Ô Excel:** `Chon_DC!E16:H16` (4 ô công thức; `D16 = 1` là hằng số ngưỡng)
  - **Công thức Excel:** `=Phu_tai!$D$19/Catalogue!{D..G}$8`
  - **Công thức toán:** $r_c = \dfrac{M_c}{M_N} \le 1$
  - **Giá trị ($x=2$):** Ngưỡng `1`; ứng viên: `1.1024`, **`0.7496`**, `0.5134`, `0.3786` `-`
  - **Phụ thuộc:** `F-PT-14`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `Yêu cầu ≤ 1`
  - **Loại:** tính toán

- **Mã:** `F-CD-10`
  - **Tên đại lượng:** Tỷ số truyền yêu cầu để $v = v_{\max}$ ở tốc độ định mức động cơ
  - **Ký hiệu:** $i_{yc}$
  - **Ô Excel:** `Chon_DC!D17` (tham chiếu $i_{\text{thực}}$) và `Chon_DC!E17:H17` (4 ô công thức)
  - **Công thức Excel:** `D17=Params!$D$42`; `{E..H}17=Catalogue!{D..G}$9*2*PI()/60/Phu_tai!$D$3`
  - **Công thức toán:** $i_{yc} = \dfrac{\omega_N}{\omega_{bx}} = \dfrac{2\pi\, n_N / 60}{\omega_{bx}}$
  - **Giá trị ($x=2$):** `i_thực = 155.34`; ứng viên: `153.2617`, **`154.3526`**, `156.5342`, `157.0796` `-`
  - **Phụ thuộc:** `F-PA-39`, `F-CA-02`, `F-PT-01`
  - **Ghi chú nguồn (Excel):** `So với i_thực = 155.34 (R87)`
  - **Loại:** tính toán

### Mục B. Ảnh hưởng của gia tốc đặt $a^*$ tới cỡ động cơ (`Chon_DC!B21:G25`)

- **Mã:** `F-CD-11`
  - **Tên đại lượng:** Độ giật đặt tỷ lệ theo $a^*$ trong bảng độ nhạy
  - **Ký hiệu:** $\rho^*(a^*)$
  - **Ô Excel:** `Chon_DC!C21:C25` (5 ô công thức lặp; đầu vào `B21:B25` = `0.45, 0.3, 0.2, 0.1, 0.06 m/s²`)
  - **Công thức Excel:** `=4*B{r}` với $r = 21 \dots 25$
  - **Công thức toán:** $\rho^* = 4\, a^*$ (giữ $T_j = a^*/\rho^* = 0.25\text{ s}$)
  - **Giá trị ($x=2$):** `1.8`, `1.2`, `0.8`, `0.4`, `0.24` `m/s³`
  - **Phụ thuộc:** Bảng đầu vào `Chon_DC!B21:B25`
  - **Ghi chú nguồn (Excel):** `CR-19`
  - **Loại:** tính toán

- **Mã:** `F-CD-12`
  - **Tên đại lượng:** Thời gian tăng tốc tổng quát (xử lý cả trường hợp 7 đoạn và tam giác 5 đoạn)
  - **Ký hiệu:** $t_{acc}(a^*, \rho^*)$
  - **Ô Excel:** `Chon_DC!D21:D25` (5 ô công thức lặp)
  - **Công thức Excel:** `=IF(B{r}^2/C{r}<Params!$D$12,Params!$D$12/B{r}+B{r}/C{r},2*SQRT(Params!$D$12/C{r}))`
  - **Công thức toán:**
    $$t_{acc} = \begin{cases}
    \dfrac{v_{\max}}{a^*} + \dfrac{a^*}{\rho^*}, & \text{nếu } \dfrac{(a^*)^2}{\rho^*} < v_{\max} \text{ (đủ 7 đoạn)} \\
    2\sqrt{\dfrac{v_{\max}}{\rho^*}}, & \text{nếu } \dfrac{(a^*)^2}{\rho^*} \ge v_{\max} \text{ (suy biến 5 đoạn, } T_a = 0\text{)}
    \end{cases}$$
  - **Giá trị ($x=2$):** `0.5167` (`a*=0.45`), `0.65`, `0.85`, `1.45`, `2.25` (`a*=0.06`) `s`
  - **Phụ thuộc:** `F-CD-11`, `F-PA-10`
  - **Ghi chú nguồn (Excel):** `CR-19`
  - **Loại:** tính toán

- **Mã:** `F-CD-13`
  - **Tên đại lượng:** Mô-men đỉnh và mô-men tới hạn yêu cầu theo $a^*$
  - **Ký hiệu:** $M_{\max}(a^*)$, $M_{K,yc}(a^*)$
  - **Ô Excel:** `Chon_DC!E21:F25` (10 ô công thức lặp)
  - **Công thức Excel:**
    - `E{r}`: `=Phu_tai!$D$19+(Params!$D$28*Params!$D$6*Phu_tai!$D$16/Params!$D$18+0.00262/Phu_tai!$D$16)*MIN(B{r},SQRT(Params!$D$12*C{r}))`
    - `F{r}`: `=Params!$D$33*E{r}`
  - **Công thức toán:**
    $$M_{\max}(a^*) = M_c + \left(\dfrac{\delta M_\Sigma k_{qđ}}{\eta} + \dfrac{0.00262}{k_{qđ}}\right) \min\!\left(a^*,\, \sqrt{v_{\max} \rho^*}\right), \qquad M_{K,yc}(a^*) = k_{\lambda,\min} M_{\max}(a^*)$$
    *(Hàm `MIN` xử lý trường hợp gia tốc thực tế bị giới hạn thành $\sqrt{v_{\max}\rho^*}$ khi không kịp đạt $a^*$. Chú ý: `0.00262` bị viết cứng thay vì tham chiếu `Catalogue!$H$15`, xem Nghi vấn #4).*
  - **Giá trị ($x=2$):**
    - $a^*=0.45$: $M_{\max}=9.9298$, $M_{K,yc}=11.9158\text{ N·m}$
    - $a^*=0.30$: $7.2446$, $8.6935\text{ N·m}$
    - $a^*=0.20$: $5.4544$, $6.5453\text{ N·m}$
    - $a^*=0.10$: $3.6642$, $4.3970\text{ N·m}$
    - $a^*=0.06$: $2.9481$, $3.5378\text{ N·m}$
  - **Phụ thuộc:** `F-PT-14`, `F-PA-25`, `F-PA-04`, `F-PT-11`, `F-PA-16`, `F-PA-10`, `F-PA-30`, `F-CD-11`
  - **Ghi chú nguồn (Excel):** `CR-19`
  - **Loại:** tính toán

- **Mã:** `F-CD-14`
  - **Tên đại lượng:** Logic chọn động cơ nhỏ nhất đạt cả 3 điều kiện theo $a^*$
  - **Ký hiệu:** —
  - **Ô Excel:** `Chon_DC!G21:G25` (5 ô công thức lặp)
  - **Công thức Excel:** `=IF(AND(Chon_DC!$E$4>=Chon_DC!$D$4,Chon_DC!$E$5>=Chon_DC!$D$5,Chon_DC!$E$6>=F{r}),Catalogue!$D$6,IF(AND(Chon_DC!$F$4>=Chon_DC!$D$4,Chon_DC!$F$5>=Chon_DC!$D$5,Chon_DC!$F$6>=F{r}),Catalogue!$E$6,IF(AND(Chon_DC!$G$4>=Chon_DC!$D$4,Chon_DC!$G$5>=Chon_DC!$D$5,Chon_DC!$G$6>=F{r}),Catalogue!$F$6,IF(AND(Chon_DC!$H$4>=Chon_DC!$D$4,Chon_DC!$H$5>=Chon_DC!$D$5,Chon_DC!$H$6>=F{r}),Catalogue!$G$6,"> 0.75 kW"))))`
  - **Công thức toán:** Duyệt tuần tự $i = 1, 2, 3, 4$ theo thứ tự $P_N$ tăng dần; trả về động cơ đầu tiên thỏa $P_{N,i} \ge P_{N,yc} \land M_{N,i} \ge M_{N,yc} \land M_{K,i}(-10\%) \ge M_{K,yc}(a^*)$, nếu không trả về `"> 0.75 kW"`.
  - **Giá trị ($x=2$):** `a*=0.45 → DRN80M4`, `0.3 → DRN80M4`, `0.2 → DRN80MK4`, **`0.1 → DRN71M4`**, `0.06 → DRN71M4`
  - **Phụ thuộc:** `F-CD-02`, `F-CD-03`, `F-CD-04`, `F-CD-13`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `Ghi chú B26: điều kiện 1 và 2 dùng P_N,yc, M_N,yc của a* đang chọn`
  - **Loại:** kiểm tra (logic chọn)

---

## 5. Sheet `Tham_so_DC` — 14 công thức ước lượng, hiệu chỉnh Solver & kiểm chứng mạch T (`F-TS-01` .. `F-TS-40`)

### Mục A. Thông số nhãn máy động cơ đang chọn (`D3:D11`)

- **Mã:** `F-TS-01`
  - **Tên đại lượng:** Thông số nhãn máy liên kết từ `Catalogue` và điện áp pha đấu $Y$
  - **Ký hiệu:** `name`, $U_{ph}$, $I_{ph}$, $N_n$, $\cos\varphi$, $M_N$, $\lambda_K$
  - **Ô Excel:** `Tham_so_DC!D3:D9` (7 ô công thức)
  - **Công thức Excel:** `D3=Catalogue!$H$6`, `D4=Params!$D$34/SQRT(3)`, `D5=Catalogue!$H$10`, `D6=Catalogue!$H$9`, `D7=Catalogue!$H$11`, `D8=Catalogue!$H$8`, `D9=Catalogue!$H$14`
  - **Công thức toán:** $U_{ph} = \dfrac{U_N}{\sqrt{3}}$ (đấu sao $Y$); các đại lượng còn lại lấy từ `Catalogue!H`.
  - **Giá trị ($x=2$):** `DRN71M4`, $U_{ph} = 230.9401\text{ V}$, $I_{ph} = 1.02\text{ A}$, $N_n = 1415\text{ vg/ph}$, $\cos\varphi = 0.66$, $M_N = 2.5\text{ N·m}$, $\lambda_K = 2.8$
  - **Phụ thuộc:** `F-CA-02`, `F-PA-31`
  - **Ghi chú nguồn (Excel):** `[W-01]`, `U_N/√3`
  - **Loại:** tính toán / tra catalogue

- **Mã:** `F-TS-02`
  - **Tên đại lượng:** Tần số góc nguồn
  - **Ký hiệu:** $\omega_s$
  - **Ô Excel:** `Tham_so_DC!D10`
  - **Công thức Excel:** `=2*PI()*Params!$D$23`
  - **Công thức toán:** $\omega_s = 2\pi f$
  - **Giá trị ($x=2$):** `314.1592653589793` `rad/s`
  - **Phụ thuộc:** `F-PA-21`
  - **Ghi chú nguồn (Excel):** `2πf`
  - **Loại:** tính toán

- **Mã:** `F-TS-03`
  - **Tên đại lượng:** Tốc độ đồng bộ
  - **Ký hiệu:** $N_s$
  - **Ô Excel:** `Tham_so_DC!D11`
  - **Công thức Excel:** `=60*Params!$D$23/Params!$D$35`
  - **Công thức toán:** $N_s = \dfrac{60 f}{p}$
  - **Giá trị ($x=2$):** `1500` `vg/ph`
  - **Phụ thuộc:** `F-PA-21`, `F-PA-32`
  - **Ghi chú nguồn (Excel):** `60f/p`
  - **Loại:** tính toán

### Mục B. 14 công thức ước lượng tham số động cơ (`Class_3 slide 9–11`)

- **Mã:** `F-TS-04` (`CT1`)
  - **Tên đại lượng:** Công suất điện đầu vào
  - **Ký hiệu:** $P_{e,n}$
  - **Ô Excel:** `Tham_so_DC!D13`
  - **Công thức Excel:** `=3*Tham_so_DC!$D$4*Tham_so_DC!$D$5*Tham_so_DC!$D$7`
  - **Công thức toán:** $P_{e,n} = 3\, U_{ph}\, I_{ph}\, \cos\varphi$
  - **Giá trị ($x=2$):** `466.4066414621474` `W`
  - **Phụ thuộc:** `F-TS-01`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`; `Công suất điện, không phải P_N cơ`
  - **Loại:** tính toán

- **Mã:** `F-TS-05` (`CT2`)
  - **Tên đại lượng:** Tổng trở pha
  - **Ký hiệu:** $Z_{ph}$
  - **Ô Excel:** `Tham_so_DC!D14`
  - **Công thức Excel:** `=Tham_so_DC!$D$4/Tham_so_DC!$D$5`
  - **Công thức toán:** $Z_{ph} = \dfrac{U_{ph}}{I_{ph}}$
  - **Giá trị ($x=2$):** `226.41187027044148` `Ω`
  - **Phụ thuộc:** `F-TS-01`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-06` (`CT3`)
  - **Tên đại lượng:** Hệ số trượt định mức
  - **Ký hiệu:** $s_n$
  - **Ô Excel:** `Tham_so_DC!D15`
  - **Công thức Excel:** `=(Tham_so_DC!$D$11-Tham_so_DC!$D$6)/Tham_so_DC!$D$11`
  - **Công thức toán:** $s_n = \dfrac{N_s - N_n}{N_s}$
  - **Giá trị ($x=2$):** `0.056666666666666664` `-`
  - **Phụ thuộc:** `F-TS-03`, `F-TS-01`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-07` (`CT4`)
  - **Tên đại lượng:** Điện trở rotor
  - **Ký hiệu:** $R_r$
  - **Ô Excel:** `Tham_so_DC!D16`
  - **Công thức Excel:** `=Tham_so_DC!$D$15*Tham_so_DC!$D$14`
  - **Công thức toán:** $R_r = s_n \cdot Z_{ph}$
  - **Giá trị ($x=2$):** `12.830005981991683` `Ω`
  - **Phụ thuộc:** `F-TS-06`, `F-TS-05`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-08` (`CT5a`)
  - **Tên đại lượng:** Dòng trục $d$ định mức (biên độ)
  - **Ký hiệu:** $I_{sd,n}$
  - **Ô Excel:** `Tham_so_DC!D17`
  - **Công thức Excel:** `=SQRT(2)*Tham_so_DC!$D$5*SQRT(1-Tham_so_DC!$D$7)`
  - **Công thức toán:** $I_{sd,n} = \sqrt{2}\, I_{ph} \sqrt{1 - \cos\varphi}$
  - **Giá trị ($x=2$):** `0.8411135476260028` `A`
  - **Phụ thuộc:** `F-TS-01`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-09` (`CT5b`)
  - **Tên đại lượng:** Dòng trục $q$ định mức (biên độ)
  - **Ký hiệu:** $I_{sq,n}$
  - **Ô Excel:** `Tham_so_DC!D18`
  - **Công thức Excel:** `=SQRT(2*Tham_so_DC!$D$5^2-Tham_so_DC!$D$17^2)`
  - **Công thức toán:** $I_{sq,n} = \sqrt{2\, I_{ph}^2 - I_{sd,n}^2}$
  - **Giá trị ($x=2$):** `1.171890779893758` `A`
  - **Phụ thuộc:** `F-TS-01`, `F-TS-08`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-10` (`CT6`)
  - **Tên đại lượng:** Tốc độ trượt định mức (rad điện/s)
  - **Ký hiệu:** $\omega_{sl,n}$
  - **Ô Excel:** `Tham_so_DC!D19`
  - **Công thức Excel:** `=Tham_so_DC!$D$10-Params!$D$35*2*PI()*Tham_so_DC!$D$6/60`
  - **Công thức toán:** $\omega_{sl,n} = \omega_s - p \cdot \dfrac{2\pi N_n}{60}$
  - **Giá trị ($x=2$):** `17.802358370342176` `rad/s`
  - **Phụ thuộc:** `F-TS-02`, `F-PA-32`, `F-TS-01`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-11` (`CT7`)
  - **Tên đại lượng:** Hằng số thời gian rotor
  - **Ký hiệu:** $T_r$
  - **Ô Excel:** `Tham_so_DC!D20`
  - **Công thức Excel:** `=Tham_so_DC!$D$18/(Tham_so_DC!$D$19*Tham_so_DC!$D$17)`
  - **Công thức toán:** $T_r = \dfrac{I_{sq,n}}{\omega_{sl,n} \cdot I_{sd,n}}$
  - **Giá trị ($x=2$):** `0.07826272581724757` `s`
  - **Phụ thuộc:** `F-TS-09`, `F-TS-10`, `F-TS-08`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-12` (`CT8`)
  - **Tên đại lượng:** Điện kháng tản tổng
  - **Ký hiệu:** $X_\sigma$
  - **Ô Excel:** `Tham_so_DC!D21`
  - **Công thức Excel:** `=(SQRT(1-Tham_so_DC!$D$7^2)-Tham_so_DC!$D$7*Tham_so_DC!$D$17/Tham_so_DC!$D$18)*Tham_so_DC!$D$14`
  - **Công thức toán:** $X_\sigma = \left(\sqrt{1 - \cos^2\varphi} - \cos\varphi \cdot \dfrac{I_{sd,n}}{I_{sq,n}}\right) Z_{ph}$
  - **Giá trị ($x=2$):** `62.842160431164594` `Ω`
  - **Phụ thuộc:** `F-TS-01`, `F-TS-08`, `F-TS-09`, `F-TS-05`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11` (`(sinφ − cosφ·I_sd/I_sq)·U_ph/I_ph`)
  - **Loại:** tính toán

- **Mã:** `F-TS-13` (`CT9`)
  - **Tên đại lượng:** Điện kháng chính stator
  - **Ký hiệu:** $X_s$
  - **Ô Excel:** `Tham_so_DC!D22`
  - **Công thức Excel:** `=SQRT(2)*Tham_so_DC!$D$4/Tham_so_DC!$D$17-Tham_so_DC!$D$21`
  - **Công thức toán:** $X_s = \dfrac{\sqrt{2}\, U_{ph}}{I_{sd,n}} - X_\sigma$
  - **Giá trị ($x=2$):** `325.4509936773352` `Ω`
  - **Phụ thuộc:** `F-TS-01`, `F-TS-08`, `F-TS-12`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-14` (`CT10`)
  - **Tên đại lượng:** Điện trở stator
  - **Ký hiệu:** $R_s$
  - **Ô Excel:** `Tham_so_DC!D23`
  - **Công thức Excel:** `=Tham_so_DC!$D$19/Tham_so_DC!$D$10*Tham_so_DC!$D$17/Tham_so_DC!$D$18*Tham_so_DC!$D$22`
  - **Công thức toán:** $R_s = \dfrac{\omega_{sl,n}}{\omega_s} \cdot \dfrac{I_{sd,n}}{I_{sq,n}} \cdot X_s$
  - **Giá trị ($x=2$):** `13.236731493065884` `Ω`
  - **Phụ thuộc:** `F-TS-10`, `F-TS-02`, `F-TS-08`, `F-TS-09`, `F-TS-13`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`; `Giả thiết R_s ≈ R_r`
  - **Loại:** tính toán

- **Mã:** `F-TS-15` (`CT11`)
  - **Tên đại lượng:** Hệ số tản
  - **Ký hiệu:** $\sigma$
  - **Ô Excel:** `Tham_so_DC!D24`
  - **Công thức Excel:** `=Tham_so_DC!$D$21/Tham_so_DC!$D$22`
  - **Công thức toán:** $\sigma = \dfrac{X_\sigma}{X_s}$
  - **Giá trị ($x=2$):** `0.19309254435237264` `-`
  - **Phụ thuộc:** `F-TS-12`, `F-TS-13`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-16` (`CT12`)
  - **Tên đại lượng:** Hằng số thời gian stator
  - **Ký hiệu:** $T_s$
  - **Ô Excel:** `Tham_so_DC!D25`
  - **Công thức Excel:** `=Tham_so_DC!$D$22/(Tham_so_DC!$D$10*Tham_so_DC!$D$23)`
  - **Công thức toán:** $T_s = \dfrac{X_s}{\omega_s R_s}$
  - **Giá trị ($x=2$):** `0.07826272581724757` `s`
  - **Phụ thuộc:** `F-TS-13`, `F-TS-02`, `F-TS-14`
  - **Ghi chú nguồn (Excel):** `Thay CT10 vào ⇒ T_s ≡ T_r (trùng nhau do cách lập công thức, không phải lỗi tính)`
  - **Loại:** tính toán

- **Mã:** `F-TS-17` (`CT13`)
  - **Tên đại lượng:** Điện cảm rotor
  - **Ký hiệu:** $L_r$
  - **Ô Excel:** `Tham_so_DC!D26`
  - **Công thức Excel:** `=Tham_so_DC!$D$20*Tham_so_DC!$D$16`
  - **Công thức toán:** $L_r = T_r \cdot R_r$
  - **Giá trị ($x=2$):** `1.0041112404022612` `H`
  - **Phụ thuộc:** `F-TS-11`, `F-TS-07`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

- **Mã:** `F-TS-18` (`Ls`)
  - **Tên đại lượng:** Điện cảm stator (bước phụ)
  - **Ký hiệu:** $L_s$
  - **Ô Excel:** `Tham_so_DC!D27`
  - **Công thức Excel:** `=Tham_so_DC!$D$22/Tham_so_DC!$D$10`
  - **Công thức toán:** $L_s = \dfrac{X_s}{\omega_s}$
  - **Giá trị ($x=2$):** `1.0359426875583415` `H`
  - **Phụ thuộc:** `F-TS-13`, `F-TS-02`
  - **Ghi chú nguồn (Excel):** `X_s/ω_s`
  - **Loại:** tính toán

- **Mã:** `F-TS-19` (`CT14`)
  - **Tên đại lượng:** Hỗ cảm
  - **Ký hiệu:** $L_m$
  - **Ô Excel:** `Tham_so_DC!D28`
  - **Công thức Excel:** `=SQRT(Tham_so_DC!$D$27*Tham_so_DC!$D$26*(1-Tham_so_DC!$D$24))`
  - **Công thức toán:** $L_m = \sqrt{L_s \cdot L_r \cdot (1 - \sigma)}$
  - **Giá trị ($x=2$):** `0.9161585586995468` `H`
  - **Phụ thuộc:** `F-TS-18`, `F-TS-17`, `F-TS-15`
  - **Ghi chú nguồn (Excel):** `Class_3 slide 9–11`
  - **Loại:** tính toán

### Mục C. Bộ hiệu chỉnh ($R_s$ từ cân bằng công suất; $R_r', L_\sigma, L_m$ bằng Excel Solver)

- **Mã:** `F-TS-20`
  - **Tên đại lượng:** Tổng tổn hao định mức
  - **Ký hiệu:** $\Sigma\Delta P$
  - **Ô Excel:** `Tham_so_DC!D30`
  - **Công thức Excel:** `=Catalogue!$H$7*1000/Catalogue!$H$12-Catalogue!$H$7*1000`
  - **Công thức toán:** $\Sigma\Delta P = \dfrac{1000\, P_N}{\eta_{\text{đc}}} - 1000\, P_N$
  - **Giá trị ($x=2$):** `108.65459249676582` `W`
  - **Phụ thuộc:** `F-CA-02`
  - **Ghi chú nguồn (Excel):** `P_N/η − P_N`
  - **Loại:** tính toán

- **Mã:** `F-TS-21`
  - **Tên đại lượng:** Tổn hao đồng rotor
  - **Ký hiệu:** $\Delta P_{Cu2}$
  - **Ô Excel:** `Tham_so_DC!D31`
  - **Công thức Excel:** `=Tham_so_DC!$D$15/(1-Tham_so_DC!$D$15)*Catalogue!$H$7*1000`
  - **Công thức toán:** $\Delta P_{Cu2} = \dfrac{s_n}{1 - s_n} \cdot 1000\, P_N$
  - **Giá trị ($x=2$):** `22.22614840989399` `W`
  - **Phụ thuộc:** `F-TS-06`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `s/(1 − s)·P_N`
  - **Loại:** tính toán

- **Mã:** `F-TS-22`
  - **Tên đại lượng:** Tổn hao đồng stator
  - **Ký hiệu:** $\Delta P_{Cu1}$
  - **Ô Excel:** `Tham_so_DC!D32`
  - **Công thức Excel:** `=Tham_so_DC!$D$30*(1-Params!$D$40)-Tham_so_DC!$D$31`
  - **Công thức toán:** $\Delta P_{Cu1} = \Sigma\Delta P (1 - k_{Fe}) - \Delta P_{Cu2}$
  - **Giá trị ($x=2$):** `53.832066337842065` `W`
  - **Phụ thuộc:** `F-TS-20`, `F-PA-37`, `F-TS-21`
  - **Ghi chú nguồn (Excel):** `ΣΔP(1 − k_Fe) − ΔP_Cu2`
  - **Loại:** tính toán

- **Mã:** `F-TS-23`
  - **Tên đại lượng:** Điện trở stator hiệu chỉnh
  - **Ký hiệu:** $R_{s,\text{hc}}$
  - **Ô Excel:** `Tham_so_DC!D33`
  - **Công thức Excel:** `=Tham_so_DC!$D$32/(3*Tham_so_DC!$D$5^2)`
  - **Công thức toán:** $R_{s,\text{hc}} = \dfrac{\Delta P_{Cu1}}{3\, I_{ph}^2}$
  - **Giá trị ($x=2$):** `17.247233864488678` `Ω`
  - **Phụ thuộc:** `F-TS-22`, `F-TS-01`
  - **Ghi chú nguồn (Excel):** `ΔP_Cu1/(3I²)` | `[B]`
  - **Loại:** tính toán

- **Mã:** `F-TS-24`
  - **Tên đại lượng:** Bộ 3 tham số hiệu chỉnh bằng Excel Solver ($R_r'$, $L_{\sigma s} = L_{\sigma r}$, $L_m$)
  - **Ký hiệu:** $(R_{r,\text{hc}}', L_{\sigma,\text{hc}}, L_{m,\text{hc}})$
  - **Ô Excel:** `Tham_so_DC!D34:D36` *(3 ô nền vàng — biến quyết định của Solver)*
  - **Công thức Excel:** *(giá trị số do Excel Solver tìm ra)*
  - **Công thức toán:**
    $$\min_{R_r',\, L_\sigma,\, L_m} SS(R_r', L_\sigma, L_m) = \varepsilon_I^2 + \varepsilon_{\cos}^2 + \varepsilon_M^2 + \varepsilon_\lambda^2$$
    *(Ô mục tiêu: `Tham_so_DC!G66`; chia đều điện cảm tản $L_{\sigma s} = L_{\sigma r} = L_\sigma$).*
  - **Giá trị ($x=2$):** `R_r' = 17.312 Ω` (`D34`), `L_σs = L_σr = 0.0731 H` (`D35`), `L_m = 0.9049 H` (`D36`)
  - **Phụ thuộc:** Tối ưu qua các hàm mạch T (`F-TS-25..F-TS-40`)
  - **Ghi chú nguồn (Excel):** `Giải tối thiểu tổng bình phương 4 sai số (Excel Solver); Giá trị cho DRN71M4; đổi động cơ phải giải lại`
  - **Loại:** giả định nhóm / tối ưu hóa (Solver)

### Mục D. Kiểm chứng bằng mạch thay thế hình T tại $U_N, f_N, s_n$ (`D38:D66` và `G38:G66`)

> **Quy ước bảng song song:** Cột `D` kiểm chứng bộ **14 công thức**; cột `G` kiểm chứng bộ **hiệu chỉnh Solver** bằng cùng công thức mạch T.

- **Mã:** `F-TS-25`
  - **Tên đại lượng:** Các tham số $R, L$ đầu vào cho mạch thay thế hình T
  - **Ký hiệu:** $R_s, R_r', L_{\sigma s}, L_{\sigma r}, L_m$
  - **Ô Excel:** `Tham_so_DC!D38:D42` và `Tham_so_DC!G38:G42` (10 ô công thức)
  - **Công thức Excel:**
    - Cột `D` (14 CT): `D38=D23`, `D39=D16`, `D40=D27-D28` ($L_s-L_m$), `D41=D26-D28` ($L_r-L_m$), `D42=D28`
    - Cột `G` (hiệu chỉnh): `G38=D33`, `G39=D34`, `G40=D35`, `G41=D35`, `G42=D36`
  - **Công thức toán:** Với bộ 14 CT: $L_{\sigma s} = L_s - L_m,\; L_{\sigma r} = L_r - L_m$. Với bộ hiệu chỉnh: lấy trực tiếp `D33..D36`.
  - **Giá trị ($x=2$):**
    - Cột `D`: `13.2367 Ω`, `12.8300 Ω`, `0.1198 H`, `0.0880 H`, `0.9162 H`
    - Cột `G`: `17.2472 Ω`, `17.312 Ω`, `0.0731 H`, `0.0731 H`, `0.9049 H`
  - **Phụ thuộc:** `F-TS-07`, `F-TS-14`, `F-TS-17..F-TS-19`, `F-TS-23`, `F-TS-24`
  - **Ghi chú nguồn (Excel):** `Mạch thay thế hình T tại U_N, f_N, s_n`
  - **Loại:** tính toán

- **Mã:** `F-TS-26`
  - **Tên đại lượng:** Điện kháng từ hóa và điện kháng tản stator/rotor
  - **Ký hiệu:** $X_m, X_{\sigma s}, X_{\sigma r}$
  - **Ô Excel:** `Tham_so_DC!D43:D45` và `Tham_so_DC!G43:G45` (6 ô công thức)
  - **Công thức Excel:** `={D|G}43..45`: `=Tham_so_DC!$D$10*Tham_so_DC!{D|G}{42|40|41}`
  - **Công thức toán:** $X_m = \omega_s L_m,\quad X_{\sigma s} = \omega_s L_{\sigma s},\quad X_{\sigma r} = \omega_s L_{\sigma r}$
  - **Giá trị ($x=2$):**
    - Cột `D`: `X_m = 287.8197`, `X_σs = 37.6313`, `X_σr = 27.6311` `Ω`
    - Cột `G`: `X_m = 284.2827`, `X_σs = 22.9650`, `X_σr = 22.9650` `Ω`
  - **Phụ thuộc:** `F-TS-02`, `F-TS-25`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-27`
  - **Tên đại lượng:** Phần thực nhánh rotor quy đổi tại độ trượt $s_n$
  - **Ký hiệu:** $a_1 = R_r'/s_n$
  - **Ô Excel:** `Tham_so_DC!D46` và `Tham_so_DC!G46` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}$39/Tham_so_DC!$D$15`
  - **Công thức toán:** $a_1 = \dfrac{R_r'}{s_n}$
  - **Giá trị ($x=2$):** Cột `D`: `226.4119` `Ω`; Cột `G`: `305.5059` `Ω`
  - **Phụ thuộc:** `F-TS-25`, `F-TS-06`
  - **Ghi chú nguồn (Excel):** `Re nhánh rotor R_r'/s`
  - **Loại:** tính toán

- **Mã:** `F-TS-28`
  - **Tên đại lượng:** Bình phương mô-đun $|Z_r + Z_m|^2$
  - **Ký hiệu:** $dd$
  - **Ô Excel:** `Tham_so_DC!D47` và `Tham_so_DC!G47` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}$46^2+(Tham_so_DC!{D|G}$45+Tham_so_DC!{D|G}$43)^2`
  - **Công thức toán:** $dd = a_1^2 + (X_{\sigma r} + X_m)^2$
  - **Giá trị ($x=2$):** Cột `D`: `150771.5735` `Ω²`; Cột `G`: `187735.0311` `Ω²`
  - **Phụ thuộc:** `F-TS-27`, `F-TS-26`
  - **Ghi chú nguồn (Excel):** `|Z_r + Z_m|²`
  - **Loại:** tính toán

- **Mã:** `F-TS-29`
  - **Tên đại lượng:** Phần thực của nhánh song song $Z_r \parallel Z_m$
  - **Ký hiệu:** $R_p$
  - **Ô Excel:** `Tham_so_DC!D48` và `Tham_so_DC!G48` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}$46*Tham_so_DC!{D|G}$43^2/Tham_so_DC!{D|G}$47`
  - **Công thức toán:** $R_p = \operatorname{Re}(Z_r \parallel Z_m) = \dfrac{a_1 X_m^2}{a_1^2 + (X_{\sigma r} + X_m)^2}$
  - **Giá trị ($x=2$):** Cột `D`: `124.4001` `Ω`; Cột `G`: `131.5150` `Ω`
  - **Phụ thuộc:** `F-TS-27`, `F-TS-26`, `F-TS-28`
  - **Ghi chú nguồn (Excel):** `Re(Z_r ∥ Z_m)`
  - **Loại:** tính toán

- **Mã:** `F-TS-30`
  - **Tên đại lượng:** Phần ảo của nhánh song song $Z_r \parallel Z_m$
  - **Ký hiệu:** $X_p$
  - **Ô Excel:** `Tham_so_DC!D49` và `Tham_so_DC!G49` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}$43*(Tham_so_DC!{D|G}$46^2+Tham_so_DC!{D|G}$45*(Tham_so_DC!{D|G}$45+Tham_so_DC!{D|G}$43))/Tham_so_DC!{D|G}$47`
  - **Công thức toán:** $X_p = \operatorname{Im}(Z_r \parallel Z_m) = \dfrac{X_m \left[a_1^2 + X_{\sigma r}(X_{\sigma r} + X_m)\right]}{a_1^2 + (X_{\sigma r} + X_m)^2}$
  - **Giá trị ($x=2$):** Cột `D`: `114.4979` `Ω`; Cột `G`: `152.0179` `Ω`
  - **Phụ thuộc:** `F-TS-26`, `F-TS-27`, `F-TS-28`
  - **Ghi chú nguồn (Excel):** `Im(Z_r ∥ Z_m)`
  - **Loại:** tính toán

- **Mã:** `F-TS-31`
  - **Tên đại lượng:** Mô-đun tổng trở vào một pha
  - **Ký hiệu:** $|Z|$
  - **Ô Excel:** `Tham_so_DC!D50` và `Tham_so_DC!G50` (2 ô công thức)
  - **Công thức Excel:** `=SQRT((Tham_so_DC!{D|G}$38+Tham_so_DC!{D|G}$48)^2+(Tham_so_DC!{D|G}$44+Tham_so_DC!{D|G}$49)^2)`
  - **Công thức toán:** $|Z| = \sqrt{(R_s + R_p)^2 + (X_{\sigma s} + X_p)^2}$
  - **Giá trị ($x=2$):** Cột `D`: `205.1516` `Ω`; Cột `G`: `229.6720` `Ω`
  - **Phụ thuộc:** `F-TS-25`, `F-TS-26`, `F-TS-29`, `F-TS-30`
  - **Ghi chú nguồn (Excel):** `|Z_vào|`
  - **Loại:** tính toán

- **Mã:** `F-TS-32`
  - **Tên đại lượng:** Dòng điện stator tính từ mạch T
  - **Ký hiệu:** $I_s$
  - **Ô Excel:** `Tham_so_DC!D51` và `Tham_so_DC!G51` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!$D$4/Tham_so_DC!{D|G}$50`
  - **Công thức toán:** $I_s = \dfrac{U_{ph}}{|Z|}$
  - **Giá trị ($x=2$):** Cột `D`: `1.1257` `A`; Cột `G`: `1.0055` `A`
  - **Phụ thuộc:** `F-TS-01`, `F-TS-31`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-33`
  - **Tên đại lượng:** Hệ số công suất tính từ mạch T
  - **Ký hiệu:** $\cos\varphi$
  - **Ô Excel:** `Tham_so_DC!D52` và `Tham_so_DC!G52` (2 ô công thức)
  - **Công thức Excel:** `=(Tham_so_DC!{D|G}$38+Tham_so_DC!{D|G}$48)/Tham_so_DC!{D|G}$50`
  - **Công thức toán:** $\cos\varphi = \dfrac{R_s + R_p}{|Z|}$
  - **Giá trị ($x=2$):** Cột `D`: `0.6709` `-`; Cột `G`: `0.6477` `-`
  - **Phụ thuộc:** `F-TS-25`, `F-TS-29`, `F-TS-31`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-34`
  - **Tên đại lượng:** Dòng rotor quy đổi tính từ mạch T
  - **Ký hiệu:** $I_r'$
  - **Ô Excel:** `Tham_so_DC!D53` và `Tham_so_DC!G53` (2 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}$51*Tham_so_DC!{D|G}$43/SQRT(Tham_so_DC!{D|G}$47)`
  - **Công thức toán:** $I_r' = I_s \cdot \dfrac{X_m}{\sqrt{a_1^2 + (X_{\sigma r} + X_m)^2}}$
  - **Giá trị ($x=2$):** Cột `D`: `0.8344` `A`; Cột `G`: `0.6597` `A`
  - **Phụ thuộc:** `F-TS-32`, `F-TS-26`, `F-TS-28`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-35`
  - **Tên đại lượng:** Mô-men điện từ tại $s_n$ tính từ mạch T
  - **Ký hiệu:** $M$
  - **Ô Excel:** `Tham_so_DC!D54` và `Tham_so_DC!G54` (2 ô công thức)
  - **Công thức Excel:** `=3*Tham_so_DC!{D|G}$53^2*Tham_so_DC!{D|G}$46/(2*PI()*Tham_so_DC!$D$11/60)`
  - **Công thức toán:** $M = \dfrac{3\, (I_r')^2 (R_r'/s_n)}{\omega_{\text{đb,cơ}}}, \quad \omega_{\text{đb,cơ}} = \dfrac{2\pi N_s}{60}$
  - **Giá trị ($x=2$):** Cột `D`: `3.0107` `N·m`; Cột `G`: `2.5396` `N·m`
  - **Phụ thuộc:** `F-TS-34`, `F-TS-27`, `F-TS-03`
  - **Ghi chú nguồn (Excel):** `Mô-men tại s_n`
  - **Loại:** tính toán

- **Mã:** `F-TS-36`
  - **Tên đại lượng:** Điện áp Thevenin và bình phương mẫu số Thevenin
  - **Ký hiệu:** $U_{th}$, $d_{th}$
  - **Ô Excel:** `Tham_so_DC!D55:D56` và `Tham_so_DC!G55:G56` (4 ô công thức)
  - **Công thức Excel:**
    - `U_th`: `=Tham_so_DC!$D$4*Tham_so_DC!{D|G}$43/SQRT(Tham_so_DC!{D|G}$38^2+(Tham_so_DC!{D|G}$44+Tham_so_DC!{D|G}$43)^2)`
    - `d_th`: `=Tham_so_DC!{D|G}$38^2+(Tham_so_DC!{D|G}$44+Tham_so_DC!{D|G}$43)^2`
  - **Công thức toán:**
    $$d_{th} = R_s^2 + (X_{\sigma s} + X_m)^2, \qquad U_{th} = U_{ph} \dfrac{X_m}{\sqrt{d_{th}}}$$
  - **Giá trị ($x=2$):**
    - Cột `D`: $U_{th} = 204.0682\text{ V}$, $d_{th} = 106093.5603\text{ }\Omega^2$
    - Cột `G`: $U_{th} = 213.3428\text{ V}$, $d_{th} = 94698.6540\text{ }\Omega^2$
  - **Phụ thuộc:** `F-TS-01`, `F-TS-25`, `F-TS-26`
  - **Ghi chú nguồn (Excel):** `|R_s + j(X_σs + X_m)|²`
  - **Loại:** tính toán

- **Mã:** `F-TS-37`
  - **Tên đại lượng:** Điện trở và điện kháng Thevenin
  - **Ký hiệu:** $R_{th}, X_{th}$
  - **Ô Excel:** `Tham_so_DC!D57:D58` và `Tham_so_DC!G57:G58` (4 ô công thức)
  - **Công thức Excel:**
    - `R_th`: `=Tham_so_DC!{D|G}$38*Tham_so_DC!{D|G}$43^2/Tham_so_DC!{D|G}$56`
    - `X_th`: `=Tham_so_DC!{D|G}$43*(Tham_so_DC!{D|G}$38^2+Tham_so_DC!{D|G}$44*(Tham_so_DC!{D|G}$44+Tham_so_DC!{D|G}$43))/Tham_so_DC!{D|G}$56`
  - **Công thức toán:**
    $$R_{th} = \dfrac{R_s X_m^2}{d_{th}}, \qquad X_{th} = \dfrac{X_m\left[R_s^2 + X_{\sigma s}(X_{\sigma s} + X_m)\right]}{d_{th}}$$
  - **Giá trị ($x=2$):**
    - Cột `D`: $R_{th} = 10.3355\text{ }\Omega$, $X_{th} = 33.7004\text{ }\Omega$
    - Cột `G`: $R_{th} = 14.7189\text{ }\Omega$, $X_{th} = 22.0748\text{ }\Omega$
  - **Phụ thuộc:** `F-TS-25`, `F-TS-26`, `F-TS-36`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-38`
  - **Tên đại lượng:** Mô-men tới hạn và bội số mô-men tới hạn từ mạch T
  - **Ký hiệu:** $M_K, \lambda_K$
  - **Ô Excel:** `Tham_so_DC!D59:D60` và `Tham_so_DC!G59:G60` (4 ô công thức)
  - **Công thức Excel:**
    - `M_K`: `=3*Tham_so_DC!{D|G}$55^2/(2*(2*PI()*Tham_so_DC!$D$11/60)*(Tham_so_DC!{D|G}$57+SQRT(Tham_so_DC!{D|G}$57^2+(Tham_so_DC!{D|G}$58+Tham_so_DC!{D|G}$45)^2)))`
    - `λ_K`: `=Tham_so_DC!{D|G}$59/Tham_so_DC!$D$8`
  - **Công thức toán:**
    $$M_K = \dfrac{3\, U_{th}^2}{2\, \omega_{\text{đb,cơ}} \left(R_{th} + \sqrt{R_{th}^2 + (X_{th} + X_{\sigma r})^2}\right)}, \qquad \lambda_K = \dfrac{M_K}{M_N}$$
  - **Giá trị ($x=2$):**
    - Cột `D`: $M_K = 5.4827\text{ N·m}$, $\lambda_K = 2.1931$
    - Cột `G`: $M_K = 6.9987\text{ N·m}$, $\lambda_K = 2.7995$
  - **Phụ thuộc:** `F-TS-36`, `F-TS-03`, `F-TS-37`, `F-TS-26`, `F-TS-01`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** tính toán

- **Mã:** `F-TS-39`
  - **Tên đại lượng:** Các sai số tương đối so với nhãn máy ($\varepsilon_I, \varepsilon_{\cos}, \varepsilon_M, \varepsilon_\lambda$)
  - **Ký hiệu:** $\varepsilon_I, \varepsilon_{\cos}, \varepsilon_M, \varepsilon_\lambda$
  - **Ô Excel:** `Tham_so_DC!D61:D64` và `Tham_so_DC!G61:G64` (8 ô công thức)
  - **Công thức Excel:** `=Tham_so_DC!{D|G}{51|52|54|60}/Tham_so_DC!$D${5|7|8|9}-1`
  - **Công thức toán:**
    $$\varepsilon_I = \dfrac{I_s}{I_{ph}} - 1,\quad \varepsilon_{\cos} = \dfrac{\cos\varphi_{\text{mô hình}}}{\cos\varphi} - 1,\quad \varepsilon_M = \dfrac{M}{M_N} - 1,\quad \varepsilon_\lambda = \dfrac{\lambda_{K,\text{mô hình}}}{\lambda_K} - 1$$
  - **Giá trị ($x=2$):**
    - Cột `D` (14 CT): `+10.36%`, `+1.65%`, `+20.43%`, `-21.68%`
    - Cột `G` (hiệu chỉnh): `-1.42%`, `-1.86%`, `+1.58%`, `-0.02%`
  - **Phụ thuộc:** `F-TS-32`, `F-TS-33`, `F-TS-35`, `F-TS-38`, `F-TS-01`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** kiểm tra

- **Mã:** `F-TS-40`
  - **Tên đại lượng:** Sai số lớn nhất và Tổng bình phương sai số (hàm mục tiêu Solver)
  - **Ký hiệu:** $\varepsilon_{\max}$, $SS$
  - **Ô Excel:** `Tham_so_DC!D65:D66` và `Tham_so_DC!G65:G66` (4 ô công thức)
  - **Công thức Excel:**
    - `ε_max`: `=MAX(ABS(Tham_so_DC!{D|G}$61),ABS(Tham_so_DC!{D|G}$62),ABS(Tham_so_DC!{D|G}$63),ABS(Tham_so_DC!{D|G}$64))`
    - `SS`: `=Tham_so_DC!{D|G}$61^2+Tham_so_DC!{D|G}$62^2+Tham_so_DC!{D|G}$63^2+Tham_so_DC!{D|G}$64^2`
  - **Công thức toán:**
    $$\varepsilon_{\max} = \max(|\varepsilon_I|, |\varepsilon_{\cos}|, |\varepsilon_M|, |\varepsilon_\lambda|), \qquad SS = \varepsilon_I^2 + \varepsilon_{\cos}^2 + \varepsilon_M^2 + \varepsilon_\lambda^2$$
  - **Giá trị ($x=2$):**
    - Cột `D`: $\varepsilon_{\max} = 0.2168$ (`21.68%`), $SS = 0.09973$
    - Cột `G`: $\varepsilon_{\max} = 0.0186$ (`1.86%`), $SS = 0.0007984$
  - **Phụ thuộc:** `F-TS-39`
  - **Ghi chú nguồn (Excel):** `Tổng bình phương sai số (Solver tối thiểu ô G)`; `Kết luận: bộ hiệu chỉnh (cột G) dùng cho thiết kế FOC và mô phỏng`
  - **Loại:** kiểm tra / hàm mục tiêu Solver

---

## 6. Sheet `Thiet_bi` — Biến tần, điện trở hãm, phanh cơ, hộp số, đóng cắt (`F-TB-01` .. `F-TB-18`)

### Mục A. Biến tần — dòng đỉnh theo sơ đồ vòng tròn gần đúng (`Bài 4 [R5]`)

- **Mã:** `F-TB-01`
  - **Tên đại lượng:** Biến tần đang chọn và góc pha định mức động cơ
  - **Ký hiệu:** $\varphi_N$
  - **Ô Excel:** `Thiet_bi!D3` (tên biến tần) và `Thiet_bi!D4` (2 ô công thức)
  - **Công thức Excel:** `D3=Catalogue!$H$17`; `D4=ACOS(Catalogue!$H$11)`
  - **Công thức toán:** $\varphi_N = \arccos(\cos\varphi_N)$
  - **Giá trị ($x=2$):** `ACS380-04xS-01A8-4`; $\varphi_N = 0.849977565924807\text{ rad}$ ($\approx 48.70^\circ$)
  - **Phụ thuộc:** `F-CA-04`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `φ_N = arccos(cosφ_N)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-TB-02`
  - **Tên đại lượng:** Hệ số vòng tròn
  - **Ký hiệu:** $b$
  - **Ô Excel:** `Thiet_bi!D5`
  - **Công thức Excel:** `=Catalogue!$H$14+SQRT(Catalogue!$H$14^2-1)`
  - **Công thức toán:** $b = \lambda_K + \sqrt{\lambda_K^2 - 1}$
  - **Giá trị ($x=2$):** `5.415339366124403` `-`
  - **Phụ thuộc:** `F-CA-02`
  - **Ghi chú nguồn (Excel):** `b = λ_K + √(λ_K² − 1)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-TB-03`
  - **Tên đại lượng:** Dòng từ hóa (không tải) hiệu dụng
  - **Ký hiệu:** $I_0$
  - **Ô Excel:** `Thiet_bi!D6`
  - **Công thức Excel:** `=Catalogue!$H$10*(SIN(Thiet_bi!$D$4)-Catalogue!$H$11/Thiet_bi!$D$5)`
  - **Công thức toán:** $I_0 = I_N \left(\sin\varphi_N - \dfrac{\cos\varphi_N}{b}\right)$
  - **Giá trị ($x=2$):** `0.6419773720914612` `A`
  - **Phụ thuộc:** `F-CA-02`, `F-TB-01`, `F-TB-02`
  - **Ghi chú nguồn (Excel):** `I_0 = I_N(sinφ − cosφ/b)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-TB-04`
  - **Tên đại lượng:** Thành phần dòng mô-men định mức (hiệu dụng)
  - **Ký hiệu:** $I_{q,N}$
  - **Ô Excel:** `Thiet_bi!D7`
  - **Công thức Excel:** `=SQRT(Catalogue!$H$10^2-Thiet_bi!$D$6^2)`
  - **Công thức toán:** $I_{q,N} = \sqrt{I_N^2 - I_0^2}$
  - **Giá trị ($x=2$):** `0.7926317264168409` `A`
  - **Phụ thuộc:** `F-CA-02`, `F-TB-03`
  - **Ghi chú nguồn (Excel):** `I_q,N = √(I_N² − I_0²)` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-TB-05`
  - **Tên đại lượng:** Dòng đỉnh khi tăng tốc đầy tải
  - **Ký hiệu:** $I_{\text{đỉnh}}$
  - **Ô Excel:** `Thiet_bi!D8`
  - **Công thức Excel:** `=SQRT(Thiet_bi!$D$6^2+(Thiet_bi!$D$7*Phu_tai!$D$34/Catalogue!$H$8)^2)`
  - **Công thức toán:** $I_{\text{đỉnh}} = \sqrt{I_0^2 + \left(I_{q,N} \cdot \dfrac{M_{\max}}{M_N}\right)^2}$
  - **Giá trị ($x=2$):** `1.3273240097541201` `A`
  - **Phụ thuộc:** `F-TB-03`, `F-TB-04`, `F-PT-27`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `I_đỉnh = √[I_0² + (I_q,N·M_max/M_N)²]` | `Bài 4 [R5]`
  - **Loại:** tính toán

- **Mã:** `F-TB-06`
  - **Tên đại lượng:** Dòng quá tải cho phép của biến tần
  - **Ký hiệu:** $1.5\, I_{Hd}$
  - **Ô Excel:** `Thiet_bi!D9`
  - **Công thức Excel:** `=1.5*Catalogue!$H$19`
  - **Công thức toán:** $I_{ol} = 1.5 \cdot I_{Hd}$
  - **Giá trị ($x=2$):** `1.7999999999999998` `A`
  - **Phụ thuộc:** `F-CA-04`
  - **Ghi chú nguồn (Excel):** `150% I_Hd trong 1 phút/10 phút [W-05] tr.12`
  - **Loại:** tính toán

### Mục B. Điện trở hãm $R_h$ — kiểm trường hợp giới hạn $a = a_{\max}$ (đề bài)

- **Mã:** `F-TB-07`
  - **Tên đại lượng:** Lực hãm cực đại (giảm tốc $a_{\max}$, đầy tải, kể $\delta$)
  - **Ký hiệu:** $F_h$
  - **Ô Excel:** `Thiet_bi!D11`
  - **Công thức Excel:** `=Params!$D$28*Params!$D$6*Params!$D$13-Phu_tai!$D$5`
  - **Công thức toán:** $F_h = \delta \cdot M_\Sigma \cdot a_{\max} - F_c$
  - **Giá trị ($x=2$):** `6094.295399999999` `N`
  - **Phụ thuộc:** `F-PA-25`, `F-PA-04`, `F-PA-11`, `F-PT-03`
  - **Ghi chú nguồn (Excel):** `F_h = δ·M_Σ·a_max − F_c` *(Xem Nghi vấn #1: bỏ qua $J_{BMot}$ ở $a_{\max}$)*
  - **Loại:** tính toán

- **Mã:** `F-TB-08`
  - **Tên đại lượng:** Công suất hãm đỉnh về DC-link (ở $a_{\max}$)
  - **Ký hiệu:** $P_{dc}$
  - **Ô Excel:** `Thiet_bi!D12`
  - **Công thức Excel:** `=Thiet_bi!$D$11*Params!$D$12*Params!$D$18*Catalogue!$H$12*Params!$D$36`
  - **Công thức toán:** $P_{dc} = F_h \cdot v_{\max} \cdot \eta \cdot \eta_{\text{đc}} \cdot \eta_{inv}$
  - **Giá trị ($x=2$):** `493.51287245839194` `W`
  - **Phụ thuộc:** `F-TB-07`, `F-PA-10`, `F-PA-16`, `F-CA-02`, `F-PA-33`
  - **Ghi chú nguồn (Excel):** `P_dc = F_h·v·η·η_đc·η_inv (bảo thủ: lấy tại v_max)`
  - **Loại:** tính toán

- **Mã:** `F-TB-09`
  - **Tên đại lượng:** Công suất hãm tại lượng đặt $a^*$ (vận hành bình thường)
  - **Ký hiệu:** $P_{dc}^*$
  - **Ô Excel:** `Thiet_bi!D13`
  - **Công thức Excel:** `=MAX(0,-Phu_tai!$D$37)*Phu_tai!$D$17*Catalogue!$H$12*Params!$D$36`
  - **Công thức toán:** $P_{dc}^* = \max(0, -M_{h,0}) \cdot \omega_m \cdot \eta_{\text{đc}} \cdot \eta_{inv}$
  - **Giá trị ($x=2$):** `29.907535206800755` `W`
  - **Phụ thuộc:** `F-PT-30`, `F-PT-12`, `F-CA-02`, `F-PA-33`
  - **Ghi chú nguồn (Excel):** `Chỉ có khi M_h < 0 (không tải, do quán tính rotor)`
  - **Loại:** tính toán

- **Mã:** `F-TB-10`
  - **Tên đại lượng:** Cận trên điện trở hãm theo công suất
  - **Ký hiệu:** $R_{up} = U_{chop}^2 / P_{dc}$
  - **Ô Excel:** `Thiet_bi!D14`
  - **Công thức Excel:** `=Params!$D$41^2/Thiet_bi!$D$12`
  - **Công thức toán:** $R_{up} = \dfrac{U_{chop}^2}{P_{dc}}$
  - **Giá trị ($x=2$):** `992.8819030780436` `Ω`
  - **Phụ thuộc:** `F-PA-38`, `F-TB-08`
  - **Ghi chú nguồn (Excel):** `R ≤ U_chop²/P_dc`
  - **Loại:** tính toán

- **Mã:** `F-TB-11`
  - **Tên đại lượng:** Cận trên $R_h$ hiệu dụng
  - **Ký hiệu:** $R_{h,\max}$
  - **Ô Excel:** `Thiet_bi!D15`
  - **Công thức Excel:** `=MIN(Thiet_bi!$D$14,Catalogue!$H$23)`
  - **Công thức toán:** $R_{h,\max} = \min(R_{up}, R_{\max})$
  - **Giá trị ($x=2$):** `933` `Ω`
  - **Phụ thuộc:** `F-TB-10`, `F-CA-04`
  - **Ghi chú nguồn (Excel):** `min(U²/P, R_max biến tần)`
  - **Loại:** tính toán

- **Mã:** `F-TB-12`
  - **Tên đại lượng:** Cận dưới $R_{h,\min}$ và điện trở hãm chọn $R_h$
  - **Ký hiệu:** $R_{h,\min}, R_h$
  - **Ô Excel:** `Thiet_bi!D16` và `Thiet_bi!D17` (2 ô công thức)
  - **Công thức Excel:** `D16=Catalogue!$H$22`; `D17=Catalogue!$D$31`
  - **Công thức toán:** $R_{h,\min} = R_{\min}$, chọn $R_h \in [R_{h,\min}, R_{h,\max}]$
  - **Giá trị ($x=2$):** $R_{h,\min} = 99\text{ }\Omega$, $R_h = 210\text{ }\Omega$ (`Danotherm CBH 360 C T 406 210R`)
  - **Phụ thuộc:** `F-CA-04`, `F-CA-05`
  - **Ghi chú nguồn (Excel):** `R_min chopper [W-05] tr.24`; `Danotherm CBH 360 C T 406 210R`
  - **Loại:** tra catalogue (liên kết)

- **Mã:** `F-TB-13`
  - **Tên đại lượng:** Công suất tức thời trên $R_h$ khi chopper dẫn
  - **Ký hiệu:** $U_{chop}^2 / R_h$
  - **Ô Excel:** `Thiet_bi!D18`
  - **Công thức Excel:** `=Params!$D$41^2/Thiet_bi!$D$17`
  - **Công thức toán:** $P_{\text{chop}} = \dfrac{U_{chop}^2}{R_h}$
  - **Giá trị ($x=2$):** `2333.3333333333335` `W`
  - **Phụ thuộc:** `F-PA-38`, `F-TB-12`
  - **Ghi chú nguồn (Excel):** `Phải ≥ P_dc`
  - **Loại:** tính toán

### Mục C. Phanh cơ điện từ

- **Mã:** `F-TB-14`
  - **Tên đại lượng:** Mô-men phanh tối thiểu
  - **Ký hiệu:** $M_{B,\min}$
  - **Ô Excel:** `Thiet_bi!D20`
  - **Công thức Excel:** `=MAX(Params!$D$37*Phu_tai!$D$19,Params!$D$39*Params!$D$38*Catalogue!$H$8)`
  - **Công thức toán:** $M_{B,\min} = \max\!\left(k_p \cdot M_c,\; k_{\text{thử}} \cdot \dfrac{M_{hold}}{M_N} \cdot M_N\right)$
  - **Giá trị ($x=2$):** `3` `N·m` ($\max(1.25 \times 1.874,\; 1.2 \times 1 \times 2.5) = \max(2.3425, 3.0) = 3.0$)
  - **Phụ thuộc:** `F-PA-34`, `F-PT-14`, `F-PA-36`, `F-PA-35`, `F-CA-02`
  - **Ghi chú nguồn (Excel):** `M_B,min = max(k_p·M_c; k_thử·M_hold)`
  - **Loại:** tính toán

- **Mã:** `F-TB-15`
  - **Tên đại lượng:** Mô-men phanh tối đa không trượt (đầy tải)
  - **Ký hiệu:** $M_{B,\max}$
  - **Ô Excel:** `Thiet_bi!D21`
  - **Công thức Excel:** `=Phu_tai!$D$8*Phu_tai!$D$16*Params!$D$18`
  - **Công thức toán:** $M_{B,\max} = F_{\text{bám}} \cdot k_{qđ} \cdot \eta$
  - **Giá trị ($x=2$):** `10.119759559675552` `N·m`
  - **Phụ thuộc:** `F-PT-06`, `F-PT-11`, `F-PA-16`
  - **Ghi chú nguồn (Excel):** `M_B,max = F_bám·k·η` *(Nhân $\eta$ là đúng vật lý khi phanh kẹp giữ bánh xe đang trôi; tuy nhiên Excel chỉ kiểm đầy tải và bỏ sót kiểm tra khi không tải — xem Nghi vấn #7)*
  - **Loại:** tính toán

- **Mã:** `F-TB-16`
  - **Tên đại lượng:** Mô-men phanh chọn (BE1)
  - **Ký hiệu:** $M_B$
  - **Ô Excel:** `Thiet_bi!D22`
  - **Công thức Excel:** `=Catalogue!$D$29`
  - **Công thức toán:** $M_B = M_{B,\text{catalogue}}$
  - **Giá trị ($x=2$):** `5` `N·m`
  - **Phụ thuộc:** `F-CA-05`
  - **Ghi chú nguồn (Excel):** `BE1: 5 / 7 / 10 N·m [W-07]`
  - **Loại:** tra catalogue (liên kết)

### Mục D. Hộp số và đóng cắt

- **Mã:** `F-TB-17`
  - **Tên đại lượng:** Mô-men ra hộp số khi tăng tốc đầy tải
  - **Ký hiệu:** $M_{\text{ra}}$
  - **Ô Excel:** `Thiet_bi!D24`
  - **Công thức Excel:** `=Phu_tai!$D$34*Params!$D$42*Params!$D$18`
  - **Công thức toán:** $M_{\text{ra}} = M_{\max} \cdot i_{\text{thực}} \cdot \eta$
  - **Giá trị ($x=2$):** `512.2778796278401` `N·m`
  - **Phụ thuộc:** `F-PT-27`, `F-PA-39`, `F-PA-16`
  - **Ghi chú nguồn (Excel):** `M_ra = M_max·i·η`
  - **Loại:** tính toán

- **Mã:** `F-TB-18`
  - **Tên đại lượng:** Mô-men ra cho phép hộp số, cầu chì và contactor nguồn
  - **Ký hiệu:** $M_{a,\max}$, `fuse`, `km`
  - **Ô Excel:** `Thiet_bi!D25`, `Thiet_bi!D26`, `Thiet_bi!D27` (2 ô công thức + 1 ô text)
  - **Công thức Excel:** `D25=Catalogue!$D$30`; `D26=Catalogue!$H$26`; `D27="ABB AF09-30-10-13"` (text)
  - **Công thức toán:** —
  - **Giá trị ($x=2$):** $M_{a,\max} = 1550\text{ N·m}$, cầu chì `OFAF000H4 (4 A)`, contactor `ABB AF09-30-10-13`
  - **Phụ thuộc:** `F-CA-05`, `F-CA-04`
  - **Ghi chú nguồn (Excel):** `[W-06] — có thể giảm cỡ hộp số`, `[W-08]`, `AC-3 9 A @400 V [W-10]`
  - **Loại:** tra catalogue

---

## 7. Sheet `Kiem_tra` — 19 điều kiện nghiệm thu & tổng hợp (`F-KT-01` .. `F-KT-20`)

> Mỗi điều kiện `KT-01`..`KT-19` gồm 3 ô công thức trên cùng dòng $r = 2 \dots 20$: `C{r}` (Giá trị), `D{r}` (Ngưỡng), `E{r}` (`IF(..., "ĐẠT", "KHÔNG ĐẠT")`).

- **Mã:** `F-KT-01` (`KT-01`)
  - **Tên đại lượng:** S-curve có đủ 7 đoạn: $a^{*2}/\rho^* < v_{\max}$
  - **Ký hiệu:** `KT-01`
  - **Ô Excel:** `Kiem_tra!C2:E2`
  - **Công thức Excel:** `C2=Phu_tai!$D$25`, `D2=Params!$D$12`, `E2=IF(C2<D2,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $v_{\lim} = \dfrac{(a^*)^2}{\rho^*} < v_{\max}$
  - **Giá trị ($x=2$):** `0.025 < 0.12` `m/s` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PT-19`, `F-PA-10`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-03`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-02` (`KT-02`)
  - **Tên đại lượng:** Lượng đặt gia tốc trong giới hạn đề bài: $a^* \le a_{\max}$
  - **Ký hiệu:** `KT-02`
  - **Ô Excel:** `Kiem_tra!C3:E3`
  - **Công thức Excel:** `C3=Params!$D$26`, `D3=Params!$D$13`, `E3=IF(C3<=D3,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $a^* \le a_{\max}$
  - **Giá trị ($x=2$):** `0.1 <= 0.5` `m/s²` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PA-23`, `F-PA-11`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-03`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-03` (`KT-03`)
  - **Tên đại lượng:** Lượng đặt độ giật trong giới hạn đề bài: $\rho^* \le \rho_{\max}$
  - **Ký hiệu:** `KT-03`
  - **Ô Excel:** `Kiem_tra!C4:E4`
  - **Công thức Excel:** `C4=Params!$D$27`, `D4=Params!$D$14`, `E4=IF(C4<=D4,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $\rho^* \le \rho_{\max}$
  - **Giá trị ($x=2$):** `0.4 <= 2` `m/s³` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PA-24`, `F-PA-12`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-03`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-04` (`KT-04`)
  - **Tên đại lượng:** Chống trượt ở $a^*$: $k_{\text{bám}} \ge 1.2$
  - **Ký hiệu:** `KT-04`
  - **Ô Excel:** `Kiem_tra!C5:E5`
  - **Công thức Excel:** `C5=Phu_tai!$D$8/(Phu_tai!$D$5+Params!$D$28*Params!$D$6*Params!$D$26)`, `D5=Params!$D$31`, `E5=IF(C5>=D5,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $k_{\text{bám}} = \dfrac{F_{\text{bám}}}{F_c + \delta M_\Sigma a^*} \ge k_{\text{bám},\min}$
  - **Giá trị ($x=2$):** `3.742132366965478 >= 1.2` `-` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PT-06`, `F-PT-03`, `F-PA-25`, `F-PA-04`, `F-PA-23`, `F-PA-28`
  - **Ghi chú nguồn (Excel):** `SRS-PERM-01`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-05` (`KT-05`)
  - **Tên đại lượng:** Chống trượt ở giới hạn $a_{\max}$ (tham khảo): $k_{\text{bám}} \ge 1.2$
  - **Ký hiệu:** `KT-05`
  - **Ô Excel:** `Kiem_tra!C6:E6`
  - **Công thức Excel:** `C6=Phu_tai!$D$8/(Phu_tai!$D$5+Params!$D$6*Params!$D$13)`, `D6=Params!$D$31`, `E6=IF(C6>=D6,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $k_{\text{bám}}(a_{\max}) = \dfrac{F_{\text{bám}}}{F_c + M_\Sigma a_{\max}} \ge k_{\text{bám},\min}$ *(không nhân $\delta$, xem Nghi vấn #2)*
  - **Giá trị ($x=2$):** `1.5158773081974815 >= 1.2` `-` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PT-06`, `F-PT-03`, `F-PA-04`, `F-PA-11`, `F-PA-28`
  - **Ghi chú nguồn (Excel):** `SRS-PERM-01`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-06` (`KT-06`)
  - **Tên đại lượng:** Sai lệch vận tốc do $i_{\text{thực}}$ ở tốc độ định mức ĐC $\le 5\%$
  - **Ký hiệu:** `KT-06`
  - **Ô Excel:** `Kiem_tra!C7:E7`
  - **Công thức Excel:** `C7=ABS(INDEX(Chon_DC!$E$17:$H$17,Catalogue!$D$3)/Params!$D$42-1)`, `D7==0.05`, `E7=IF(C7<=D7,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $\left|\dfrac{i_{yc}}{i_{\text{thực}}} - 1\right| \le 0.05$
  - **Giá trị ($x=2$):** `0.00635666458575701` (`0.64%`) `<= 0.05` → **`ĐẠT`**
  - **Phụ thuộc:** `F-CD-10`, `F-CA-01`, `F-PA-39`
  - **Ghi chú nguồn (Excel):** `SRS-PERM-02`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-07` (`KT-07`)
  - **Tên đại lượng:** Điều kiện 1 — phát nhiệt: $P_N \ge P_{N,yc}$
  - **Ký hiệu:** `KT-07`
  - **Ô Excel:** `Kiem_tra!C8:E8`
  - **Công thức Excel:** `C8=INDEX(Chon_DC!$E$4:$H$4,Catalogue!$D$3)`, `D8=Phu_tai!$D$49`, `E8=IF(C8>=D8,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $P_{N,[\text{sel}_{\text{mot}}]} \ge P_{N,yc}$
  - **Giá trị ($x=2$):** `0.37 >= 0.24167415180797028` `kW` → **`ĐẠT`**
  - **Phụ thuộc:** `F-CD-02`, `F-CA-01`, `F-PT-40`
  - **Ghi chú nguồn (Excel):** `SRS-PERM-04`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-08` (`KT-08`)
  - **Tên đại lượng:** Điều kiện 2 — chạy đều: $M_N \ge M_c$
  - **Ký hiệu:** `KT-08`
  - **Ô Excel:** `Kiem_tra!C9:E9`
  - **Công thức Excel:** `C9=INDEX(Chon_DC!$E$5:$H$5,Catalogue!$D$3)`, `D9=Phu_tai!$D$50`, `E9=IF(C9>=D9,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $M_{N,[\text{sel}_{\text{mot}}]} \ge M_{N,yc}$
  - **Giá trị ($x=2$):** `2.5 >= 1.874029548088065` `N·m` → **`ĐẠT`**
  - **Phụ thuộc:** `F-CD-03`, `F-CA-01`, `F-PT-41`
  - **Ghi chú nguồn (Excel):** `Chọn động cơ`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-09` (`KT-09`)
  - **Tên đại lượng:** Điều kiện 3 — quá tải ở lưới −10%: $M_K(-10\%) \ge 1.2\, M_{\max}$
  - **Ký hiệu:** `KT-09`
  - **Ô Excel:** `Kiem_tra!C10:E10`
  - **Công thức Excel:** `C10=INDEX(Chon_DC!$E$6:$H$6,Catalogue!$D$3)`, `D10=Phu_tai!$D$51`, `E10=IF(C10>=D10,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $M_{K,[\text{sel}_{\text{mot}}]}(-10\%) \ge M_{K,yc}$
  - **Giá trị ($x=2$):** `5.117175 >= 4.39704630383108` `N·m` → **`ĐẠT`**
  - **Phụ thuộc:** `F-CD-04`, `F-CA-01`, `F-PT-42`
  - **Ghi chú nguồn (Excel):** `Downstream #7`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-10` (`KT-10`)
  - **Tên đại lượng:** Biến tần: $I_N$ động cơ $\le I_{Hd}$
  - **Ký hiệu:** `KT-10`
  - **Ô Excel:** `Kiem_tra!C11:E11`
  - **Công thức Excel:** `C11=Catalogue!$H$10`, `D11=Catalogue!$H$19`, `E11=IF(C11<=D11,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $I_N \le I_{Hd}$
  - **Giá trị ($x=2$):** `1.02 <= 1.2` `A` → **`ĐẠT`**
  - **Phụ thuộc:** `F-CA-02`, `F-CA-04`
  - **Ghi chú nguồn (Excel):** `[W-05] tr.12`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-11` (`KT-11`)
  - **Tên đại lượng:** Biến tần: dòng đỉnh $\le 1.5\, I_{Hd}$
  - **Ký hiệu:** `KT-11`
  - **Ô Excel:** `Kiem_tra!C12:E12`
  - **Công thức Excel:** `C12=Thiet_bi!$D$8`, `D12=Thiet_bi!$D$9`, `E12=IF(C12<=D12,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $I_{\text{đỉnh}} \le 1.5\, I_{Hd}$
  - **Giá trị ($x=2$):** `1.3273240097541201 <= 1.7999999999999998` `A` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-05`, `F-TB-06`
  - **Ghi chú nguồn (Excel):** `[W-05] tr.12`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-12` (`KT-12`)
  - **Tên đại lượng:** Hãm: $P_{dc}(a_{\max}) \le P_{BRmax}$ biến tần
  - **Ký hiệu:** `KT-12`
  - **Ô Excel:** `Kiem_tra!C13:E13`
  - **Công thức Excel:** `C13=Thiet_bi!$D$12`, `D13=Catalogue!$H$25*1000`, `E13=IF(C13<=D13,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $P_{dc}(a_{\max}) \le 1000\, P_{BRmax}$
  - **Giá trị ($x=2$):** `493.51287245839194 <= 560` `W` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-08`, `F-CA-04`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-04`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-13` (`KT-13`)
  - **Tên đại lượng:** Điện trở hãm: $R_h \ge R_{\min}$
  - **Ký hiệu:** `KT-13`
  - **Ô Excel:** `Kiem_tra!C14:E14`
  - **Công thức Excel:** `C14=Thiet_bi!$D$17`, `D14=Thiet_bi!$D$16`, `E14=IF(C14>=D14,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $R_h \ge R_{h,\min}$
  - **Giá trị ($x=2$):** `210 >= 99` `Ω` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-12`
  - **Ghi chú nguồn (Excel):** `[W-05] tr.24`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-14` (`KT-14`)
  - **Tên đại lượng:** Điện trở hãm: $R_h \le R_{h,\max}$
  - **Ký hiệu:** `KT-14`
  - **Ô Excel:** `Kiem_tra!C15:E15`
  - **Công thức Excel:** `C15=Thiet_bi!$D$17`, `D15=Thiet_bi!$D$15`, `E15=IF(C15<=D15,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $R_h \le R_{h,\max}$
  - **Giá trị ($x=2$):** `210 <= 933` `Ω` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-12`, `F-TB-11`
  - **Ghi chú nguồn (Excel):** `[W-05] tr.24`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-15` (`KT-15`)
  - **Tên đại lượng:** Phanh: $M_B \ge M_{B,\min}$
  - **Ký hiệu:** `KT-15`
  - **Ô Excel:** `Kiem_tra!C16:E16`
  - **Công thức Excel:** `C16=Thiet_bi!$D$22`, `D16=Thiet_bi!$D$20`, `E16=IF(C16>=D16,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $M_B \ge M_{B,\min}$
  - **Giá trị ($x=2$):** `5 >= 3` `N·m` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-16`, `F-TB-14`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-02`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-16` (`KT-16`)
  - **Tên đại lượng:** Phanh: $M_B \le M_{B,\max}$ (không trượt khi đầy tải)
  - **Ký hiệu:** `KT-16`
  - **Ô Excel:** `Kiem_tra!C17:E17`
  - **Công thức Excel:** `C17=Thiet_bi!$D$22`, `D17=Thiet_bi!$D$21`, `E17=IF(C17<=D17,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $M_B \le M_{B,\max}$
  - **Giá trị ($x=2$):** `5 <= 10.119759559675552` `N·m` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-16`, `F-TB-15`
  - **Ghi chú nguồn (Excel):** `SRS-FUNC-02`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-17` (`KT-17`)
  - **Tên đại lượng:** Hộp số: $M_{\text{ra}} \le M_{a,\max}$
  - **Ký hiệu:** `KT-17`
  - **Ô Excel:** `Kiem_tra!C18:E18`
  - **Công thức Excel:** `C18=Thiet_bi!$D$24`, `D18=Thiet_bi!$D$25`, `E18=IF(C18<=D18,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $M_{\text{ra}} \le M_{a,\max}$
  - **Giá trị ($x=2$):** `512.2778796278401 <= 1550` `N·m` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TB-17`, `F-TB-18`
  - **Ghi chú nguồn (Excel):** `[W-06]`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-18` (`KT-18`)
  - **Tên đại lượng:** Bộ tham số hiệu chỉnh: sai số lớn nhất $\le 5\%$
  - **Ký hiệu:** `KT-18`
  - **Ô Excel:** `Kiem_tra!C19:E19`
  - **Công thức Excel:** `C19=Tham_so_DC!$G$65`, `D19==0.05`, `E19=IF(C19<=D19,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $\varepsilon_{\max,\text{hc}} \le 0.05$
  - **Giá trị ($x=2$):** `0.018612273610623675` (`1.86%`) `<= 0.05` → **`ĐẠT`**
  - **Phụ thuộc:** `F-TS-40`
  - **Ghi chú nguồn (Excel):** `Tham_so_DC mục D`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-19` (`KT-19`)
  - **Tên đại lượng:** Bánh xe $D_{bx} = 0.25\text{ m}$: $R_{\max} \le R_{cp}$
  - **Ký hiệu:** `KT-19`
  - **Ô Excel:** `Kiem_tra!C20:E20`
  - **Công thức Excel:** `C20=Phu_tai!$D$11`, `D20=Phu_tai!$D$12`, `E20=IF(C20<=D20,"ĐẠT","KHÔNG ĐẠT")`
  - **Công thức toán:** $R_{\max} \le R_{cp}$
  - **Giá trị ($x=2$):** `41037.192 <= 50000` `N` → **`ĐẠT`**
  - **Phụ thuộc:** `F-PT-08`, `F-PT-09`
  - **Ghi chú nguồn (Excel):** `Phu_tai mục A2`
  - **Loại:** kiểm tra

- **Mã:** `F-KT-20`
  - **Tên đại lượng:** Tổng số điều kiện KHÔNG ĐẠT
  - **Ký hiệu:** —
  - **Ô Excel:** `Kiem_tra!E22`
  - **Công thức Excel:** `=COUNTIF(E2:E20,"KHÔNG ĐẠT")`
  - **Công thức toán:** $\sum_{k=1}^{19} \mathbf{1}(\text{KT-}k = \text{"KHÔNG ĐẠT"}) = 0$
  - **Giá trị ($x=2$):** `0` `-`
  - **Phụ thuộc:** `F-KT-01` .. `F-KT-19`
  - **Ghi chú nguồn (Excel):** —
  - **Loại:** kiểm tra

---

## 8. Nghi vấn & Điểm không nhất quán phát hiện trong Excel

1. **Quán tính rotor + phanh $J_{BMot}$ bị bỏ sót khi tính công suất hãm ở $a_{\max}$ (`F-TB-07`, `F-TB-08`):**
   - Ở `Phu_tai!D32..D33` (`F-PT-25`, `F-PT-26`), $M_{\text{đg}}$ có cộng thành phần quán tính rotor + phanh $J_{BMot} \cdot a^*/k_{qđ}$.
   - Nhưng ở `Thiet_bi!D11..D12` (`F-TB-07`, `F-TB-08`), $F_h = \delta M_\Sigma a_{\max} - F_c$ và $P_{dc} = F_h v_{\max} \eta \eta_{\text{đc}} \eta_{inv} = 493.51\text{ W}$ **chỉ tính phần tải tịnh tiến** mà bỏ qua phần hãm của $J_{BMot}$! Nếu cộng thêm công suất hãm của $J_{BMot}$ tại $a_{\max} = 0.5\text{ m/s}^2$, $v_{\max} = 0.12\text{ m/s}$:
     $$P_{J_B} = \dfrac{J_{BMot}\, a_{\max}}{k_{qđ}} \cdot \omega_m \cdot \eta_{\text{đc}} \eta_{inv} \approx 242.7 \times 0.773 \times 0.97 \approx 182.0\text{ W}$$
     Khi đó tổng $P_{dc} \approx 493.5 + 182.0 = 675.5\text{ W} > P_{BRmax} = 560\text{ W}$ (sẽ khiến `KT-12` vượt ngưỡng nếu hãm gấp ở $a_{\max}$, dù ở lượng đặt vận hành $a^* = 0.1\text{ m/s}^2$ thì $P_{dc}^* = 29.9\text{ W} \ll 560\text{ W}$).

2. **Bất nhất hệ số $\delta = 1.15$ giữa `KT-04` (`F-KT-04`) và `KT-05` (`F-KT-05`):**
   - `Kiem_tra!C5` (`KT-04`, ở $a^*$) tính $k_{\text{bám}} = F_{\text{bám}} / (F_c + \delta M_\Sigma a^*) = 3.742$ (**có** nhân $\delta$).
   - `Kiem_tra!C6` (`KT-05`, ở $a_{\max}$) tính $k_{\text{bám}} = F_{\text{bám}} / (F_c + M_\Sigma a_{\max}) = 1.516$ (**không** nhân $\delta$). Nếu nhân $\delta = 1.15$ giống `KT-04`, $k_{\text{bám}}(a_{\max}) = 1.358$ (vẫn $\ge 1.2$ nhưng thấp hơn). Về bản chất cơ học tiếp xúc bánh-ray, lực bám chỉ thắng lực cản và quán tính tịnh tiến $M_\Sigma$ (không kể quán tính hộp số/động cơ phía trước bánh dẫn), nên `KT-05` đúng vật lý hơn, còn `KT-04` thiên về bảo thủ.

3. **Ô chết `J_tải` (`F-PT-16`, `F-PT-17`), lệch `context.md` và phạm vi đúng của $M_h, M_{h,0}$ (`F-PT-28`, `F-PT-30`):**
   - `Phu_tai!D21` (`F-PT-16`) tính $J_{\text{tải}} = \delta M_\Sigma k_{qđ}^2 = 0.01061\text{ kg·m}^2$ không chia $\eta$ là **đúng định nghĩa bảo toàn động năng** ($\frac{1}{2}J\omega_m^2 = \delta\frac{1}{2}Mv^2$); khi tính mô-men kéo tăng tốc `F-PT-25` ($M_{\text{đg}}$), việc chia phần gia tốc tải cho $\eta$ là hợp lý do tổn hao truyền công suất xuôi qua hộp số (tương đương quán tính hiệu dụng $J_{\text{tải}}/\eta + J_{BMot} = 0.01441\text{ kg·m}^2$). Điểm bất nhất là `Phu_tai!D21..D22` không được ô nào tham chiếu, và `context.md` (dòng 104–105) viết công thức có chia $\eta$ nhưng lại ghi con số $0.0132\text{ kg·m}^2$ ($= 0.01061 + 0.00262$, chưa chia $\eta$).
   - *(Đính chính theo thẩm định)* Tại lượng đặt $a^* = 0.10\text{ m/s}^2$, gia tốc tự trôi do ma sát lăn là $a_{\text{trôi}} = \frac{w_0 g}{\delta} = \frac{0.015 \times 9.81}{1.15} = 0.1280\text{ m/s}^2 > a^*$, nên ở cả đầy tải lẫn không tải đều có $F_c - \delta M a^* > 0$ ($+457.9\text{ N}$ đầy tải; $+65.0\text{ N}$ không tải) — hộp số **vẫn truyền công suất xuôi từ trục ĐC ra bánh xe**, vì vậy công thức $M_h = M_c - M_{\text{đg}}$ và $M_{h,0} = M_{c,0} - M_{\text{đg},0}$ (chia $\eta$) **đúng vật lý tại $a^* = 0.10\text{ m/s}^2$** (chỉ sai chiều $\eta$ nếu tăng $a^* > 0.128\text{ m/s}^2$). Sở dĩ $M_{h,0} = -0.2675\text{ N·m} < 0$ là do rotor $J_{BMot}$ (nằm trước hộp số) xả động năng ($0.3256\text{ N·m}$): cấp $0.0581\text{ N·m}$ vào hộp số và phát tái sinh $0.2675\text{ N·m}$ về stator.

4. **Viết cứng `0.00262` trong bảng độ nhạy `Chon_DC!E21:E25` (`F-CD-13`) và giả định $J_{BMot}$ đồng nhất:**
   - `Catalogue!D15:G15` gán chung $J_{BMot} = 0.00262\text{ kg·m}^2$ (của `DRN80M4`) cho cả 4 khung máy `DRN71MS4..DRN80M4`.
   - Trong `Chon_DC!E21:E25`, công thức viết cứng `0.00262` thay vì tham chiếu `Catalogue!$H$15`, nên nếu cập nhật `Catalogue!$H$15` thì bảng độ nhạy `Chon_DC` không tự cập nhật.

5. **Không nhất quán công suất đầu vào giữa nhãn máy (`CT1`) và hiệu suất (`F-TS-20`):**
   - Từ nhãn máy $U_N=400\text{ V}, I_N=1.02\text{ A}, \cos\varphi=0.66$, `Tham_so_DC!D13` (`CT1`) tính $P_{e,n} = 466.41\text{ W}$.
   - Nhưng ở mục C (`Tham_so_DC!D30`, `F-TS-20`), $\Sigma\Delta P = P_N/\eta_{\text{đc}} - P_N = 370/0.773 - 370 = 108.65\text{ W}$, tương ứng $P_1 = 478.65\text{ W}$ (lệch $12.25\text{ W} \approx 2.6\%$ so với $P_{e,n}$ do làm tròn số liệu catalogue).
   - Đồng thời `F-TS-21` ($\Delta P_{Cu2} = \frac{s_n}{1-s_n} P_N$) bỏ qua $\Delta P_{\text{cơ}} + \Delta P_{\text{phụ}}$ trong công suất điện từ, còn mạch kiểm chứng hình T (mục D) không có nhánh $R_{Fe}$ nên hiệu suất suy ra từ mô hình ($\approx 83.4\%$) cao hơn hiệu suất catalogue ($77.3\%$).

6. **Lỗi in trên slide gốc `Class_3` (Excel đã tự sửa) & trùng lặp $T_s \equiv T_r$ (`F-TS-06`, `F-TS-10`, `F-TS-16`):**
   - Đối chiếu ảnh gốc `Class_3_AC_Motor_Drive.pptx` slide 9–10: slide gốc in nhầm mẫu số `CT3` là $s_n = (N_s - N_n)/N_n$ (đúng phải là chia $N_s$) và thiếu số đôi cực $p$ ở `CT6` ($\omega_{sl,n} = 2\pi f_n - N_n \frac{2\pi}{60}$); **Excel (`F-TS-06`, `F-TS-10`) đã tự sửa đúng vật lý cả hai chỗ này**.
   - Như Excel đã tự ghi chú tại `Tham_so_DC!G25`: thay `CT10` vào `CT12` cho $T_s = \frac{X_s}{\omega_s R_s} = \frac{I_{sq,n}}{\omega_{sl,n} I_{sd,n}} = T_r = 0.07826\text{ s}$ (hệ quả của giả thiết $R_s \approx R_r$ trong bài giảng). Ngoài ra ở mục D cột D, $X_{\sigma s} + X_{\sigma r} = \omega_s(L_s + L_r - 2 L_m) = 65.26\,\Omega \ne X_\sigma = 62.84\,\Omega$ do $L_s \ne L_r$ và $X_\sigma = \sigma X_s$ là điện kháng tản tổng quy đổi về stator chứ không phải tổng trực tiếp $X_{\sigma s} + X_{\sigma r}$.

7. **Chênh lệch $U_{\text{lưới}} = 380\text{ V}$ vs $U_N = 400\text{ V}$ (`F-TB-03..05`) & bỏ sót kiểm tra phanh không tải (`F-TB-15`, `KT-16`):**
   - `Chon_DC!E6:H6` (`F-CD-04`) giảm $M_K$ theo $(342/400)^2 = 0.731$ (khi xét sụt áp $-10\%$ trên lưới $380\text{ V}$), còn `Thiet_bi!D6:D8` (`F-TB-03..05`) tính $I_0, I_{q,N}, I_{\text{đỉnh}} = 1.327\text{ A}$ theo nhãn $400\text{ V}$ ($I_N = 1.02\text{ A}$); nếu xét trường hợp từ thông suy giảm ở $342\text{ V}$ thì $I_{\text{đỉnh}} \approx 1.47\text{ A} \le 1.5 I_{Hd} = 1.80\text{ A}$ (`KT-11` vẫn đạt).
   - *(Đính chính theo thẩm định)* Công thức `F-TB-15` ($M_{B,\max} = F_{\text{bám}} k_{qđ} \eta = 10.12\text{ N·m}$) nhân $\eta$ là **đúng vật lý chính xác** (khi phanh cơ kẹp dừng bánh xe đang trôi, năng lượng truyền ngược từ bánh xe qua hộp số về phanh nên ma sát hộp số hỗ trợ hãm bánh xe: $F_{\text{phanh}} = M_B / (k_{qđ}\eta) \le F_{\text{bám}}$). Thiếu sót thực sự của `F-TB-15`/`KT-16` là **chỉ kiểm tra đầy tải ($10.12 \ge 5\text{ N·m}$) mà bỏ sót khi không tải** ($m_0 = 2022\text{ kg} \implies F_{\text{bám},0} = 1983.6\text{ N} \implies M_{B,\max,0} = 1.44\text{ N·m} < 5\text{ N·m}$: nếu mất điện đột ngột lúc chạy không tải ở $v_{\max}$, bánh dẫn sẽ trượt ngắn $\approx 7.3\text{ mm}$).

8. **Hạn chế về áp lực tiếp xúc bánh xe $p_{cp} = 5\text{ N/mm}^2$ (`F-PA-41`), quy ước dấu mô-men lùi (`F-PT-43`), thiếu kiểm tra nhiệt $P_{Rh}$ (`F-CA-05`) & `Defined Names`:**
   - `Params!G45` tự ghi chú: `"Giả định nhóm — cần đối chiếu giáo trình máy trục"`.
   - `F-PT-43` (`Phu_tai!C67:E69`): nhãn góc phần tư `III` và `IV` đúng trên mặt phẳng $(\omega, M)$, nhưng cột `E` biểu diễn mô-men chiếu theo **chiều chuyển động** ($+0.800, +0.266, -0.267\text{ N·m}$) thay vì theo trục tọa độ cố định.
   - `Catalogue!D32` khai báo $P_{Rh} = 200\text{ W}$ nhưng bảng `Kiem_tra` chưa có dòng kiểm tra công suất nhiệt trung bình của điện trở hãm (thực tế trong S3-40% $\bar{P}_{Rh} \approx 0.04\text{ W} \ll 200\text{ W}$).
   - File Excel không có `Defined Names` thực sự dù mô tả nhiệm vụ nhắc tới; thay vào đó dùng mã ký hiệu ở cột `A`.

9. **Các ô tính ra nhưng không nối tiếp trong workbook (`unused cells`):**
   - `Params!D10` ($\omega_p$, chỉ dùng cho `D11`) và `Params!D11` ($T_p = 6.95\text{ s}$) — phục vụ thiết kế điều khiển chống lắc ở phần mô phỏng, không đi vào luồng chọn thiết bị.
   - `Phu_tai!D4` ($n_{bx}$), `D7` ($P_{\text{tĩnh}}$), `D10` ($R_{tb}$), `D18` ($n_m$), `D21..D22` ($J_{\text{tải}}, J_{\text{tải},0}$), `D28` ($s_{acc}$), `D30` ($\theta_0$), `D43` ($L_{ht}$), `Thiet_bi!D13` ($P_{dc}^*$), `D18` ($P_{\text{chop}}$): tính để đối chiếu/báo cáo và kiểm chứng vật lý.
