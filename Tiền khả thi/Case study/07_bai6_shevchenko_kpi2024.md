# 📕 BÀI BÁO 6 / ĐỒ ÁN TỐT NGHIỆP: HỆ THỐNG ĐIỀU KHIỂN TỰ ĐỘNG TRUYỀN ĐỘNG ĐIỆN CẦU TRỤC KHO BÃI (ĐH BÁCH KHOA KIEV - KPI, 2024)

> **Tên gốc tiếng Ukraine:** *"Система автоматичного керування електроприводом мостового крана складського комплексу"*  
> **Tác giả:** Yana Oleksandrivna Shevchenko (Sinh viên năm cuối ngành Kỹ thuật Điện - TĐĐ).  
> **Giảng viên hướng dẫn:** PGS.TS. Bohdan Ivanovych Pryymak.  
> **Trưởng bộ môn phê duyệt:** GS. Serhii Mykolaiovych Kovbasa.  
> **Cơ sở đào tạo:** Bộ môn Tự động hóa hệ cơ điện và Truyền động điện (AEMS-ED), Khoa Điện lực và Tự động hóa, Đại học Kỹ thuật Quốc gia Ukraine "Igor Sikorsky Kyiv Polytechnic Institute" (NTUU KPI), Kiev, tháng 6/2024.  
> **Quy mô:** Thuyết minh tốt nghiệp 76 trang, 32 hình vẽ, 4 bảng số liệu, 25 tài liệu tham khảo.  
> **File tài liệu trong folder:** `Shevchenko_bakalavr.pdf`

---

## 🌟 TẠI SAO ĐÂY LÀ TÀI LIỆU QUAN TRỌNG NHẤT CỦA NHÓM?

Đồ án này được thực hiện tại **Đại học Bách khoa Kiev (KPI)** — một trường đại học kỹ thuật hàng đầu thuộc khối Liên Xô cũ, nơi sản sinh ra những giáo trình kinh điển về Truyền động điện mà các trường đại học kỹ thuật tại Việt Nam (như ĐH Bách Khoa Hà Nội) kế thừa.

Đồ án của Shevchenko giải quyết **đúng 100% bài toán môn học "Thiết kế Truyền động điện"** mà nhóm bạn đang thực hiện:
* Cùng đối tượng: Cơ cấu di chuyển xe con / cầu trục công nghiệp mang tải nặng.
* Cùng chế độ làm việc: Ngắn hạn lặp lại S3 ($CD\% = 25\% - 40\%$).
* Cùng giải pháp công nghệ: Động cơ Không đồng bộ 3 pha rotor lồng sóc + Biến tần VFD điều khiển Vector tựa từ thông rotor (FOC) + Bộ tạo quỹ đạo vị trí bám tốc độ có hạn chế gia tốc.
* Cùng công cụ kiểm chứng: Mô phỏng toàn diện trên **MATLAB/Simulink**.

> **Nói cách khác: Đây chính là "Bản thiết kế mẫu từ A đến Z" để nhóm bạn tham chiếu phương pháp tính toán và cấu trúc mô phỏng!**

---

## 📋 1. Nhiệm Vụ Thiết Kế & Thông Số Đầu Vào Của Shevchenko

Trang 4 của đồ án đưa ra bảng nhiệm vụ thiết kế chính thức:

| Thông số kỹ thuật | Ký hiệu | Giá trị của Shevchenko (KPI) | Đề bài của nhóm bạn (PRD) | Nhận xét so sánh |
| :--- | :---: | :---: | :---: | :--- |
| **Trọng lượng tải nâng định mức** | $G_{nom}$ | $74{,}500\text{ N}$ ($\approx 7.6\text{ tấn}$) | $M = 12{,}222\text{ kg}$ ($\approx 12.2\text{ tấn}$) | Đề bài nhóm nặng hơn 1.6 lần |
| **Trọng lượng xe con (trolley)** | $G_B$ | $29{,}400\text{ N}$ ($\approx 3.0\text{ tấn}$) | $G_{xc} \approx 3.0 - 4.0\text{ tấn}$ | Tương đương |
| **Trọng lượng dầm cầu (bridge)** | $G_M$ | $176{,}400\text{ N}$ ($\approx 18.0\text{ tấn}$) | $G_{dc} \approx 15 - 20\text{ tấn}$ | Kết cấu dầm đôi tương đương |
| **Vận tốc di chuyển định mức** | $v_{nom}$ | **$0.9\text{ m/s}$** | **$0.12\text{ m/s}$** | **Shevchenko chạy nhanh gấp 7.5 lần!** |
| **Gia tốc cho phép** | $a$ | $0.25\text{ m/s}^2$ | $a \le 0.5\text{ m/s}^2$ | Cùng cấp độ gia tốc êm ái |
| **Độ giật (Jerk)** | $\rho$ | Có khống chế đạo hàm gia tốc | $\rho \le 2\text{ m/s}^3$ | Bám biên dạng S-curve |
| **Chế độ làm việc (Duty Cycle)** | — | **Ngắn hạn lặp lại S3, $CD\% = 25\%$** | **S3, $CD\% = 25\% - 40\%$** | **Trùng khớp 100%** |
| **Tần số đóng cắt** | $h$ | $60\text{ lần/giờ}$ | $40 - 60\text{ lần/giờ}$ | Đóng cắt liên tục |
| **Đường kính bánh xe di chuyển** | $D_k$ | $0.6\text{ m}$ ($600\text{ mm}$) | $D_b \approx 0.3 - 0.5\text{ m}$ | Bánh xe thép tiêu chuẩn |
| **Đường kính trục bánh xe** | $d_{ts}$ | $0.08\text{ m}$ ($80\text{ mm}$) | $d_t \approx 0.07 - 0.09\text{ m}$ | Trục ổ bi đỡ |
| **Tỷ số truyền bộ truyền** | $i_p$ | $15$ | Cần tính toán | Phụ thuộc tốc độ động cơ |
| **Hiệu suất cơ khí** | $\eta_M$ | $0.80$ | $0.80 - 0.85$ | Hiệu suất bánh răng + ổ lăn |

---

## 🧮 2. Phương Pháp & Trình Tự Tính Toán Phần Lực (Chương 2)

Đây là phần có giá trị chuyển giao cao nhất, nhóm bạn có thể **áp dụng 100% các công thức này**:

### Bước 1: Tính lực cản chuyển động tĩnh ($W_{tĩnh}$)
Lực cản tổng cộng khi xe con chuyển động ổn định gồm: Ma sát lăn bánh xe trên ray, ma sát trong ổ bi đỡ, và ma sát gờ bánh xe:

$$W_{tĩnh} = (G_{xe} + G_{tải}) \cdot w_0$$

Trong đó, suất lực cản riêng $w_0$ (N/N) được tính theo công thức máy trục kinh điển:
$$w_0 = \frac{2 \cdot f + \mu \cdot d_{ts}}{D_k} \cdot k_p$$
* $f = 0.0005\text{ m}$: Cánh tay đòn ma sát lăn giữa bánh xe thép và ray thép.
* $\mu = 0.015$: Hệ số ma sát trong ổ bi đỡ con lăn.
* $d_{ts}$: Đường kính ngõng trục bánh xe ($0.08\text{ m}$).
* $D_k$: Đường kính bánh xe ($0.6\text{ m}$).
* $k_p = 2.0 - 2.5$: Hệ số tính đến ma sát của gờ bánh xe với thành ray.

### Bước 2: Quy đổi mô-men cản tĩnh về trục động cơ ($M_{c.tĩnh}$)
$$M_{c.tĩnh} = \frac{W_{tĩnh} \cdot D_k}{2 \cdot i_p \cdot \eta_M}$$

### Bước 3: Quy đổi mô-men quán tính toàn hệ thống về trục động cơ ($J_{\Sigma}$)
Toàn bộ khối lượng chuyển động tịnh tiến ($m_{\Sigma} = m_{xe} + m_{tải}$) được quy đổi thành mô-men quán tính quay trên trục động cơ:

$$J_{\Sigma} = \delta \cdot J_{đc} + m_{\Sigma} \cdot \left(\frac{v_{nom}}{\omega_{đc}}\right)^2$$
* $J_{đc}$: Mô-men quán tính bản thân rotor động cơ.
* $\delta = 1.15 - 1.25$: Hệ số tính đến quán tính của khớp nối và các bánh răng trong hộp giảm tốc.
* $\omega_{đc}$: Tốc độ góc định mức của trục động cơ ($\text{rad/s}$).

### Bước 4: Lập đồ thị phụ tải & Tính công suất đẳng trị ($P_{đt}$)
Xây dựng biểu đồ mô-men qua 4 giai đoạn của chu kỳ S3:
1. Tăng tốc có tải: $M_1 = M_{c.tải} + J_{\Sigma} \cdot \frac{d\omega}{dt}$
2. Chạy đều có tải: $M_2 = M_{c.tải}$
3. Hãm dừng có tải: $M_3 = M_{c.tải} - J_{\Sigma} \cdot \frac{d\omega}{dt}$
4. Tương tự cho chiều chạy về không tải.

Mô-men đẳng trị nhiệt được tính theo phương pháp dòng nhiệt trung bình bình phương:
$$M_{đt} = \sqrt{\frac{\sum M_i^2 \cdot t_i}{\sum t_i}}$$

Quy đổi về công suất yêu cầu định mức:
$$P_{yc} = M_{đt} \cdot \omega_{đc}$$

---

## ⚡ 3. Kết Quả Chọn Thiết Bị Của Shevchenko (KPI)

### Động cơ điện được chọn:
* **Mã hiệu:** **4A180M8U3** (Động cơ không đồng bộ 3 pha rotor lồng sóc công nghiệp).
* **Công suất định mức:** $P_{nom} = 15\text{ kW}$.
* **Điện áp:** $380\text{ V}$, 3 pha, $50\text{ Hz}$.
* **Tốc độ đồng bộ:** $n_0 = 750\text{ rpm}$ ($p = 4$ đôi cực) $\to \omega_0 = 78.5\text{ rad/s}$.
* **Hệ số công suất:** $\cos\varphi = 0.82$; **Hiệu suất:** $\eta = 87\%$.
* **Độ trượt định mức:** $s_{nom} = 2.6\%$; **Độ trượt tới hạn:** $s_k = 13\%$.
* **Mô-men quán tính rotor:** $J_{đc} = 0.25\text{ kg}\cdot\text{m}^2$.
* **Khả năng quá tải mô-men:** $M_{max} / M_{nom} = 2.0$.

### Tính toán thông số mạch thay thế hình chữ $\Gamma$ (Dùng cho mô phỏng Simulink):
Tác giả tính toán chi tiết 5 tham số mạch điện của động cơ (rất quan trọng để nhập vào block Induction Machine trong Simulink):
* Điện trở stator quy đổi: $R'_1 = 0.064\ \Omega$
* Điện kháng tản stator: $X'_1 = 0.13\ \Omega$
* Điện trở rotor quy đổi: $R''_2 = 0.03\ \Omega$
* Điện kháng tản rotor: $X''_2 = 0.17\ \Omega$
* Điện kháng mạch từ hóa: $X_\mu = 2.4\ \Omega$

### Biến tần được chọn:
* **Mã hiệu:** **ABB ACS380-042S-050A-4** (Hãng ABB - Thụy Điển/Thụy Sĩ).
* **Công suất định mức:** $22\text{ kW}$ (chọn dự trữ công suất lớn hơn động cơ $15\text{ kW}$ để chịu dòng quá tải khởi động).
* **Dòng điện định mức:** $50\text{ A}$ (Dòng cực đại chịu đựng: $81\text{ A}$).
* **Tích hợp:** Khối hãm **Braking Chopper** bên trong, có sẵn cổng đấu nối **Điện trở xả hãm (Braking Resistor)** gắn ngoài để tiêu tán năng lượng hãm máy phát.

---

## 🎛️ 4. Cấu Trúc Điều Khiển Vector FOC & Mô Phỏng Simulink (Chương 3, 4 & 5)

Shevchenko thiết kế hệ thống điều khiển **Vector tựa theo từ thông rotor (Rotor Flux-Oriented Control - RFOC)** với cấu trúc 3 mạch vòng lồng nhau:

```
[Bộ tạo quỹ đạo S-curve] ──> (ω*) ──> [PI Tốc độ] ──> (iq*) ──> [PI Dòng iq] ──> (Uq) ──┐
                                                                                         ├──> [Biến đổi Park/Clarke & PWM] ──> [Biến tần] ──> [Động cơ]
                            (Ψr*) ──> [Khuếch đại] ──> (id*) ──> [PI Dòng id] ──> (Ud) ──┘
```

### 1. Bộ tạo quỹ đạo vị trí tối ưu hạn chế đạo hàm (S-curve Profile Generator - Mục 4.3):
Tác giả thiết kế bộ tạo tín hiệu đặt vị trí và tốc độ với ràng buộc gia tốc:
$$\left|\frac{d\omega}{dt}\right| \le a_{max}$$
Đảm bảo tốc độ tăng và giảm mượt mà, loại bỏ hiện tượng giật cục của hệ thống.

### 2. Tổng hợp các bộ điều khiển PI:
* **Mạch vòng dòng điện ($i_d, i_q$):** Tổng hợp theo tiêu chuẩn **Tối ưu Module (Modulus Optimum - MO)** để đạt thời gian đáp ứng dòng điện nhanh nhất, bù trừ ảnh hưởng sức điện động quay.
* **Mạch vòng tốc độ ($\omega$):** Tổng hợp theo tiêu chuẩn **Tối ưu Đối xứng (Symmetrical Optimum - SO)** để đảm bảo hệ thống không bị sai lệch tĩnh khi có mô-men cản tác động và đáp ứng bám tốt.

### 3. Kết quả mô phỏng trên MATLAB/Simulink (Chương 5):
* Dòng điện khởi động được khống chế chặt chẽ trong giới hạn an toàn ($I \le 1.5 \cdot I_{nom}$), không bị vọt dòng gây sập lưới.
* Từ thông rotor được giữ ổn định tuyệt đối ở giá trị định mức.
* Tốc độ động cơ bám sát hoàn hảo đường cong đặt của bộ tạo quỹ đạo, sai số vị trí khi dừng bằng $0$.
* Nhiệt độ phát nóng của động cơ trong suốt chu kỳ S3 $CD\% = 25\%$ hoàn toàn nằm trong cấp cách điện cho phép.

---

## 🎯 5. Hướng Dẫn Vận Dụng Cho Đề Bài Nhóm 8.5-EMG

Đề bài của nhóm: Xe con $M = 12{,}222\text{ kg}$, $m_{xe} \approx 3 - 4\text{ tấn}$, $h = 12\text{ m}$, $v = 0.12\text{ m/s}$, $a \le 0.5\text{ m/s}^2$, $\rho \le 2\text{ m/s}^3$.

### 🟢 1. Kế thừa trực tiếp phương pháp tính toán:
Nhóm bạn chỉ cần lập một file Excel / MATLAB script và **lắp đúng các công thức tại Mục 2 ở trên**:
1. Thay khối lượng $M = 12{,}222\text{ kg} + 3{,}500\text{ kg} = 15{,}722\text{ kg}$.
2. Tính $W_{tĩnh}$ theo công thức ma sát lăn và ma sát gờ bánh.
3. Thay vận tốc $v = 0.12\text{ m/s}$ để tính công suất tĩnh.

### ⚠️ 2. Cảnh báo quan trọng về con số công suất:
* Động cơ của Shevchenko là **$15\text{ kW}$** vì xe của họ chạy rất nhanh: **$v = 0.9\text{ m/s}$**.
* Xe của nhóm bạn chạy chậm hơn 7.5 lần: **$v = 0.12\text{ m/s}$**.
* Vì công suất tỉ lệ thuận với vận tốc ($P = F \cdot v$), nên dù tải trọng của nhóm bạn nặng hơn ($12.2\text{ tấn}$ so với $7.6\text{ tấn}$), **công suất động cơ của nhóm bạn sẽ nhỏ hơn rất nhiều** (dự kiến chỉ rơi vào khoảng **$2.2\text{ kW} - 4.0\text{ kW}$**).
* **Tuyệt đối không chọn động cơ $15\text{ kW}$ giống Shevchenko!** Bạn phải tự tính ra con số của nhóm mình.

### 🟢 3. Kế thừa cấu trúc mô phỏng Simulink:
Sơ đồ khối Simulink trong Chương 5 của Shevchenko (Vector Control, 2 mạch vòng PI dòng, 1 mạch vòng PI tốc độ, bộ tạo S-curve) chính là **bản thiết kế mẫu để nhóm bạn vẽ và nộp trong báo cáo nghiệm thu mô phỏng của SOW!**
