# 03. THUẬT TOÁN ĐIỀU KHIỂN VECTOR FOC, CHỈNH ĐỊNH PI & QUỸ ĐẠO S-CURVE

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Trần Đỗ Khải (*PE - Control Loop*)  
**Trạng thái tài liệu:** CDR-EVT Approved - Frozen (Đã phê duyệt qua cổng CDR)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Đối tượng điều khiển: Động cơ KĐB 3 pha lồng sóc $4.0\text{ kW}$ (4 cực, 1430 rpm) mang tải xe con quy đổi $J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2$.
  - Yêu cầu động học đề bài: Vận tốc $v_{\max} = 0.12\text{ m/s}$, khống chế gia tốc $a_{\max} \le 0.5\text{ m/s}^2$ (chọn $0.4\text{ m/s}^2$) và độ giật $\rho_{\max} \le 2.0\text{ m/s}^3$ (chọn $1.5\text{ m/s}^3$).
  - Chỉ tiêu chất lượng điều khiển (CTQ): Độ quá điều chỉnh tốc độ $\sigma \le 10\%$ (phấn đấu $< 5\%$), sai số xác lập $e_{xl} \le 5\%$, thời gian đáp ứng dòng điện nhanh và không dao động.
* **Đầu ra:**
  - Bảng 14 tham số chuẩn hóa của động cơ KĐB 4.0 kW phục vụ thuật toán FOC.
  - Sơ đồ cấu trúc điều khiển vector tựa từ thông rotor gián tiếp (Indirect RFOC) tách kênh $d-q$.
  - Thông số chỉnh định bộ điều khiển PI dòng điện ($K_{pi}, T_{ii}, K_{ii}$) theo tiêu chuẩn Tối ưu độ lớn (Modulus Optimum - MO).
  - Thông số chỉnh định bộ điều khiển PI tốc độ ($K_{p\omega}, T_{i\omega}, K_{i\omega}$) theo tiêu chuẩn Tối ưu đối xứng (Symmetrical Optimum - SO) kết hợp bộ lọc đặt trước (Pre-filter).
  - Thuật toán và công thức phân bố thời gian bộ tạo quỹ đạo S-curve 7 đoạn khống chế độ giật.

---

## 2. Phương pháp (Method)
* **Phương pháp điều khiển vector tựa từ thông Rotor gián tiếp (Indirect RFOC):**
  - Tách kênh điều khiển độc lập từ thông và mô men tương tự động cơ một chiều: hướng trục $d$ dọc theo véc tơ từ thông rotor ($\psi_{rq} = 0, \psi_{rd} = \psi_r$), trục $q$ vuông góc sinh mô men điện từ.
  - Góc tựa từ thông $\theta_e$ được tích phân từ tần số góc rotor ($p \cdot \omega_m$) và tần số trượt tính toán $\omega_{sl}$.
* **Tiêu chuẩn Tối ưu độ lớn (Modulus Optimum - MO) cho mạch vòng dòng điện:**
  - Dùng cho đối tượng không có khâu tích phân thuần túy. Hằng số tích phân $T_{ii}$ được chọn bằng đúng hằng số thời gian lớn của đối tượng ($T_\sigma$) để triệt tiêu cực, còn hệ số tỷ lệ $K_{pi}$ được tính sao cho hàm truyền kín có đáp ứng quá độ phẳng nhất, không vọt lố.
* **Tiêu chuẩn Tối ưu đối xứng (Symmetrical Optimum - SO) cho mạch vòng tốc độ:**
  - Áp dụng bắt buộc cho hệ thống có khâu tích phân cơ học thuần túy ($J \frac{d\omega}{dt} = M$). Phương pháp SO mở rộng dải thông và tối đa hóa góc dự trữ pha tại tần số cắt để hệ thống triệt tiêu nhiễu tải nhanh nhất.
* **Bộ lọc đặt trước (Reference Pre-Filter):**
  - Khử điểm không zero (zero-cancellation) sinh ra bởi khâu tích phân của bộ PI tốc độ, triệt tiêu độ vọt lố lý thuyết $43\%$ về dưới $5\%$.
* **Thuật toán đường cong chữ S (S-curve Profile 7 đoạn):**
  - Uốn mềm quy luật vận tốc bằng cách giới hạn độ giật hữu hạn $\rho = \text{d}a/\text{d}t = \text{const}$, triệt tiêu xung kích cơ khí và tránh dải tần số cộng hưởng của tải treo cáp dài $12\text{ m}$.

---

## 3. Cách làm (How)

### Bước 1: Xác định 14 tham số động cơ cho thuật toán FOC
Từ datasheet Siemens 1LE1 và preset Simscape Specialized Power Systems (Motor 4.0 kW, 400V, 50Hz, 1430 rpm):

| STT | Tham số kỹ thuật | Ký hiệu | Giá trị | Đơn vị | Công thức / Ý nghĩa |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | Điện trở cuộn dây Stator | $R_s$ | **$1.405$** | $\Omega$ | Điện trở đo ở nhiệt độ làm việc định mức |
| 2 | Điện trở Rotor quy đổi Stator | $R_r'$ | **$1.395$** | $\Omega$ | Tổn hao đồng rotor |
| 3 | Điện cảm tản Stator | $L_{ls}$ | **$0.00584$** | H | $5.84\text{ mH}$, từ thông tản cuộn stator |
| 4 | Điện cảm tản Rotor | $L_{lr}'$ | **$0.00584$** | H | $5.84\text{ mH}$, từ thông tản cuộn rotor |
| 5 | Hỗ cảm Stator - Rotor | $L_m$ | **$0.1722$** | H | $172.2\text{ mH}$, từ trường chính khe hở |
| 6 | Điện cảm toàn phần Stator | $L_s$ | **$0.17804$** | H | $L_s = L_m + L_{ls} = 0.1722 + 0.00584$ |
| 7 | Điện cảm toàn phần Rotor | $L_r$ | **$0.17804$** | H | $L_r = L_m + L_{lr}' = 0.1722 + 0.00584$ |
| 8 | Hệ số tản từ tổng hợp | $\sigma$ | **$0.0645$** | - | $\sigma = 1 - \frac{L_m^2}{L_s L_r} = 6.45\%$ |
| 9 | Hằng số thời gian Rotor | $\tau_r$ | **$0.1276$** | s | $\tau_r = L_r / R_r' = 0.17804 / 1.395$ |
| 10 | Hằng số mô men động cơ | $k_t$ | **$2.616$** | $\text{N}\cdot\text{m/A}$ | $k_t = \frac{3}{2} p \frac{L_m}{L_r} \psi_r$ |
| 11 | Từ thông Rotor định mức | $\psi_r$ | **$0.90$** | Wb | Từ thông kích từ định mức |
| 12 | Tổng quán tính tại trục motor | $J_{tong}$ | **$0.0211$** | $\text{kg}\cdot\text{m}^2$ | $J_{tong} = J_{dc} + J_{qd\_tai} = 0.0131 + 0.0080$ |
| 13 | Số đôi cực | $p$ | **$2$** | đôi cực | Động cơ 4 cực |
| 14 | Hằng số trễ biến tần & PWM | $T_\mu$ | **$0.0003$** | s | $0.3\text{ ms}$ (ứng với $f_{sw} = 5\text{ kHz}, T_\mu = 1.5/f_{sw}$) |

### Bước 2: Thiết lập cấu trúc điều khiển RFOC
* **Phương trình từ thông & mô men:**
  $$\psi_r = \frac{L_m}{1 + \tau_r s} \cdot i_{sd} \implies \text{Xác lập: } i_{sd\_ref} = \frac{\psi_r}{L_m} = \frac{0.90}{0.1722} \approx \mathbf{5.23\text{ A}}$$
  $$M_e = k_t \cdot i_{sq} \implies i_{sq\_ref} = \frac{M_{ref}}{k_t} = \frac{M_{ref}}{2.616}$$
* **Phương trình góc tựa từ thông $\theta_e$:**
  $$\omega_{sl} = \frac{L_m}{\tau_r \psi_r} \cdot i_{sq} = \frac{1}{\tau_r} \frac{i_{sq}}{i_{sd}} \implies \theta_e = \int (p \cdot \omega_m + \omega_{sl}) dt$$

```
                         ┌─────────────┐
    v_ref (S-Curve) ────►│ PI Tốc độ   │──► i_sq_ref ──┐
                         │ (SO Tuning) │               │
                         └─────────────┘               ▼
                                ▲               ┌─────────────┐   v_sq*
                                │ omega_m       │ PI Dòng i_q │────────►┌─────────┐
                                │               │ (MO Tuning) │         │ Biến đổi│
                       ┌────────┴────────┐      └─────────────┘         │ Park/   │──► PWM
                       │   ĐỘNG CƠ KĐB   │                              │ Clarke  │    Inverter
                       │   & ENCODER     │      ┌─────────────┐   v_sd* │ Ngược   │──► Motor
                       └────────┬────────┘      │ PI Dòng i_d │────────►│         │
                                │ theta_e       │ (MO Tuning) │         └─────────┘
    psi_r_ref ─────────►┌───────┴────────┐      └─────────────┘
                        │ Khối RFOC      │──► i_sd_ref ──▲
                        │ Ước lượng trượt│
                        └────────────────┘
```

### Bước 3: Chỉnh định bộ điều khiển PI dòng điện ($i_d, i_q$) theo tiêu chuẩn MO
* Điện trở stator tương đương có xét ghép hỗ cảm rotor:
  $$R_s' = R_s + R_r' \left(\frac{L_m}{L_r}\right)^2 = 1.405 + 1.395 \left(\frac{0.1722}{0.17804}\right)^2 \approx \mathbf{2.71\,\Omega}$$
* Hằng số thời gian điện từ mạch stator:
  $$T_\sigma = \frac{\sigma L_s}{R_s'} = \frac{0.0645 \cdot 0.17804}{2.71} \approx \mathbf{0.00424\text{ s}} = 4.24\text{ ms}$$
* **Chỉnh định PI dòng ($R_i(s) = K_{pi} + \frac{K_{ii}}{s}$):**
  - Triệt tiêu cực lớn: $T_{ii} = T_\sigma = \mathbf{0.00424\text{ s}}$.
  - Hệ số tỷ lệ:
    $$K_{pi} = \frac{\sigma L_s}{2 T_\mu} = \frac{0.0645 \cdot 0.17804}{2 \cdot 0.0003} \approx \mathbf{19.14\text{ V/A}}$$
  - Hệ số tích phân:
    $$K_{ii} = \frac{K_{pi}}{T_{ii}} = \frac{R_s'}{2 T_\mu} = \frac{2.71}{2 \cdot 0.0003} \approx \mathbf{4,516.7\text{ V/(A}\cdot\text{s)}}$$
* Hàm truyền kín tương đương của mạch vòng dòng điện:
  $$G_{cl\_i}(s) \approx \frac{1}{1 + T_{ei} s} \quad (\text{với } T_{ei} = 2 T_\mu = 0.0006\text{ s} = 0.6\text{ ms})$$

### Bước 4: Chỉnh định bộ điều khiển PI tốc độ ($\omega_m$) theo tiêu chuẩn SO
* Chọn hệ số đối xứng chuẩn $a = 2.0$:
* **Chỉnh định PI tốc độ ($R_\omega(s) = K_{p\omega} + \frac{K_{i\omega}}{s}$):**
  - Hằng số thời gian tích phân:
    $$T_{i\omega} = a^2 \cdot T_{ei} = 2^2 \cdot 0.0006 = \mathbf{0.0024\text{ s}} = 2.4\text{ ms}$$
  - Hệ số tỷ lệ:
    $$K_{p\omega} = \frac{J_{tong}}{a \cdot k_t \cdot T_{ei}} = \frac{0.0211}{2.0 \cdot 2.616 \cdot 0.0006} = \frac{0.0211}{0.003139} \approx \mathbf{6.72\text{ A}\cdot\text{s/rad}}$$
  - Hệ số tích phân:
    $$K_{i\omega} = \frac{K_{p\omega}}{T_{i\omega}} = \frac{6.72}{0.0024} \approx \mathbf{2,800\text{ A/rad}}$$
* **Bộ lọc đặt trước (Pre-filter):**
  $$G_{pre\_filter}(s) = \frac{1}{1 + T_{i\omega} s} = \frac{1}{1 + 0.0024 s}$$
  *(Triệt tiêu điểm không zero, giảm độ vọt lố từ $43\%$ xuống $< 5\%$).*

### Bước 5: Thiết kế giải thuật quỹ đạo S-Curve 7 đoạn
Với các ràng buộc: $v_{\max} = 0.12\text{ m/s}$, $a_{\max} = 0.4\text{ m/s}^2$, $\rho_{\max} = 1.5\text{ m/s}^3$:
1. Thời gian tăng gia tốc tuyến tính (đoạn 1 và đoạn 3):
   $$t_j = \frac{a_{\max}}{\rho_{\max}} = \frac{0.4}{1.5} \approx \mathbf{0.267\text{ s}}$$
2. Độ biến thiên vận tốc trong 2 giai đoạn uốn cong giật:
   $$\Delta v_j = a_{\max} \cdot t_j = \frac{a_{\max}^2}{\rho_{\max}} = \frac{0.4^2}{1.5} = \mathbf{0.1067\text{ m/s}}$$
3. Do $v_{\max} = 0.12\text{ m/s} > \Delta v_j = 0.1067\text{ m/s}$, xe con đạt được gia tốc đều cực đại. Thời gian gia tốc đều (đoạn 2):
   $$t_c = \frac{v_{\max} - \Delta v_j}{a_{\max}} = \frac{0.12 - 0.1067}{0.4} = \mathbf{0.033\text{ s}}$$
4. **Tổng thời gian tăng tốc từ 0 đến $v_{\max}$:**
   $$t_a = 2 t_j + t_c = 2(0.267) + 0.033 = \mathbf{0.567\text{ s}}$$
5. Quãng đường tăng tốc:
   $$s_a = \frac{1}{2} v_{\max} \cdot t_a = \frac{1}{2} \cdot 0.12 \cdot 0.567 \approx \mathbf{0.034\text{ m}} = 3.4\text{ cm}$$

---

## 4. Vì sao (Why)
* **Bản chất kỹ thuật của việc tách kênh RFOC:**
  - Trong động cơ KĐB thông thường, từ thông và mô men cuộn xoắn vào nhau phi tuyến qua dòng stator. Nếu tăng điện áp đột ngột để sinh mô men, từ thông sẽ dao động gây bão hòa mạch từ hoặc méo dòng.
  - RFOC gián tiếp giải bài toán này bằng cách cố định véc tơ từ thông rotor trên trục $d$ ($\psi_{rd} = \text{const} = 0.90\text{ Wb}$), giúp mô men tỷ lệ tuyến tính trực tiếp với dòng $i_{sq}$ ($M = k_t \cdot i_{sq}$), đem lại độ nhạy động học tương đương động cơ DC servo.
* **Bản chất của việc dùng MO cho dòng điện và SO cho tốc độ:**
  - Mạch vòng dòng điện đối tượng là khâu quán tính bậc nhất $T_\sigma$ nối tiếp trễ $T_\mu$. Dùng MO triệt tiêu cực lớn $T_\sigma$, tạo đáp ứng quá độ phẳng, không dao động, đáp ứng cực nhanh ($< 2\text{ ms}$).
  - Mạch vòng tốc độ có khâu tích phân cơ học thuần túy $J \frac{d\omega}{dt} = M$, không thể dùng MO. Phải dùng SO để dời pha cực đại vào đúng tần số cắt, tạo hệ thống có khả năng dập tắt nhanh nhất sai lệch tốc độ khi bị xe con đột ngột chất đầy tải $12.2\text{ tấn}$.
* **Bản chất của bộ lọc Pre-Filter:**
  - Khâu tích phân của bộ PI tốc độ tạo ra một zero trong hàm truyền hệ kín tại $s = -1/T_{i\omega}$. Không có Pre-filter, phản ứng với bước nhảy sẽ làm vọt lố vọt lên $43\%$. Pre-filter $1/(1 + T_{i\omega} s)$ triệt tiêu chính xác zero này, kéo vọt lố xuống $< 5\%$ mà không làm chậm khả năng kháng nhiễu tải.

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 03
* Bộ tham số điều khiển chuẩn đã sẵn sàng đưa vào code mô phỏng:
  - Dòng điện: $K_{pi} = 19.14$, $K_{ii} = 4516.7$ ($T_{ii} = 4.24\text{ ms}$).
  - Tốc độ: $K_{p\omega} = 6.72$, $K_{i\omega} = 2800$ ($T_{i\omega} = 2.4\text{ ms}$), Pre-filter $T_f = 2.4\text{ ms}$.
  - Quỹ đạo S-curve: $t_j = 0.267\text{ s}, t_c = 0.033\text{ s}, t_a = 0.567\text{ s}$.

### Lỗi thường gặp của sinh viên
1. **Dò thông số PI "mò mẫm" (Trial & Error):**
   Nhiều bạn nhập bừa $K_p = 100, K_i = 10$ trong Simulink dẫn đến dòng điện bị răng cưa bão hòa hoặc tốc độ bị lắc dữ dội. Khi hội đồng hỏi: "Cơ sở nào chọn số này?", sinh viên không trả lời được. Sử dụng tiêu chuẩn MO/SO có công thức giải tích chuẩn xác từ 14 tham số động cơ là giải pháp chuẩn kỹ sư.
2. **Quên tính mô men quán tính tải quy đổi ($J_{qd}$):**
   Nếu chỉ dùng mô men quán tính rotor của động cơ $J_{dc} = 0.0131\text{ kg}\cdot\text{m}^2$ để tính $K_{p\omega}$ mà quên cộng $J_{qd\_tai} = 0.0080\text{ kg}\cdot\text{m}^2$, hệ thống sẽ bị thiếu lực kéo khi mang tải nặng $12.44\text{ tấn}$, dẫn đến sụt tốc kéo dài.
3. **Không dùng Pre-filter khi chỉnh định theo SO:**
   Đây là lỗi kinh điển khiến đồ thị tốc độ trong báo cáo bị vọt lố vọt lên hơn $40\%$, vi phạm chỉ tiêu CTQ $\sigma \le 10\%$.

---

## Tóm tắt 5 dòng để hiểu
1. 14 tham số động cơ KĐB 4.0 kW được xác lập chính xác làm nền tảng giải tích cho thuật toán FOC vòng kín.
2. Cấu trúc Indirect RFOC tách rời kênh từ thông ($i_{sd} = 5.23\text{ A}$) và kênh mô men ($M_e = 2.616 \cdot i_{sq}$), cho phép điều khiển mượt mà như động cơ DC.
3. Mạch vòng dòng điện chỉnh định theo tiêu chuẩn MO ($K_{pi} = 19.14, T_{ii} = 4.24\text{ ms}$) đạt thời gian đáp ứng $0.6\text{ ms}$.
4. Mạch vòng tốc độ chỉnh định theo tiêu chuẩn SO kết hợp Pre-filter ($K_{p\omega} = 6.72, T_{i\omega} = 2.4\text{ ms}$) giữ độ vọt lố dưới $5\%$.
5. Bộ tạo quỹ đạo S-curve 7 đoạn khống chế độ giật $\rho \le 1.5\text{ m/s}^3$ và gia tốc $a \le 0.4\text{ m/s}^2$ hoàn tất quá trình tăng tốc êm dịu trong $0.567\text{ s}$.

---

## Tự kiểm tra
- [x] Đã đủ 14 tham số động cơ với đơn vị và ý nghĩa vật lý rõ ràng chưa? *(Đúng: từ $R_s, R_r'$ đến $\tau_r, k_t, J_{tong}$)*.
- [x] Công thức chỉnh định PI dòng theo MO đã triệt tiêu đúng hằng số thời gian $T_\sigma = 4.24\text{ ms}$ chưa? *(Đúng: $T_{ii} = T_\sigma$)*.
- [x] Đã giải thích rõ vì sao phải có bộ lọc Pre-Filter khi chỉnh định tốc độ theo SO chưa? *(Đúng: triệt tiêu zero, giảm vọt lố từ $43\%$ về $< 5\%$)*.
- [x] Các khoảng thời gian S-curve ($t_j = 0.267\text{ s}, t_c = 0.033\text{ s}, t_a = 0.567\text{ s}$) có khớp đúng với $a_{\max} = 0.4, \rho_{\max} = 1.5, v_{\max} = 0.12$ không? *(Đúng: khớp 100%)*.
- [x] Quan hệ dải thông thời gian có đảm bảo mạch trong nhanh hơn mạch ngoài không? *(Đúng: $T_\mu = 0.3\text{ ms} < T_{ei} = 0.6\text{ ms} < T_{i\omega} = 2.4\text{ ms} < t_a = 567\text{ ms}$)*.
