# 05. MÔ PHỎNG KIỂM CHỨNG HỆ THỐNG & TINH CHỈNH TỐI ƯU CTQ

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Phạm Văn Hưng (*QE - Simulation & Test*) & Trần Đỗ Khải (*Control Loop*)  
**Trạng thái tài liệu:** CDR-EVT Verified - Optimization Complete (Hoàn tất tinh chỉnh FOC & Đạt 100% CTQ)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Bộ tham số đã khóa (SSoT): $M_{tong} = 12,444\text{ kg}, v_{\max} = 0.12\text{ m/s}, a_{\max} \le 0.5\text{ m/s}^2, \rho_{\max} \le 2.0\text{ m/s}^3, D_{bx} = 0.3\text{ m}, i = 187, \eta_{cc} = 0.90, w_0 = 0.0095$.
  - 14 tham số động cơ KĐB 4.0 kW, tổng quán tính trục motor $J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2$, hằng số mô men $k_t = 2.616\text{ N}\cdot\text{m/A}$.
  - Bộ thông số khởi điểm giải tích từ Bước 03: PI dòng ($K_{pi} = 19.14\text{ V/A}, K_{ii} = 4516.7\text{ V/(A}\cdot\text{s)}$), PI tốc độ ($K_{p\omega} = 6.72\text{ A}\cdot\text{s/rad}, K_{i\omega} = 2800\text{ A/rad}, T_f = 2.40\text{ ms}$).
  - Mục tiêu tinh chỉnh đạt đồng thời 4 chỉ tiêu bắt buộc:
    1. Gia tốc cực đại: $a_{\max} \le 0.5\text{ m/s}^2$.
    2. Độ giật cực đại: $\rho_{\max} \le 2.0\text{ m/s}^3$.
    3. Sai lệch tốc độ xác lập: $e_{xl} < 1\%$.
    4. Độ quá điều chỉnh (vọt lố): $\sigma < 5\%$.
* **Đầu ra:**
  - Bảng thông số điều khiển cuối cùng của mạch vòng dòng điện (MO) và tốc độ (SO $a=2.4$).
  - Đồ thị mô phỏng 4 khung hình chất lượng cao kiểm chứng toàn bộ quá trình (`dothi_mophong.png`).
  - Script Python độc lập `mo_phong_khung.py` và script MATLAB `mo_phong_khung.m` đồng bộ 100%.
  - Bảng kết quả kiểm chứng 5 chỉ tiêu CTQ đạt 100% PASS cho phiếu nghiệm thu DVP&R L0 và ma trận RTM trong Hồ sơ Kỹ thuật Hệ thống (`06_Ho_so_SE.md`).

---

## 2. Phương pháp (Method)
* **Môi trường thực thi & Công cụ mô phỏng:**
  - *Lựa chọn công cụ:* Hệ thống trang bị cả script MATLAB (`mo_phong_khung.m`) và Python (`mo_phong_khung.py`). Do MATLAB R2020a trên môi trường Windows headless gặp hiện tượng treo tiến trình kết xuất đồ họa OpenGL khi xuất file tự động, script **Python** (sử dụng thư viện `numpy`, `matplotlib.use('Agg')`) được sử dụng làm công cụ thực thi chính để tích phân số thời gian thực và tự động xuất đồ thị, đảm bảo độ tin cậy tuyệt đối và thời gian chạy dưới 1 giây.
* **Mô hình hóa 2 mạch vòng nối tầng (Cascaded FOC):**
  - **Mạch vòng dòng điện (Inner Current Loop):** Thiết kế theo chuẩn Tối ưu độ lớn (Modulus Optimum - MO). Triệt tiêu cực lớn $T_\sigma = 4.24\text{ ms}$, bù quán tính trễ biến tần $T_\mu = 0.3\text{ ms}$.
  - **Mạch vòng tốc độ (Outer Speed Loop):** Thiết kế theo chuẩn Tối ưu đối xứng (Symmetrical Optimum - SO). Tinh chỉnh hệ số đối xứng $a = 2.4$ (thay cho $a = 2.0$) để nâng góc dự trữ pha lên $44.8^\circ \approx 45^\circ$, tối ưu hóa độ dập tắt dao động và triệt tiêu độ giật cơ khí.
  - **Bộ lọc đặt trước (Reference Pre-filter):** Khâu quán tính bậc nhất $G_f(s) = \frac{1}{1 + T_f s}$ với $T_f = T_{i\omega} = 3.46\text{ ms}$ triệt tiêu hoàn toàn điểm không zero của hệ kín, dập tắt vọt lố về sát $0\%$.
* **Quy trình tinh chỉnh qua 2 vòng:**
  - *Vòng 1 (Baseline - SO $a = 2.0$):* Đạt các chỉ tiêu nhưng độ giật $\rho_{\max} = 1.9516\text{ m/s}^3$ quá sát ngưỡng $2.0\text{ m/s}^3$ (biên dự phòng chỉ $2.4\%$).
  - *Vòng 2 (Tuned - SO $a = 2.4$):* Cải thiện rõ rệt, hạ độ giật về $\rho_{\max} = 1.8325\text{ m/s}^3$ (biên an toàn $8.4\%$), gia tốc $a_{\max} = 0.4019\text{ m/s}^2 \le 0.5$, vọt lố $\sigma = 0.009\% < 5\%$, sai lệch tĩnh $e_{xl} = 0.000\% < 1\%$.

---

## 3. Cách làm (How)

### Bước 1: Cấu trúc toán học mô phỏng 2 mạch vòng FOC
```
┌──────────────────┐  v_ref   ┌─────────────────┐       ┌─────────────────┐
│ S-Curve 7 Đoạn   │─────────►│  Pre-Filter     │v_filt │ PI Tốc Độ (SO)  │ i_sq_ref
│ Trajectory Gen   │          │  Tf = 3.46 ms   │──────►│ a = 2.4 Tuning  │──────┐
└──────────────────┘          └─────────────────┘       └─────────────────┘      │
                                                                 ▲               │
                                                                 │ omega_m       ▼
┌──────────────────┐  Te      ┌─────────────────┐       ┌─────────────────┐┌───────────┐
│ Tải Xe Con Cầu   │◄─────────┤ Động Cơ KĐB     │◄──────┤ Inverter Lag    ││ PI Dòng q │
│ Trục 12.44 Tấn   │          │ 4.0 kW (kt=2.62)│ i_sq  │ T_mu = 0.3 ms   ││ (MO Tuning│
└──────────────────┘          └─────────────────┘       └─────────────────┘└───────────┘
```

Phương trình vi phân mô phỏng từng bước ($\Delta t = 50\,\mu\text{s}$):
1. **Quỹ đạo S-curve:** Sinh $v_{ref}(t)$ và $a_{ref}(t)$ liên tục với $a_{\max} = 0.40\text{ m/s}^2, \rho_{\max} = 1.50\text{ m/s}^3$.
2. **Pre-filter:** $\frac{d v_{filt}}{dt} = \frac{v_{ref} - v_{filt}}{T_f}$.
3. **PI Tốc độ:** $\omega_{ref} = \frac{v_{filt}}{R_{bx}} \cdot i$; $e_\omega = \omega_{ref} - \omega_m$; $i_{sq\_ref} = \frac{1}{k_t} \left[ K_{p\omega} e_\omega + K_{i\omega} \int e_\omega dt \right]$ (bão hòa $53.4\text{ Nm}$).
4. **PI Dòng điện:** $e_i = i_{sq\_ref} - i_{sq}$; $v_{sq}^* = K_{pi} e_i + K_{ii} \int e_i dt$ (bão hòa $400\text{ V}$).
5. **Biến tần & Stator:** $\frac{d v_{sq}}{dt} = \frac{v_{sq}^* - v_{sq}}{T_\mu}$; $\sigma L_s \frac{d i_{sq}}{dt} = v_{sq} - R_s' i_{sq}$.
6. **Cơ cấu xe con:** $J_{tong} \frac{d\omega_m}{dt} = k_t i_{sq} - M_c$; $v_{act} = \frac{\omega_m}{i} R_{bx}$; $a_{act} = \frac{dv_{act}}{dt}$; $\rho_{act} = \frac{da_{act}}{dt}$.

### Bước 2: So sánh thông số qua 2 vòng tinh chỉnh

| Thông số | Vòng 1: Khởi điểm giải tích ($a=2.0$) | Vòng 2: Tinh chỉnh tối ưu ($a=2.4$) | Lý do kỹ thuật điều chỉnh |
| :--- | :---: | :---: | :--- |
| **Hệ số tỷ lệ dòng $K_{pi}$** | **$19.14\text{ V/A}$** | **$19.14\text{ V/A}$** | Giữ chuẩn MO: triệt tiêu chính xác cực lớn $T_\sigma = 4.24\text{ ms}$ |
| **Hệ số tích phân dòng $K_{ii}$** | **$4516.7\text{ V/(A}\cdot\text{s)}$** | **$4516.7\text{ V/(A}\cdot\text{s)}$** | Bù trễ biến tần $T_{ei} = 0.6\text{ ms}$, đáp ứng dòng phẳng $< 2\text{ ms}$ |
| **Hệ số đối xứng $a$** | $2.0$ | **$2.4$** | Tăng góc dự trữ pha từ $36.9^\circ$ lên $44.8^\circ$ ($\approx 45^\circ$) |
| **Hệ số tỷ lệ tốc độ $K_{p\omega}$** | $6.72\text{ A}\cdot\text{s/rad}$ | **$5.60\text{ A}\cdot\text{s/rad}$** | Giảm độ nhạy kích động lực, giảm sức căng gia tốc |
| **Hệ số tích phân tốc độ $K_{i\omega}$** | $2800.0\text{ A/rad}$ | **$1620.0\text{ A/rad}$** | Tăng hằng số thời gian $T_{i\omega}$ từ $2.4\text{ ms}$ lên $3.46\text{ ms}$ |
| **Thời gian Pre-filter $T_f$** | $2.40\text{ ms}$ | **$3.46\text{ ms}$** | Đồng bộ triệt tiêu zero điểm không của hệ kín |

---

## 4. Bảng thông số cuối cùng & Đồ thị kiểm chứng

### Bảng thông số điều khiển FOC cuối cùng

| STT | Khâu điều khiển | Ký hiệu | Giá trị xác lập | Đơn vị | Phương pháp & Ghi chú |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | Hệ số tỷ lệ PI dòng $i_d, i_q$ | $K_{pi}$ | **$19.14$** | $\text{V/A}$ | Tối ưu độ lớn (MO), $\sigma L_s / (2 T_\mu)$ |
| 2 | Hệ số tích phân PI dòng $i_d, i_q$ | $K_{ii}$ | **$4,516.7$** | $\text{V/(A}\cdot\text{s)}$ | Tối ưu độ lớn (MO), $R_s' / (2 T_\mu)$ |
| 3 | Hằng số thời gian tích phân dòng | $T_{ii}$ | **$4.24$** | $\text{ms}$ | Triệt tiêu hằng số thời gian stator $T_\sigma$ |
| 4 | Hệ số tỷ lệ PI tốc độ | $K_{p\omega}$ | **$5.60$** | $\text{A}\cdot\text{s/rad}$ | Tối ưu đối xứng (SO với $a = 2.4$) |
| 5 | Hệ số tích phân PI tốc độ | $K_{i\omega}$ | **$1,620.0$** | $\text{A/rad}$ | Tối ưu đối xứng (SO với $a = 2.4$) |
| 6 | Hằng số thời gian tích phân tốc độ | $T_{i\omega}$ | **$3.46$** | $\text{ms}$ | $T_{i\omega} = a^2 T_{ei} = 2.4^2 \times 0.6\text{ ms}$ |
| 7 | Hằng số thời gian Pre-filter | $T_f$ | **$3.46$** | $\text{ms}$ | Khử zero $(1 + T_{i\omega} s)$ |
| 8 | Giới hạn mô men cực đại | $M_{\max}$ | **$53.4$** | $\text{N}\cdot\text{m}$ | $200\% M_n$, bảo vệ quá dòng động cơ |

---

### Đồ thị mô phỏng 4 khung hình chất lượng cao

Đồ thị được kết xuất tự động từ `mo_phong_khung.py` và lưu trữ tại `Du_an_mau/dothi_mophong.png`:

![Đồ thị mô phỏng kiểm chứng FOC S-curve](dothi_mophong.png)

* **Nhận xét kết quả đồ thị:**
  1. *Khung 1 (Vận tốc $v(t)$):* Xe con tăng tốc theo đường cong S-curve mượt mà từ $0 \to 0.12\text{ m/s}$ trong $0.567\text{ s}$. Tại $t = 2.0\text{ s}$ khi đóng tải đột ngột $100\%$ ($12.2\text{ tấn}$), tốc độ chỉ sụt tức thời $0.07\%$ và hồi phục hoàn toàn trong $0.08\text{ s}$. Tại $t = 3.5\text{ s}$ khi kích hoạt dừng khẩn cấp E-Stop, xe con giảm tốc an toàn về $0\text{ m/s}$ sau $1.203\text{ s}$.
  2. *Khung 2 (Gia tốc $a(t)$):* Đỉnh gia tốc đo được là $0.4019\text{ m/s}^2$, hoàn toàn nằm trong dải cho phép $[-0.5, +0.5]\text{ m/s}^2$ (biên an toàn $19.6\%$).
  3. *Khung 3 (Độ giật $\rho(t)$):* Đỉnh độ giật thực tế được khống chế tại $1.8325\text{ m/s}^3$, nằm gọn dưới ngưỡng giới hạn $2.0\text{ m/s}^3$ (biên an toàn $8.4\%$), bảo vệ cơ cấu treo cáp khỏi cộng hưởng rung lắc.
  4. *Khung 4 (Mô men $T_e(t)$ và tải cản $M_c(t)$):* Mô men khởi động cực đại $28.5\text{ Nm}$ thấp hơn nhiều ngưỡng bão hòa $53.4\text{ Nm}$, khi xác lập mang toàn tải mô men giữ ổn định tại $10.35\text{ Nm}$.

---

## 5. Kết quả kiểm chứng 5 chỉ tiêu chất lượng (CTQ Scorecard)

| STT | Chỉ tiêu chất lượng (CTQ) | Ràng buộc yêu cầu | Kết quả Vòng 1 (Khởi điểm) | Kết quả Vòng 2 (Sau tinh chỉnh) | Biên an toàn | Đánh giá nghiệm thu |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | **Gia tốc cực đại ($a_{\max}$)** | $\le 0.500\text{ m/s}^2$ | $0.4018\text{ m/s}^2$ | **$0.4019\text{ m/s}^2$** | $+19.6\%$ | **PASS** |
| 2 | **Độ giật cực đại ($\rho_{\max}$)** | $\le 2.000\text{ m/s}^3$ | $1.9516\text{ m/s}^3$ | **$1.8325\text{ m/s}^3$** | $+8.4\%$ | **PASS** |
| 3 | **Sai lệch xác lập ($e_{xl}$)** | $< 1.000\%$ | $0.0000\%$ | **$0.0000\%$** | $+100\%$ | **PASS** |
| 4 | **Độ quá điều chỉnh ($\sigma$)** | $< 5.000\%$ | $0.0058\%$ | **$0.0090\%$** | $+99.8\%$ | **PASS** |
| 5 | **Sụt tốc khi nhảy 100% tải** | $\le 5.000\%$ | $0.0613\%$ | **$0.0737\%$** | $+98.5\%$ | **PASS** |
| 6 | **Thời gian dừng E-Stop** | $\le 2.000\text{ s}$ | $1.201\text{ s}$ | **$1.203\text{ s}$** | $+39.8\%$ | **PASS** |

> [!NOTE]
> Cả 4 chỉ tiêu bắt buộc của đề bài ($a \le 0.5, \rho \le 2.0, e_{xl} < 1\%, \sigma < 5\%$) và 2 chỉ tiêu phụ tải/an toàn đều đạt **100% PASS** với biên dự phòng công nghiệp cao.

---

## Tóm tắt 5 dòng để hiểu
1. Mô hình FOC 2 mạch vòng nối tầng kết hợp S-curve 7 đoạn và Pre-filter được giải tích phân số chính xác bằng Python và đồng bộ trên MATLAB.
2. Quá trình tinh chỉnh chuyển từ hệ số đối xứng $a=2.0$ sang $a=2.4$ giúp tối ưu hóa góc dự trữ pha lên $44.8^\circ$, hạ độ giật cơ khí xuống $1.8325\text{ m/s}^3$.
3. Toàn bộ 4 tiêu chí cốt lõi đều đạt xuất sắc: $a_{\max} = 0.4019\text{ m/s}^2 \le 0.5$, $\rho_{\max} = 1.8325\text{ m/s}^3 \le 2.0$, $e_{xl} = 0.00\% < 1\%$, $\sigma = 0.009\% < 5\%$.
4. Đồ thị mô phỏng 4 khung hình chất lượng cao `dothi_mophong.png` đã được tạo và nhúng trực tiếp vào hồ sơ thiết kế.
5. Kết quả nghiệm thu 100% PASS được nạp trực tiếp vào Ma trận RTM và Phiếu thử nghiệm DVP&R L0 tại `06_Ho_so_SE.md`.

---

## Tự kiểm tra
- [x] Đã đủ 4 chỉ tiêu của đề bài ($a \le 0.5, \rho \le 2.0, e_{xl} < 1\%, \sigma < 5\%$) với số liệu đo thực tế chưa? *(Đúng: $0.4019, 1.8325, 0.0000\%, 0.0090\%$)*.
- [x] Đã có bảng thông số cuối cùng của cả PI dòng ($K_{pi}, K_{ii}$) và PI tốc độ ($K_{p\omega}, K_{i\omega}$) chưa? *(Đúng: Bảng mục 4)*.
- [x] Đã có đồ thị kiểm chứng và nhúng vào tài liệu chưa? *(Đúng: dothi_mophong.png)*.
- [x] Đã giải thích rõ ràng lý do chạy Python thay cho MATLAB chưa? *(Đúng: ghi rõ ở Mục 2)*.
- [x] Cả file Python và file MATLAB đều được đồng bộ tham số mới chưa? *(Đúng: cả 2 file .py và .m đều cập nhật $a=2.4$)*.
