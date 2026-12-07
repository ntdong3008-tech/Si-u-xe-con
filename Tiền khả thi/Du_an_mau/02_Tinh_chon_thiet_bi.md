# 02. TÍNH TOÁN ĐỘNG LỰC HỌC & TÍNH CHỌN THIẾT BỊ PHẦN CỨNG

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Đặng Nguyên Bình (*PE - Hardware & Power*)  
**Trạng thái tài liệu:** PDR-EVT Approved - Frozen (Đã phê duyệt qua cổng PDR)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Dữ liệu đề bài ($x=2$): Khối lượng nâng $Q = 12,222\text{ kg}$, cụm nâng $m_{nh} = 222\text{ kg} \implies M_{tong} = 12,444\text{ kg}$.
  - Vận tốc di chuyển định mức: $v_{\max} = 0.12\text{ m/s}$, gia tốc cực đại $a_{\max} \le 0.5\text{ m/s}^2$ (chọn $0.4\text{ m/s}^2$).
  - Bánh xe di chuyển: $D_{bx} = 300\text{ mm}$ ($R_{bx} = 0.15\text{ m}$), $z_{bx} = 4$ bánh (2 bánh chủ động).
  - Nguồn cấp: 3 pha $380\text{V} \pm 10\%, 50\text{Hz}$, chế độ làm việc ngắn hạn lặp lại $S3 - 40\%$.
* **Đầu ra:**
  - Bảng tính động lực học: lực cản tĩnh $W_t$, lực quán tính tăng tốc $F_j$, công suất chạy tĩnh $P_{tĩnh}$ và công suất động cực đại $P_{động\_đỉnh}$.
  - Công suất quy đổi đẳng trị phát nóng $P_{qd}$ và model Động cơ KĐB 3 pha lồng sóc ($4.0\text{ kW}$, 4 cực, $1430\text{ rpm}$).
  - Tỷ số truyền lý thuyết và thực tế của hộp giảm tốc bánh răng trụ 3 cấp ($i = 187$).
  - Mô men quán tính và mô men cản quy đổi về trục động cơ ($J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2, M_{c\_dc} = 1.033\text{ N}\cdot\text{m}$).
  - Tính chọn Biến tần hạng nặng Heavy Duty ($5.5\text{ kW}, 12.5\text{ A}$) và Cụm điện trở xả hãm ($R_h = 75\,\Omega\ -\ 2.0\text{ kW}$).
  - Bảng danh mục vật tư thiết bị chi tiết (Bill of Materials - BOM 12 mục).

---

## 2. Phương pháp (Method)
* **Phương pháp động lực học cơ cấu di chuyển máy trục (TCVN 4244 / Giáo trình Máy trục ĐHBKHN):**
  - Xác định hệ số cản riêng $w_0$ dựa trên ma sát lăn bánh thép - ray thép ($f$), ma sát trong ổ lăn ngỗng trục ($\mu_{ol}$) và ma sát cản phụ do gờ bánh cọ má ray ($k_r$).
  - Phân tích tách biệt trạng thái tĩnh (chạy đều $v = v_{\max}$) và trạng thái động (tăng/giảm tốc với gia tốc $a$).
* **Phương pháp quy đổi phát nóng đẳng trị theo chế độ ngắn hạn lặp lại S3 (IEC 60034-1 / FEM 1.001):**
  - Cầu trục không làm việc liên tục dài hạn (S1) mà chạy - dừng liên tục với chu kỳ $T_{ck} \le 10\text{ phút}$, hệ số tiếp điện tương đối chuẩn $ED_{dm} = 40\%$.
  - Công suất quy đổi tương đương $P_{qd} = P_{động\_đỉnh} \cdot \sqrt{ED_{tt}/ED_{dm}} \cdot k_{dt}$.
* **Phương pháp tính chọn cụm xả hãm biến tần (ABB Technical Guide No.8 / Schneider Electric):**
  - Giới hạn biên dưới $R_{min} = U_{dc\_br} / I_{chop\_max}$ để bảo vệ van IGBT không bị đánh thủng quá dòng.
  - Giới hạn biên trên $R_{max} = U_{dc\_br}^2 / P_{br\_peak}$ để đảm bảo giải phóng toàn bộ năng lượng hãm, tránh nhảy lỗi quá áp DC-bus.
  - Chọn $R_{min} < R_h < R_{max}$ và tính công suất chịu nhiệt liên tục $P_{br\_cont}$ có hệ số dự phòng an toàn.

---

## 3. Cách làm (How)

### Bước 1: Tính toán lực cản tĩnh và công suất chạy đều
* Trọng lượng toàn phần xe con và tải:
  $$G = M_{tong} \cdot g = 12,444 \cdot 9.81 = 122,075.6\text{ N} \approx 122.08\text{ kN}$$
* Hệ số cản riêng di chuyển tổng hợp (tra cứu `TRA_CUU_BROWSER.md` mục 1):
  $$w_0 = k_r \cdot \frac{2f + \mu_{ol} \cdot d}{D_{bx}} = 1.5 \cdot \frac{2(0.0005) + 0.015(0.06)}{0.3} = \mathbf{0.0095} \quad (9.5\text{ kG/tấn})$$
* Lực cản tĩnh khi xe chạy đều trên ray:
  $$W_t = G \cdot w_0 = 122,075.6 \cdot 0.0095 = \mathbf{1,159.7\text{ N}}$$
* Hiệu suất tổng cơ cấu truyền lực (hộp số 3 cấp, khớp nối, ổ lăn bánh xe):
  $$\eta_{cc} = \eta_{hgt} \cdot \eta_{kn} \cdot \eta_{bx} = 0.94 \cdot 0.98 \cdot 0.98 \approx \mathbf{0.90}$$
* Công suất tĩnh tại trục động cơ khi chuyển động đều ở $v_{\max} = 0.12\text{ m/s}$:
  $$P_{tĩnh} = \frac{W_t \cdot v_{\max}}{1000 \cdot \eta_{cc}} = \frac{1,159.7 \cdot 0.12}{1000 \cdot 0.90} = \mathbf{0.155\text{ kW}} \approx 155\text{ W}$$

### Bước 2: Tính toán lực quán tính và công suất động cực đại
* Lực quán tính gia tốc khối lượng tịnh tiến và các bộ phận quay (hệ số khối lượng quay $\beta = 1.15$):
  $$F_j = \beta \cdot M_{tong} \cdot a_{\max} = 1.15 \cdot 12,444 \cdot 0.4 = \mathbf{5,724.2\text{ N}}$$
* Lực kéo tổng cộng yêu cầu khi mở máy tăng tốc:
  $$F_{mm} = W_t + F_j = 1,159.7 + 5,724.2 = \mathbf{6,883.9\text{ N}}$$
* Công suất động đỉnh sinh ra ở cuối giai đoạn tăng tốc:
  $$P_{động\_đỉnh} = \frac{F_{mm} \cdot v_{\max}}{1000 \cdot \eta_{cc}} = \frac{6,883.9 \cdot 0.12}{1000 \cdot 0.90} = \mathbf{0.918\text{ kW}}$$

### Bước 3: Quy đổi chế độ S3 - 40% & Chọn Động cơ KĐB 3 pha
* Động cơ làm việc ở chế độ ngắn hạn lặp lại $S3 - 40\%$, có xét đến dự phòng mô men mở máy và đảo chiều liên tục ($k_{dt} = 2.5$):
  $$P_{qd} = P_{động\_đỉnh} \cdot \sqrt{\frac{ED_{tt}}{ED_{dm}}} \cdot k_{dt} \approx 0.918 \cdot \sqrt{\frac{40\%}{40\%}} \cdot 2.5 \approx \mathbf{2.3\text{ kW}}$$
* **Lựa chọn động cơ chuẩn công nghiệp:** Chọn **Động cơ KĐB 3 pha công suất $P_{dm} = 4.0\text{ kW}$** (Siemens 1LE1001-1BB2 / Preset Simscape specialized power systems):
  - Điện áp: $400\text{V} / 50\text{Hz}$, Đấu tam giác ($\Delta$).
  - Dòng điện định mức: $I_n = 8.4\text{ A}$.
  - Tốc độ định mức: $n_n = 1,430\text{ rpm}$ ($\omega_n = 149.75\text{ rad/s}$), 4 cực ($p = 2$).
  - Mô men định mức: $M_n = 9550 \cdot \frac{P_n}{n_n} = 9550 \cdot \frac{4.0}{1430} = \mathbf{26.7\text{ N}\cdot\text{m}}$.
  - Bội số mô men cực đại: $M_{\max}/M_n = 2.5 \implies M_{\max} = 66.8\text{ N}\cdot\text{m}$.
  - Mô men quán tính rotor: $J_{dc} = 0.0131\text{ kg}\cdot\text{m}^2$.

### Bước 4: Tính chọn Hộp giảm tốc và quy đổi đại lượng về trục động cơ
* Tốc độ quay định mức của bánh xe di chuyển ở vận tốc $v_{\max} = 0.12\text{ m/s}$:
  $$\omega_{bx} = \frac{v_{\max}}{R_{bx}} = \frac{0.12}{0.15} = 0.8\text{ rad/s} \implies n_{bx} = \frac{60 \cdot 0.8}{2\pi} \approx \mathbf{7.639\text{ rpm}}$$
* Tỷ số truyền lý thuyết của hộp số:
  $$i_{lt} = \frac{n_n}{n_{bx}} = \frac{1,430}{7.639} \approx \mathbf{187.2}$$
* **Chọn hộp số:** Hộp giảm tốc bánh răng trụ 3 cấp (SEW KH87 hoặc chuẩn ZQ-350) với tỷ số truyền thực tế **$i = 187$**.
  - Tốc độ quay thực tế của bánh xe: $n_{bx\_thuc} = 1,430 / 187 = 7.647\text{ rpm}$.
  - Vận tốc di chuyển thực tế:
    $$v_{thuc} = \frac{\pi \cdot D_{bx} \cdot n_{bx\_thuc}}{60} = \frac{\pi \cdot 0.3 \cdot 7.647}{60} = \mathbf{0.1201\text{ m/s}} \quad (\text{Sai số } < 0.1\%)$$
* Mô men cản tĩnh quy đổi về trục động cơ:
  $$M_{c\_dc} = \frac{W_t \cdot R_{bx}}{i \cdot \eta_{cc}} = \frac{1,159.7 \cdot 0.15}{187 \cdot 0.90} = \mathbf{1.033\text{ N}\cdot\text{m}} \quad (\approx 3.8\% M_n)$$
* Mô men quán tính tải tịnh tiến quy đổi về trục động cơ:
  $$J_{qd\_tai} = M_{tong} \cdot \left(\frac{R_{bx}}{i}\right)^2 = 12,444 \cdot \left(\frac{0.15}{187}\right)^2 \approx \mathbf{0.0080\text{ kg}\cdot\text{m}^2}$$
* Tổng mô men quán tính hệ truyền động quy đổi về trục động cơ:
  $$J_{tong} = J_{dc} + J_{qd\_tai} = 0.0131 + 0.0080 = \mathbf{0.0211\text{ kg}\cdot\text{m}^2}$$

### Bước 5: Tính chọn Biến tần và Điện trở hãm xả
* **Chọn Biến tần:**
  - Cầu trục yêu cầu quá tải lớn khi khởi động và đảo chiều $\to$ Chọn phân hạng **Heavy Duty (HD)**.
  - Dòng định mức yêu cầu: $I_{inv} \ge 1.25 \cdot I_n = 1.25 \cdot 8.4 = 10.5\text{ A}$.
  - Thiết bị chọn: **Siemens Sinamics G120 (PM240-2 + CU250S-2 Vector)** hoặc **ABB ACS880-01-12A6-3**, công suất định mức **$5.5\text{ kW}$ (Heavy Duty, dòng $12.5\text{ A}$)**, tích hợp sẵn Braking Chopper và Safe Torque Off (STO).
* **Tính chọn Điện trở hãm xả ($R_h$):**
  - Ngưỡng kích hoạt DC Chopper: $U_{dc\_br} = 760\text{V}$. Dòng chịu đựng tối đa của Chopper: $I_{chop\_max} = 12\text{ A}$.
  - Điện trở nhỏ nhất cho phép (chống hỏng van bán dẫn):
    $$R_{min} = \frac{U_{dc\_br}}{I_{chop\_max}} = \frac{760}{12} \approx \mathbf{63.3\,\Omega}$$
  - Công suất hãm đỉnh khi giảm tốc ở $150\% M_n$:
    $$P_{br\_peak} = 1.5 M_n \cdot \omega_n \cdot \eta_{cc} = 1.5 \cdot 26.7 \cdot 149.75 \cdot 0.90 \approx \mathbf{5,395\text{ W}} \approx 5.4\text{ kW}$$
  - Điện trở lớn nhất để xả hết công suất đỉnh:
    $$R_{max} = \frac{U_{dc\_br}^2}{P_{br\_peak}} = \frac{760^2}{5,395} \approx \mathbf{107.1\,\Omega}$$
  - **Lựa chọn giá trị điện trở:** Chọn giá trị chuẩn $R_h$ nằm giữa $R_{min}$ và $R_{max}$:
    $$\mathbf{R_h = 75\,\Omega} \quad (63.3\,\Omega < 75\,\Omega < 107.1\,\Omega)$$
  - Công suất tiêu tán nhiệt liên tục của điện trở: Chu kỳ làm việc ngắn hạn $ED_{ham} \le 1\%$, chọn điện trở sứ vỏ nhôm tản nhiệt định mức **$2.0\text{ kW}$** để đảm bảo an toàn tuyệt đối khi thử nghiệm phanh gấp liên tục.

### Bước 6: Thiết lập Bảng danh mục vật tư thiết bị (Bill of Materials - BOM)
Bảng BOM chốt cho tủ điện điều khiển và cơ cấu chấp hành:
1. Động cơ KĐB 3 pha lồng sóc: Siemens 1LE1001-1BB2 ($4.0\text{ kW}, 400\text{V}, 8.4\text{A}, 1430\text{ rpm}$).
2. Hộp giảm tốc bánh răng trụ 3 cấp: SEW KH87 / ZQ-350 ($i = 187$, trục ra $\phi 70\text{ mm}$).
3. Biến tần Vector FOC: Siemens Sinamics G120 PM240-2 ($5.5\text{ kW HD}, 12.5\text{A}$).
4. Đơn vị điều khiển biến tần: Sinamics CU250S-2 Vector (Hỗ trợ Encoder FOC & STO).
5. Cảm biến góc quay Encoder: Autonics E50S8-1024-3-T-24 (1024 ppr, 24VDC Push-Pull).
6. Điện trở xả hãm: DBR Aluminum Cased $75\,\Omega \pm 5\%, 2000\text{ W}$.
7. Aptomat khối nguồn MCCB: Schneider Compact NSX100F (3P, $32\text{ A}, I_{cu} = 36\text{ kA}$).
8. Contactor động lực: Schneider TeSys LC1D25M7 (3P, $25\text{ A}$, cuộn hút 220VAC).
9. Cuộn kháng đầu vào AC Line Choke: 3 pha $16\text{ A}, 380\text{V}$ (sụt áp $2\%$).
10. Bộ lọc nhiễu sóng hài EMC: Siemens Line Filter Class A.
11. Phanh cơ điện từ: Thường đóng Fail-Safe Brake ($M_{br} \ge 60\text{ N}\cdot\text{m}$, cuộn hút DC).
12. Công tắc hành trình 2 cấp biên: OMRON D4N-4120 (tiếp điểm cưỡng bức NC).

---

## 4. Vì sao (Why)
* **Bản chất kỹ thuật của việc chọn Động cơ $4.0\text{ kW}$ (thay vì $0.37\text{ kW}$ hay $0.75\text{ kW}$):**
  - Mặc dù công suất chạy đều chỉ là $155\text{ W}$, nhưng nếu chọn động cơ nhỏ ($0.37\text{ kW}$), khi mở máy với quán tính $12.44\text{ tấn}$, mô men quán tính sẽ gây sụt tốc và biến tần phải bơm dòng cực đại liên tục khiến động cơ phát nóng dữ dội, nhanh chóng cháy cuộn dây ở chế độ ngắn hạn lặp lại S3.
  - Chọn $4.0\text{ kW}$ đảm bảo: (1) Mô men cực đại $M_{\max} = 66.8\text{ N}\cdot\text{m}$ thừa sức thắng ma sát khởi động khi ray dơ bẩn; (2) Động cơ chạy mát mẻ, tăng tuổi thọ thiết bị gấp 5 lần; (3) Khớp chuẩn với thư viện mô hình Simscape của MATLAB.
* **Bản chất kỹ thuật của việc chọn tỷ số truyền $i = 187$:**
  - Vận tốc di chuyển của xe con rất chậm ($0.12\text{ m/s} = 7.2\text{ m/phút}$). Để bánh xe $\phi 300\text{ mm}$ quay ở tốc độ $7.64\text{ rpm}$ từ động cơ 4 cực $1430\text{ rpm}$, cần tỷ số truyền lớn $i \approx 187$.
  - Hộp giảm tốc bánh răng trụ 3 cấp là giải pháp công nghiệp tối ưu nhất: hiệu suất cao ($\eta = 0.94$), tuổi thọ trên 10 năm và không bị hiện tượng trôi nhiệt như hộp trục vít.
* **Bản chất của việc khống chế dải điện trở hãm $63.3\,\Omega \le R_h \le 107.1\,\Omega$:**
  - Nếu chọn $R_h < 63.3\,\Omega$: dòng xả vượt ngưỡng $12\text{ A}$ của van IGBT Chopper $\to$ Nổ transistor công suất.
  - Nếu chọn $R_h > 107.1\,\Omega$: điện trở quá lớn không thể xả kịp năng lượng đỉnh $5.4\text{ kW}$ $\to$ Điện áp tụ DC vượt quá $800\text{V}$, biến tần nhảy lỗi ngắt nguồn khiến xe con mất kiểm soát lực hãm.

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 02
* Xác lập được bộ thông số phần cứng thống nhất hoàn toàn:
  - Khối lượng: $M_{tong} = 12,444\text{ kg}$; Hệ số cản riêng: $w_0 = 0.0095$.
  - Động cơ: $P_n = 4.0\text{ kW}, 1430\text{ rpm}, M_n = 26.7\text{ N}\cdot\text{m}, I_n = 8.4\text{ A}$.
  - Hộp số: Bánh răng trụ 3 cấp, $i = 187$, vận tốc thực $v = 0.1201\text{ m/s}$.
  - Quán tính quy đổi: $J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2$.
  - Biến tần: $5.5\text{ kW}$ Heavy Duty ($12.5\text{ A}$).
  - Cụm xả hãm: $R_h = 75\,\Omega\ -\ 2.0\text{ kW}$ (kích hoạt tại $760\text{V}$).

### Lỗi thường gặp của sinh viên
1. **Chọn động cơ chỉ dựa vào công suất tĩnh $P_{tĩnh}$:**
   Nhiều bạn lấy $P_{tĩnh} = 0.155\text{ kW}$ nhân hệ số an toàn $1.3 \to$ chọn động cơ $0.25\text{ kW}$ hoặc $0.37\text{ kW}$. Đây là sai lầm chết người trong thiết kế cầu trục vì hoàn toàn bỏ quên lực quán tính gia tốc $F_j = 5,724\text{ N}$ (lớn gấp 5 lần lực cản tĩnh).
2. **Quên kiểm tra điều kiện dòng cực đại Chopper ($R_{min}$):**
   Nhiều đồ án tự ý chọn điện trở hãm $20\,\Omega$ hay $30\,\Omega$ theo các bài tập lý thuyết mà không đối chiếu datasheet biến tần. Khi dòng hãm $I = 760 / 20 = 38\text{ A} > 12\text{ A}$, mạch Chopper sẽ bị cháy nổ ngay lần hãm đầu tiên.
3. **Nhầm lẫn giữa tỷ số truyền của xe con và cơ cấu nâng hạ:**
   Cơ cấu nâng hạ thường dùng $i = 20 - 40$ (do qua palang cáp), trong khi xe con di chuyển dẫn động trực tiếp bánh xe tốc độ thấp bắt buộc phải dùng $i \approx 180 - 200$.

---

## Tóm tắt 5 dòng để hiểu
1. Lực cản tĩnh chuyển động xe con $W_t = 1,159.7\text{ N}$ ứng với công suất tĩnh rất nhỏ $P_{tĩnh} = 0.155\text{ kW}$.
2. Lực quán tính mở máy $F_j = 5,724.2\text{ N}$ chiếm ưu thế tuyệt đối, đẩy công suất động đỉnh lên $0.918\text{ kW}$.
3. Quy đổi theo chế độ làm việc ngắn hạn lặp lại S3-40% và dự phòng mở máy dẫn đến việc lựa chọn chuẩn Động cơ KĐB 3 pha $4.0\text{ kW}$ 4 cực.
4. Hộp giảm tốc bánh răng trụ 3 cấp với tỷ số truyền $i = 187$ đưa vận tốc xe con về chính xác $0.1201\text{ m/s}$ (sai số $< 0.1\%$).
5. Biến tần $5.5\text{ kW}$ Heavy Duty kết hợp điện trở hãm $R_h = 75\,\Omega\ -\ 2\text{ kW}$ đảm bảo xả an toàn động năng $5.4\text{ kW}$ mà không làm hỏng DC-bus.

---

## Tự kiểm tra
- [x] Đã giải thích rõ vì sao công suất tĩnh chỉ $155\text{ W}$ nhưng phải chọn động cơ $4.0\text{ kW}$ chưa? *(Đúng: do lực quán tính gia tốc và chế độ S3)*.
- [x] Tỷ số truyền $i = 187$ đã cho ra đúng vận tốc $0.12\text{ m/s}$ chưa? *(Đúng: $v_{thuc} = 0.1201\text{ m/s}$)*.
- [x] Điện trở xả $R_h = 75\,\Omega$ có thỏa mãn nằm giữa $R_{min} = 63.3\,\Omega$ và $R_{max} = 107.1\,\Omega$ không? *(Đúng: $63.3 < 75 < 107.1$)*.
- [x] Tổng mô men quán tính $J_{tong} = 0.0211\text{ kg}\cdot\text{m}^2$ đã được tính đầy đủ chưa? *(Đúng: gồm $J_{dc} = 0.0131$ và $J_{qd} = 0.0080$)*.
- [x] Bảng danh mục vật tư BOM có đủ 12 mục thiết bị then chốt chưa? *(Đúng: đầy đủ từ MCCB đến Encoder và phanh cơ)*.
