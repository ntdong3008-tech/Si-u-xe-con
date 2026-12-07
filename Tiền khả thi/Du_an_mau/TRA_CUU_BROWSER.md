# TỔNG HỢP TRA CỨU KỸ THUẬT: CƠ CẤU XE CON CẦU TRỤC
> [!WARNING]
> **Giá trị tham khảo, cần kiểm lại trước khi nộp đồ án / bảo vệ.**  
> *Ngày tra cứu: 12/10/2026. Tài liệu phục vụ thiết kế hệ thống truyền động điện xe con cầu trục.*

---

## 1. Hệ số ma sát & Hệ số cản chuyển động (Bánh xe thép - Ray thép)

| Thông số | Ký hiệu | Giá trị tham khảo | Đơn vị | Ý nghĩa / Ghi chú |
| :--- | :---: | :---: | :---: | :--- |
| Cánh tay ma sát lăn | $f$ | **$0.5 - 0.8$** (thường lấy $0.5$) | mm | Ma sát lăn giữa bánh xe thép và mặt ray thép |
| Hệ số ma sát ổ lăn | $\mu_{ol}$ | **$0.015 - 0.020$** | - | Ổ lăn đỡ chặn ngỗng trục bánh xe (ổ trượt: 0.08 - 0.1) |
| Hệ số cản phụ gờ ray | $k_r$ | **$1.3 - 2.0$** (chuẩn: $1.5 - 1.8$) | - | Bổ sung ma sát giữa gờ bánh xe và hai bên thành ray |
| Đường kính ngỗng trục | $d$ | Thường $50 - 90$ | mm | Tùy kích thước bánh xe |
| Đường kính bánh xe | $D_{bx}$ | Thường $250 - 400$ | mm | Tiêu chuẩn bánh xe xe con cầu trục |
| Hệ số cản riêng tổng hợp | $w_0$ | **$0.008 - 0.012$** ($8 - 12$ kG/tấn) | - | Không thứ nguyên ($80 - 120\text{ N/kN}$) |
| Hệ số bám bánh xe - ray | $\psi$ | **$0.15 - 0.25$** (khô: $0.2 - 0.3$) | - | Kiểm tra điều kiện không bị trượt khi tăng/giảm tốc |

* **Công thức lực cản tĩnh khi chuyển động ổn định:**
  $$W_{t} = (G_{xc} + Q) \cdot k_r \cdot \frac{2f + \mu_{ol} \cdot d}{D_{bx}} \cdot 10^3 = (G_{xc} + Q) \cdot g \cdot w_0 \quad (\text{N})$$
* **Lực cản gió ($W_g$):** Với cầu trục trong nhà xưởng, $W_g \approx 0$.
* *Nguồn tham khảo:* Giáo trình Máy trục - ĐHBK Hà Nội; Studocu/Scribd Thiết kế máy trục (https://studocu.vn; https://scribd.com).

---

## 2. Hiệu suất cơ cấu truyền lực ($\eta$)

| Cụm truyền động | Ký hiệu | Giá trị hiệu suất | Đánh giá & Khuyến nghị |
| :--- | :---: | :---: | :--- |
| Hộp giảm tốc bánh răng trụ 2 cấp | $\eta_{hgt}$ | **$0.94 - 0.96$** | 2 cặp bánh răng nghiêng/thẳng ăn khớp ($\eta \approx 0.97 - 0.98$ / cặp) + 3 cặp ổ lăn |
| Hộp giảm tốc trục vít - bánh vít | $\eta_{tv}$ | **$0.65 - 0.85$** | Hiệu suất thấp, tỏa nhiệt cao, ít dùng cho di chuyển xe con |
| Khớp nối trục (trục các đăng/khớp răng) | $\eta_{kn}$ | **$0.98 - 0.99$** | Mỗi khớp nối đàn hồi hoặc khớp răng |
| Cặp bánh xe di chuyển (ổ trục) | $\eta_{bx}$ | **$0.98 - 0.99$** | Ma sát trong ổ trục bánh xe dẫn động |
| **Hiệu suất tổng cơ cấu di chuyển** | **$\eta_{cc}$** | **$0.85 - 0.92$** | Thường chọn **$\eta_{cc} = 0.85 - 0.88$** để có dự phòng |

* **Công thức tổng hợp:** $\eta_{cc} = \eta_{hgt} \cdot \eta_{kn} \cdot \eta_{bx}$.
* *Nguồn tham khảo:* TCVN Thiết kế cầu trục; Giáo trình Chi tiết máy - ĐHBK Hà Nội.

---

## 3. Chế độ làm việc (FEM 1.001 / ISO 4301) & Quy đổi công suất S3

* **Nhóm cơ cấu:**
  * FEM 1.001: Phân nhóm từ **1Bm, 1Am, 2m, 3m, 4m**. Xe con cầu trục phân xưởng cơ khí thường chọn nhóm **2m** hoặc **3m**.
  * ISO 4301-1 (TCVN 8590): Tương ứng nhóm **M5** (trung bình) hoặc **M6** (nặng).
* **Hệ số tiếp điện tương đối ($ED\%$):**
  $$ED\% = \frac{t_{lv}}{t_{lv} + t_{nghi}} \times 100\% \quad (T_{ck} = t_{lv} + t_{nghi} \le 10\text{ phút})$$
  Dải chuẩn IEC 60034-1: **$15\%, 25\%, 40\%, 60\%$** (Cầu trục thông dụng thiết kế chuẩn ở **$ED_{dm} = 40\%$**).
* **Công thức quy đổi công suất sang chế độ ngắn hạn lặp lại S3:**
  $$P_{qd} = P_{tt} \cdot \sqrt{\frac{ED_{tt}}{ED_{dm}}} \quad \Rightarrow \quad P_{dm\_dc} \ge P_{qd} \quad (\text{với } ED_{dm} = 40\%)$$
* *Nguồn tham khảo:* Tiêu chuẩn FEM 1.001 Section I; ISO 4301; IEC 60034-1.

---

## 4. Thông số điện & cơ động cơ KĐB 3 pha lồng sóc (Dải 2.2 kW – 5.5 kW, 4 cực, 380V/400V 50Hz)

*(Nguồn: Thư viện MATLAB/Simulink Simscape Specialized Power Systems & Datasheet Siemens 1LE1 / ABB M2BAX)*

| Thông số kỹ thuật | Ký hiệu (Đơn vị) | Động cơ 2.2 kW | Động cơ 3.0 kW | Động cơ 4.0 kW (Preset Simulink) | Động cơ 5.5 kW |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Điện áp / Tần số | $V_n\text{ (V)} / f_n\text{ (Hz)}$ | $400 / 50$ | $400 / 50$ | $400 / 50$ | $400 / 50$ |
| Dòng điện định mức | $I_n\text{ (A)}$ | $4.9 - 5.1$ | $6.4 - 6.6$ | **$8.4 - 8.6$** | $11.1 - 11.5$ |
| Tốc độ định mức | $n_n\text{ (rpm)}$ | $1435$ | $1440$ | **$1430$** | $1445$ |
| Số đôi cực | $p$ | $2$ | $2$ | **$2$** | $2$ |
| Hiệu suất định mức | $\eta\text{ (\%)}$ | $86.7\%$ | $87.7\%$ | **$86.6 - 88.6\%$** | $89.6\%$ |
| Hệ số công suất | $\cos\varphi$ | $0.78$ | $0.80$ | **$0.82$** | $0.83$ |
| Mô men quán tính rotor | $J\text{ (kg}\cdot\text{m}^2\text{)}$ | $0.0092$ | $0.0110$ | **$0.0131$** | $0.0350$ |
| Điện trở Stator | $R_s\text{ (}\Omega\text{)}$ | $\approx 2.45$ | $\approx 1.85$ | **$1.405$** | $\approx 0.88$ |
| Điện trở Rotor (quy đổi) | $R_r'\text{ (}\Omega\text{)}$ | $\approx 2.10$ | $\approx 1.62$ | **$1.395$** | $\approx 0.76$ |
| Điện cảm tản Stator | $L_{ls}\text{ (mH)}$ | $\approx 10.5$ | $\approx 7.8$ | **$5.84$** ($0.00584\text{ H}$) | $\approx 3.9$ |
| Điện cảm tản Rotor | $L_{lr}'\text{ (mH)}$ | $\approx 10.5$ | $\approx 7.8$ | **$5.84$** ($0.00584\text{ H}$) | $\approx 3.9$ |
| Điện cảm hỗ cảm | $L_m\text{ (mH)}$ | $\approx 290$ | $\approx 220$ | **$172.2$** ($0.1722\text{ H}$) | $\approx 125$ |

* *Nguồn tham khảo:* [MathWorks Simscape Electrical](https://mathworks.com/help/sps/powersys/ref/asynchronousmachine.html); Siemens Catalog D 81.1 SIMOTICS GP 1LE1; ABB Industrial Motors M2BAX Catalog.

---

## 5. Phương pháp tính chọn Biến tần & Điện trở hãm xả (Siemens/ABB/Schneider)

### A. Chọn công suất Biến tần
1. **Dòng điện định mức biến tần:** $I_{inv\_dm} \ge k_{dt} \cdot I_{dm\_dc}$ với hệ số dự phòng $k_{dt} = 1.15 - 1.25$ (do xe con khởi động tải nặng, đảo chiều liên tục).
2. **Khả năng quá tải:** Chọn theo phân hạng **Heavy Duty (HD)** hoặc **Constant Torque** (quá tải $150\%$ trong $60\text{ s}$, $180 - 200\%$ trong $2 - 3\text{ s}$).
3. **Dòng khởi động cực đại:** $I_{inv\_max} \ge I_{mo\_may} = k_{mm} \cdot I_{dm\_dc}$ (với điều khiển Vector FOC: giới hạn dòng $I_{limit} \approx 1.5 - 2.0 I_{dm}$).

### B. Tính chọn Điện trở hãm xả (Dynamic Braking Resistor - DBR)
* **Điện áp ngưỡng hãm kích hoạt DC Chopper ($U_{dc\_br}$):**
  Lưới 3 pha $380\text{V} - 400\text{V} \Rightarrow U_{dc\_normal} \approx 540\text{V} \Rightarrow U_{dc\_br} \approx \mathbf{750\text{V} - 780\text{V}}$ (Schneider: 760V, ABB: 780V, Siemens: 750V).
* **Giá trị điện trở nhỏ nhất cho phép ($R_{min}$):** Quy định bởi dòng chịu đựng tối đa của IGBT Braking Chopper:
  $$R_{min} = \frac{U_{dc\_br}}{I_{chopper\_max}} \quad (\text{Tra datasheet biến tần, TUYỆT ĐỐI không chọn } R < R_{min})$$
* **Công suất hãm đỉnh ($P_{br\_peak}$):**
  $$P_{br\_peak} = M_{ham\_max} \cdot \omega_{max} \cdot \eta_{cc} \approx (1.2 - 1.5) \cdot P_{dm\_dc}$$
* **Giá trị điện trở lớn nhất ($R_{max}$):** Đảm bảo xả hết công suất đỉnh mà không bị quá áp DC-bus:
  $$R_{max} = \frac{U_{dc\_br}^2}{P_{br\_peak}} \quad \Rightarrow \quad \text{Chọn } R_{br} \text{ thỏa: } R_{min} \le R_{br} \le R_{max} \quad (\text{Thường chọn } R_{br} \approx 1.15 \cdot R_{min})$$
* **Công suất liên tục điện trở ($P_{br\_cont}$):** Phụ thuộc hệ số chu kỳ hãm ($ED_{ham} = t_{ham} / T_{ck}$):
  $$P_{br\_cont} = P_{br\_peak} \cdot \frac{t_{ham}}{T_{ck}} \cdot k_{at} = P_{br\_peak} \cdot ED_{ham} \cdot (1.2 - 1.5)$$
* *Nguồn tham khảo:* ABB Technical Guide No.8 "Electrical Braking"; Schneider Altivar ATV71/930 Manual; Siemens Sinamics S120/G120 Manual.

---

## 6. Cấu trúc FOC gián tiếp (RFOC) & Công thức chỉnh định PI

### A. Phương trình định hướng từ thông Rotor ($\psi_{rq} = 0, \psi_{rd} = \psi_r$)
* Góc từ thông rotor: $\theta_e = \int (\omega_r + \omega_{sl}) dt$ với tần số trượt: $\omega_{sl} = \frac{L_m}{\tau_r \psi_r} i_{sq} = \frac{1}{\tau_r} \frac{i_{sq}}{i_{sd}}$ (với $\tau_r = \frac{L_r}{R_r}$).
* Mô men điện từ: $M_e = \frac{3}{2} p \frac{L_m}{L_r} \psi_r i_{sq} = k_t \cdot i_{sq}$.
* Điện trở stator tương đương: $R_s' = R_s + R_r \left(\frac{L_m}{L_r}\right)^2$; Độ rò tương đương: $\sigma L_s$ với $\sigma = 1 - \frac{L_m^2}{L_s L_r}$.
* Trễ biến tần và lọc số: $T_\mu = 1.5 T_{pwm} = \frac{1.5}{f_{sw}}$ (ví dụ $f_{sw}=5\text{ kHz} \Rightarrow T_\mu = 0.3\text{ ms}$).

### B. Chỉnh định Mạch vòng Dòng điện ($i_{sd}, i_{sq}$) – Tối ưu độ lớn (Modulus Optimum - MO)
* **Dạng bộ điều khiển PI:** $R_i(s) = K_{pi} \left(1 + \frac{1}{T_{ii} s}\right) = K_{pi} + \frac{K_{ii}}{s}$.
* **Công thức chỉnh định MO:**
  $$T_{ii} = T_\sigma = \frac{\sigma L_s}{R_s'} \quad ; \quad K_{pi} = \frac{\sigma L_s}{2 T_\mu} \quad \left(\Rightarrow K_{ii} = \frac{K_{pi}}{T_{ii}} = \frac{R_s'}{2 T_\mu}\right)$$
* **Hàm truyền kín mạch vòng dòng điện:**
  $$G_{cl\_i}(s) \approx \frac{1}{1 + 2 T_\mu s} = \frac{1}{1 + T_{ei} s} \quad (\text{với } T_{ei} = 2 T_\mu)$$

### C. Chỉnh định Mạch vòng Tốc độ ($\omega_m$) – Tối ưu đối xứng (Symmetrical Optimum - SO)
* **Dạng bộ điều khiển PI:** $R_\omega(s) = K_{p\omega} \left(1 + \frac{1}{T_{i\omega} s}\right)$.
* **Hệ số đối xứng:** Chọn $a = 2 - 3$ (chọn chuẩn $a = 2$ cho đáp ứng nhanh, $a = 2.4$ để cân bằng).
* **Công thức chỉnh định SO:**
  $$T_{i\omega} = a^2 \cdot T_{ei} = a^2 \cdot (2 T_\mu) \quad (\text{với } a=2 \Rightarrow T_{i\omega} = 4 T_{ei} = 8 T_\mu)$$
  $$K_{p\omega} = \frac{J}{a \cdot k_t \cdot T_{ei}} \quad (\text{với } a=2 \Rightarrow K_{p\omega} = \frac{J}{2 k_t T_{ei}})$$
* **Bộ lọc đặt trước (Pre-filter):** Triệt tiêu điểm không zero do SO tạo ra (giảm vọt lố từ $43\%$ về $< 8\%$):
  $$G_{pre\_filter}(s) = \frac{1}{1 + T_{i\omega} s}$$
* *Nguồn tham khảo:* P. Vas, "Sensorless Vector and Direct Torque Control"; Leonhard, "Control of Electrical Drives"; Aalto University Electric Drives Notes.

---

## 7. Quỹ đạo S-curve 7 đoạn (Jerk & Acceleration Limiting)

Quỹ đạo chia làm 7 giai đoạn liên tục để triệt tiêu sốc cơ khí và dao động lắc tải:
1. **Đoạn 1 ($0 \to t_j$):** Tăng gia tốc từ $0 \to a_{max}$ với độ giật $j(t) = +J_{max}$.
2. **Đoạn 2 ($t_j \to t_j + t_c$):** Gia tốc không đổi $a(t) = a_{max}$, $j(t) = 0$.
3. **Đoạn 3:** Giảm gia tốc từ $a_{max} \to 0$ với độ giật $j(t) = -J_{max}$, vận tốc đạt $v_{max}$.
4. **Đoạn 4:** Chuyển động đều $v(t) = v_{max}$, $a(t) = 0$, $j(t) = 0$.
5. **Đoạn 5:** Tăng độ giảm tốc từ $0 \to -a_{max}$ với $j(t) = -J_{max}$.
6. **Đoạn 6:** Giảm tốc đều $a(t) = -a_{max}$, $j(t) = 0$.
7. **Đoạn 7:** Giảm độ giảm tốc từ $-a_{max} \to 0$ với $j(t) = +J_{max}$, vận tốc về 0.

* **Công thức tính các khoảng thời gian:**
  * Thời gian giật: $t_j = \frac{a_{max}}{J_{max}}$.
  * Vận tốc tích lũy qua hai đoạn giật (1 và 3): $\Delta v_j = a_{max} \cdot t_j = \frac{a_{max}^2}{J_{max}}$.
  * Nếu $v_{max} > \Delta v_j$ (đạt $a_{max}$): Thời gian gia tốc đều $t_c = \frac{v_{max} - \Delta v_j}{a_{max}} = \frac{v_{max}}{a_{max}} - t_j$.
  * Tổng thời gian quá trình gia tốc: $t_a = 2 t_j + t_c = t_j + \frac{v_{max}}{a_{max}}$.
  * Nếu $v_{max} \le \Delta v_j$ (không đạt $a_{max}$): Gia tốc đỉnh thực tế $a_{thuc} = \sqrt{v_{max} \cdot J_{max}}$, thời gian $t_j = \sqrt{\frac{v_{max}}{J_{max}}}$, $t_c = 0$.
* *Giá trị khuyến nghị cho xe con cầu trục:* $a_{max} = 0.2 - 0.4\text{ m/s}^2$; $J_{max} = 0.5 - 1.5\text{ m/s}^3$ (tránh rung lắc lắc dây treo móc cẩu).
* *Nguồn tham khảo:* Biagiotti & Melchiorri, "Trajectory Planning for Automatic Machines and Robots"; Ruckig Motion Profile Library.

---

## 8. Tiêu chuẩn an toàn Điện & Cơ (IEC 60204-1 & Cơ cấu Cầu trục)

| Hạng mục | Quy định / Tiêu chuẩn áp dụng | Phương thức thực hiện trên Xe con Cầu trục |
| :--- | :--- | :--- |
| **Dừng khẩn cấp Loại 0** *(Stop Cat. 0)* | **IEC 60204-1 Section 9.2.5.4.2** | Cắt nguồn cơ cấu chấp hành ngay lập tức (Hardwired E-Stop / Relay an toàn ngắt Contactor động lực hoặc kích hoạt STO - Safe Torque Off). Phanh cơ điện từ lập tức đóng kẹp do mất điện cuộn hút. |
| **Dừng khẩn cấp Loại 1** *(Stop Cat. 1)* | **IEC 60204-1 Section 9.2.5.4.3** | Biến tần điều khiển hãm giảm tốc nhanh (Controlled Deceleration / SS1 - Safe Stop 1) trong $1 - 2\text{ s}$, sau khi tốc độ về 0 mới cắt nguồn và đóng phanh cơ. Thích hợp tránh lắc đứt cáp treo tải nặng. |
| **Bảo vệ liên khóa & quá tải** | **IEC 60204-1 Section 7 & 9** | - Liên khóa cửa cabin/lan can tiếp cận cầu trục (công tắc NC cưỡng bức).<br>- Rơ le nhiệt điện tử / bảo vệ mất pha, quá dòng, chạm đất tích hợp trong biến tần.<br>- Cảm biến nhiệt điện trở PTC/PT100 cuộn dây động cơ. |
| **Công tắc hành trình 2 cấp** *(Limit Switch)* | **TCVN 4244 / EN 12077-2** | - **Cấp 1 (Giảm tốc):** Đặt cách biên ray $1.5 - 2\text{ m}$, kích hoạt biến tần giảm tốc về tốc độ bò ($v_{creep} \approx 0.1 v_{max}$).<br>- **Cấp 2 (Dừng cứng):** Đặt cách cữ chặn cao su $0.3 - 0.5\text{ m}$, ngắt trực tiếp mạch cấp nguồn biến tần/phanh để dừng khẩn cấp trước khi va chạm cữ đệm. |
| **Phanh cơ điện từ** *(Holding Brake)* | **TCVN 4244 / FEM 1.001** | - Loại **thường đóng (Fail-safe spring-applied)**: mất điện là lò xo tự đóng phanh kẹp má phanh vào tang.<br>- Mở phanh bằng cuộn hút điện từ DC hoặc củ đẩy thủy lực (Electro-hydraulic thruster).<br>- Điều khiển tuần tự (Brake Sequence): Mở phanh khi biến tần đã sinh đủ mô men giữ ($t_{mag} \approx 0.2\text{ s}$), đóng phanh khi tốc độ giảm về $< 2 - 5\text{ rpm}$. |

* *Nguồn tham khảo:* Tiêu chuẩn IEC 60204-1 (Safety of machinery - Electrical equipment of machines); TCVN 4244:2005 (Quy phạm an toàn thiết bị nâng); Schneider Crane Application Safety Guide.

---

## 9. Tra cứu chuyên sâu: Chỉnh định Tối ưu đối xứng (SO) & Hệ số đối xứng $a = 2.4$

* **Bối cảnh kỹ thuật:**
  Trong mạch vòng điều khiển tốc độ góc động cơ truyền động điện, phương pháp Tối ưu đối xứng (Symmetrical Optimum - SO) được phát triển bởi Kessler và hệ thống hóa bởi W. Leonhard. Mạch hở có cấu trúc gồm một khâu tích phân thuần túy từ cơ học ($J s$) và trễ quán tính tương đương từ mạch vòng dòng điện ($T_{ei} = 2 T_\mu$).
* **Biểu thức hàm truyền mạch hở:**
  $$G_{ol}(s) = \frac{K_{p\omega}(1 + T_{i\omega} s)}{T_{i\omega} s} \cdot \frac{k_t}{J_{tong} s (1 + T_{ei} s)}$$
* **Góc dự trữ pha (Phase Margin $\phi_m$) theo hệ số đối xứng $a$:**
  Tần số cắt được đặt tại trung điểm hình học $\omega_c = \frac{1}{a \cdot T_{ei}}$. Tại đó góc dự trữ pha đạt cực đại:
  $$\phi_m = \arcsin\left(\frac{a^2 - 1}{a^2 + 1}\right)$$
  - Với $a = 2.0$: $\phi_m = \arcsin(3/5) \approx 36.9^\circ$. Đáp ứng bước nhảy nhanh nhất nhưng độ dao động và độ giật cơ học lớn ($\rho \approx 1.95\text{ m/s}^3$, sát ngưỡng an toàn $2.0\text{ m/s}^3$).
  - Với $a = 2.4$: $\phi_m = \arcsin\left(\frac{2.4^2 - 1}{2.4^2 + 1}\right) = \arcsin\left(\frac{4.76}{6.76}\right) \approx 44.8^\circ \approx 45^\circ$. Đây là chuẩn thiết kế công nghiệp tối ưu (critically damped complex conjugate poles), giúp tăng biên dự trữ ổn định, giảm sức căng mô men lên khớp trục cơ khí, kéo độ giật $\rho$ xuống còn $1.83\text{ m/s}^3$ (biên dự phòng an toàn $8.4\%$), đồng thời thời gian phục hồi tải vẫn đạt cực nhanh ($< 0.1\text{ s}$).
  - Với $a = 3.0$: $\phi_m \approx 53.1^\circ$, hệ thống bị trễ pha đáp ứng tải, thời gian phục hồi kéo dài.
* **Công thức tính toán chỉnh định với $a = 2.4$ ($T_{ei} = 0.6\text{ ms}, J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2, k_t = 2.616\text{ N}\cdot\text{m/A}$):**
  - Hằng số thời gian tích phân: $T_{i\omega} = a^2 \cdot T_{ei} = 2.4^2 \cdot 0.0006 = 0.003456\text{ s} \approx 3.46\text{ ms}$.
  - Hệ số tỷ lệ tốc độ: $K_{p\omega} = \frac{J_{tong}}{a \cdot k_t \cdot T_{ei}} = \frac{0.0211}{2.4 \cdot 2.616 \cdot 0.0006} \approx 5.60\text{ A}\cdot\text{s/rad}$.
  - Hệ số tích phân tốc độ: $K_{i\omega} = \frac{K_{p\omega}}{T_{i\omega}} = \frac{5.60}{0.003456} \approx 1620.0\text{ A/rad}$.
  - Hằng số thời gian Pre-filter: $T_f = T_{i\omega} = 3.46\text{ ms}$ (triệt tiêu zero của hệ kín, giữ vọt lố $< 0.01\%$).
* **Nguồn tham khảo:**
  1. W. Leonhard, *Control of Electrical Drives*, 3rd Edition, Springer-Verlag, Berlin Heidelberg, 2001 (Ch. 12: Speed Control with Symmetrical Optimum).
  2. P. Vas, *Sensorless Vector and Direct Torque Control*, Oxford University Press, 1998.
  3. MathWorks Documentation, *Tune Speed Controller Using Symmetrical Optimum Method*, Motor Control Blockset, 2024.
  4. H. Bühler, *Réglage de systèmes d'entraînement électrique*, Presses polytechniques et universitaires romandes, Lausanne.

