# 04. LOGIC VẬN HÀNH, PHANH CƠ ĐIỆN TỪ & LIÊN KHÓA AN TOÀN (IEC 60204-1)

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Nguyễn Bá Hưng (*PE - Logic & Safety*)  
**Trạng thái tài liệu:** CDR-EVT Approved - Frozen (Đã phê duyệt qua cổng CDR)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Tín hiệu điều khiển người vận hành: Lệnh chạy Thuận (FWD), chạy Ngược (REV), nút Dừng (Stop), nút Nấm Dừng khẩn cấp (E-Stop).
  - Tín hiệu cảm biến và an toàn: Cảm biến góc quay Encoder, Công tắc hành trình 2 cấp biên ray (LS1, LS2), Tiếp điểm liên khóa cửa dầm cầu trục, Tiếp điểm báo trạng thái mở phanh cơ.
  - Tiêu chuẩn an toàn công nghiệp bắt buộc: IEC 60204-1 (An toàn điện máy móc), TCVN 4244:2005 (Quy phạm an toàn thiết bị nâng).
* **Đầu ra:**
  - Máy trạng thái hữu hạn (Finite State Machine - FSM 6 trạng thái) điều hành chế độ biến tần.
  - Giản đồ thời gian và thuật toán điều khiển tuần tự phanh cơ điện từ (Brake Sequence Control) với trễ mở $0.2\text{ s}$ và trễ đóng $0.3\text{ s}$.
  - Thiết kế phân cấp dừng an toàn theo tiêu chuẩn quốc tế: Stop Category 0 (ngắt cứng STO) và Stop Category 1 (hãm nhanh biến tần trong $1.5\text{ s}$).
  - Sơ đồ bố trí và cơ chế xử lý công tắc hành trình 2 cấp: cấp 1 hãm về tốc độ bò ($0.012\text{ m/s}$), cấp 2 ngắt an toàn trước cữ đệm cao su.
  - Sơ đồ nguyên lý mạch lực 380V và chuỗi liên khóa an toàn 24VDC hardwired.

---

## 2. Phương pháp (Method)
* **Mô hình hóa máy trạng thái hữu hạn (Finite State Machine - FSM):**
  - Quản lý trạng thái hệ thống chặt chẽ, ngăn ngừa xung đột lệnh (interlocking) và loại bỏ trạng thái không xác định trong suốt vòng đời vận hành.
* **Nguyên lý điều khiển phanh cơ giữ (Holding Brake) tuần tự theo thời gian và mô men:**
  - Sử dụng phanh cơ thường đóng bằng lò xo (Fail-Safe Spring-Applied Brake). Phanh chỉ làm nhiệm vụ giữ vị trí khi dừng hoặc dừng khẩn cấp; toàn bộ quá trình hãm giảm tốc khi vận hành bình thường do biến tần đảm nhiệm bằng điện trở xả hãm.
* **Tiêu chuẩn an toàn máy móc IEC 60204-1 (Section 9.2.5.4):**
  - **Stop Category 0:** Cắt ngay lập tức nguồn cấp đến cơ cấu chấp hành (Uncontrolled stop) qua kênh phần cứng Safe Torque Off (STO) và ngắt contactor, phanh cơ lập tức đóng kẹp bằng lò xo.
  - **Stop Category 1:** Hãm giảm tốc có kiểm soát (Controlled stop) bằng biến tần với gia tốc hãm tối đa cho phép để bảo toàn cơ khí và chống lắc tải, khi vận tốc về $0$ mới ngắt nguồn và kẹp phanh.
* **Bảo vệ hành trình 2 cấp theo TCVN 4244:**
  - Cấp 1 can thiệp mềm (phần mềm biến tần giảm tốc về Creep Speed).
  - Cấp 2 can thiệp cứng (mạch an toàn hardwired ngắt nguồn trước khi xe chạm cữ đệm).

---

## 3. Cách làm (How)

### Bước 1: Thiết lập Máy trạng thái FSM (6 trạng thái)
Toàn bộ chu trình hoạt động của hệ truyền động xe con tuân theo sơ đồ chuyển trạng thái:

```mermaid
stateDiagram-v2
    [*] --> INIT: Đóng MCCB cấp nguồn 380V
    INIT --> READY: Tự chẩn đoán OK, Nạp tụ DC xong, Cửa đóng
    READY --> ACCEL: Nhận lệnh FWD/REV & Kích từ mở phanh
    ACCEL --> STEADY: Đạt tốc độ v_max = 0.12 m/s
    STEADY --> DECEL: Nhả nút chạy / Gặp LS1 biên ray
    DECEL --> STOP_HOLD: Vận tốc về 0 rpm (Giữ mô men)
    STOP_HOLD --> READY: Đóng phanh kẹp má hoàn toàn (Sau 0.3s)
    
    ACCEL --> FAULT: Quá dòng / Mất pha / Quá nhiệt
    STEADY --> FAULT: Quá áp DC-bus / Lỗi xả hãm Rh
    DECEL --> FAULT: Lỗi van IGBT Chopper
    
    ACCEL --> ESTOP_CAT0: Nhấn E-Stop / Tác động LS2
    STEADY --> ESTOP_CAT0: Nhấn E-Stop / Mất điện lưới
    DECEL --> ESTOP_CAT0: Nhấn E-Stop / Hở liên khóa an toàn
    
    ESTOP_CAT0 --> INIT: Mở E-Stop & Reset bằng tay
    FAULT --> INIT: Khắc phục sự cố & Nhấn Reset
```

* **Các trạng thái chi tiết:**
  1. **INIT (Khởi tạo):** Biến tần kiểm tra nội bộ, nạp mềm tụ DC-bus qua điện trở hạn chế dòng nạp, kiểm tra mạch an toàn STO.
  2. **READY (Sẵn sàng):** Contactor chính đóng, không có lỗi, phanh cơ kẹp chặt, động cơ sẵn sàng nhận lệnh.
  3. **ACCEL (Tăng tốc):** Bơm dòng $i_{sd}$ tạo từ thông trước $\to$ Sinh mô men giữ $\to$ Mở phanh cơ $\to$ Tăng tốc theo S-curve 7 đoạn.
  4. **STEADY (Chạy đều):** Xe con chuyển động ổn định ở $v_{\max} = 0.12\text{ m/s}$, FOC tự động bù mô men cản ma sát.
  5. **DECEL (Giảm tốc):** Giảm tốc mượt theo S-curve, động cơ phát điện xả qua cụm $R_h = 75\,\Omega$.
  6. **STOP_HOLD (Giữ dừng):** Tốc độ về $0\text{ rpm}$, biến tần tiếp tục giữ mô men điện từ trong $0.3\text{ s}$ cho đến khi má phanh kẹp chết hoàn toàn cơ khí.

### Bước 2: Thiết kế chu trình tuần tự phanh cơ điện từ (Brake Sequence)
Phanh cơ xe con là loại thường đóng (mất điện lò xo tự ép kẹp, cấp điện cuộn hút mới nhả phanh):

```
Tín hiệu Run        ────────┐                                        ┌────────
                            └────────────────────────────────────────┘
Mô men Motor (Me)   ───────────────┌───────────────────────────┐───────
                                  /                             \
                                 /                               \
Tín hiệu Mở phanh   ────────────────────┌────────────────┐────────────
(Brake Relay)                           │                │
Tốc độ Motor (n)    ─────────────────────────┌──────┐─────────────────
                                            /        \
                                           /          \
                    │<-- t_mag -->│      │          │<-t_close->│
                        (0.2s)                          (0.3s)
```

1. **Tuần tự mở phanh (Brake Release):**
   - Khi có lệnh chạy, biến tần **khóa chưa cho phép quay**, bơm dòng kích từ $i_{sd} = 5.23\text{ A}$ trong thời gian từ hóa $t_{mag} = 0.2\text{ s}$ để đạt từ thông $\psi_r = 0.90\text{ Wb}$.
   - Biến tần bơm dòng $i_{sq}$ sinh mô men giữ bằng mô men cản tĩnh ($M_{hold} \approx 1.03\text{ N}\cdot\text{m}$).
   - Xuất lệnh đóng relay mở phanh cơ. Chờ tiếp điểm báo phanh mở hoàn toàn ($0.1\text{ s}$) mới bắt đầu phát xung chạy theo S-curve.
2. **Tuần tự đóng phanh (Brake Close):**
   - Khi giảm tốc về gần $0$, biến tần đưa tốc độ về mức bò $n < 2\text{ rpm}$.
   - Xuất lệnh ngắt relay phanh cơ để lò xo ép kẹp má phanh vào tang.
   - Biến tần **tiếp tục duy trì mô men giữ tại $0\text{ rpm}$ trong $t_{close} = 0.3\text{ s}$**, chờ má phanh ép chặt hoàn toàn mới khóa xung kích IGBT.
   - *Hiệu quả:* Má phanh không bao giờ bị cọ xát khi xe đang chạy nhanh, triệt tiêu mài mòn và tránh hiện tượng giật cục.

### Bước 3: Phân cấp hệ thống dừng khẩn cấp (IEC 60204-1)
* **Stop Category 0 (Uncontrolled Stop):**
  - Kích hoạt khi: Nhấn nút Nấm Dừng khẩn cấp (E-Stop), tác động công tắc hành trình cấp 2 (LS2), mất nguồn lưới 380V, hoặc nhảy MCCB.
  - Hành động: Kích hoạt ngay chức năng phần cứng **Safe Torque Off (STO)** của biến tần và cắt cuộn hút Contactor KM1. Cuộn hút phanh cơ mất điện lập tức, lò xo ép kẹp chết má phanh trong thời gian cơ học $< 0.1\text{ s}$.
* **Stop Category 1 (Controlled Stop):**
  - Kích hoạt khi: Nhả nút chạy, tác động công tắc hành trình cấp 1 (LS1), hở tiếp điểm phụ cửa cabin dầm cầu.
  - Hành động: Biến tần giữ nguyên nguồn cấp, phát lệnh giảm tốc cưỡng bức khẩn cấp với gia tốc cực đại $a_{decel} = 0.4 - 0.5\text{ m/s}^2$ đưa tốc độ về $0$ trong thời gian $t_{stop} \le 1.5\text{ s}$ (thỏa mãn chỉ tiêu CTQ $t_{stop} \le 2.0\text{ s}$), sau đó mới đóng phanh cơ. Giúp xe dừng an toàn mà tải móc cẩu $12.2\text{ tấn}$ không bị giật đứt cáp treo.

### Bước 4: Xử lý tín hiệu công tắc hành trình 2 cấp biên ray
Trên hành trình dầm cầu $L_{xc} = 15\text{ m}$, bố trí 2 cấp công tắc hành trình tại mỗi đầu biên:
```
Ray di chuyển xe con (L = 15m)
◄─────────────────────────────────────────────────────────────────────────────►
[Cữ đệm] ── (LS2) ────── (LS1) ─────────────────────── (LS1) ────── (LS2) ── [Cữ đệm]
         │ 0.3m │   1.5m │                                 │ 1.5m │ 0.3m │
```
* **Cấp 1 - Giảm tốc (LS1):** Cách cữ đệm $1.5\text{ m}$. Tiếp điểm đưa vào đầu vào số Digital Input của biến tần. Khi tác động: Biến tần khóa lệnh chạy tới, cưỡng bức giảm tốc về tốc độ bò $v_{creep} = 0.012\text{ m/s}$ ($10\% v_{\max}$) và chỉ cho phép chạy lùi ra ngoài.
* **Cấp 2 - Ngắt an toàn tối hậu (LS2):** Cách cữ đệm $0.3\text{ m}$. Tiếp điểm NC đấu nối tiếp trực tiếp vào mạch cứng an toàn 24VDC STO / cuộn hút Contactor. Khi tác động: Kích hoạt ngay Stop Category 0, phanh cơ kẹp chết xe con dừng lại trước cữ đệm cao su tối thiểu $0.1\text{ m}$.

### Bước 5: Sơ đồ nguyên lý mạch lực 380V và chuỗi an toàn 24VDC
* **Mạch lực (Power Circuit):**
  $$\text{Lưới 3P 380V} \longrightarrow \text{MCCB QF1 (32A)} \longrightarrow \text{Contactor KM1 (25A)} \longrightarrow \text{Cuộn kháng AC L1} \longrightarrow \text{Biến tần G120}$$
  Biến tần đấu điện trở xả $R_h = 75\,\Omega$ vào cọc (R1, R2); ngõ ra (U, V, W) đấu đến Động cơ 4.0 kW; encoder đấu về Card CU250S-2.
* **Mạch chuỗi an toàn cứng (Hardwired Safety Loop):**
  $$\text{Nguồn 24VDC} \longrightarrow \text{E-Stop (NC)} \longrightarrow \text{Cửa dầm (NC)} \longrightarrow \text{LS2 FWD (NC)} \longrightarrow \text{LS2 REV (NC)} \longrightarrow \text{Relay an toàn K1}$$
  Tiếp điểm Relay K1 điều khiển trực tiếp đầu vào STO biến tần (Terminal 37/38) và cuộn hút Contactor KM1.

---

## 4. Vì sao (Why)
* **Bản chất của việc dùng phanh cơ làm phanh giữ (Holding Brake) thay vì phanh động năng:**
  - Năng lượng động học của xe con $12.44\text{ tấn}$ chạy ở tốc độ $0.12\text{ m/s}$ là:
    $$E_k = \frac{1}{2} M_{tong} v^2 = \frac{1}{2} \cdot 12,444 \cdot 0.12^2 \approx 89.6\text{ J}$$
  - Mặc dù động năng không quá lớn, nhưng nếu đóng phanh cơ khi xe đang chạy, lực ma sát cơ khí khô giữa má phanh và đĩa phanh sẽ gây ra xung kích lực rất lớn, làm biến dạng bánh răng hộp số và giật lắc tải treo cáp $12\text{ m}$.
  - Giải pháp đúng đắn là để biến tần điều khiển động cơ hãm tái sinh bằng điện trở xả $R_h$ đưa tốc độ về đúng $0\text{ rpm}$, sau đó phanh cơ mới đóng lại để "khóa chết" vị trí cơ học.
* **Bản chất của việc cài đặt thời gian trễ $0.2\text{ s}$ và $0.3\text{ s}$:**
  - Trễ mở $0.2\text{ s}$ để đảm bảo từ trường stator đã ngấm đều vào rotor, động cơ đã sinh đủ mô men đối kháng ma sát trước khi má phanh mở ra, tránh hiện tượng xe bị trôi hoặc giật nảy.
  - Trễ đóng $0.3\text{ s}$ để đảm bảo má phanh cơ học (có quán tính của lò xo và cơ cấu ngàm) đã kẹp chặt hoàn toàn trước khi biến tần ngừng cấp dòng điện.

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 04
* Máy trạng thái 6 nấc đã bao quát $100\%$ các tình huống vận hành và sự cố.
* Chu trình tuần tự phanh cơ bảo vệ cơ khí và chống tụt/giật tải đã sẵn sàng cho mô phỏng.
* Thời gian dừng khẩn cấp Stop Category 1 đạt $t_{stop} = 1.5\text{ s}$, thỏa mãn chỉ tiêu CTQ $t_{stop} \le 2.0\text{ s}$.
* Hệ thống bảo vệ hành trình 2 cấp (LS1 mềm, LS2 cứng) đảm bảo an toàn tuyệt đối theo tiêu chuẩn TCVN 4244:2005.

### Lỗi thường gặp của sinh viên
1. **Lập trình mở phanh cơ đồng thời với lệnh chạy:**
   Khi vừa bấm nút chạy mà rơ le phanh nhả ngay trong khi biến tần chưa kịp bơm dòng từ hóa, xe con sẽ bị trôi tự do một đoạn ngắn trước khi động cơ kịp sinh lực kéo.
2. **Đưa nút dừng khẩn cấp (E-Stop) vào đầu vào số thông thường của PLC:**
   Đây là lỗi vi phạm an toàn nghiêm trọng theo IEC 60204-1. Khi PLC bị treo vi xử lý, nút E-Stop sẽ vô hiệu hóa. Bắt buộc phải đấu nút E-Stop tiếp điểm kép NC vào Relay an toàn ngắt cứng mạch STO và ngắt Contactor động lực.
3. **Không có công tắc hành trình cấp 1 (giảm tốc):**
   Chỉ lắp duy nhất công tắc ngắt khẩn cấp ở cuối ray. Khi xe con chạy tốc độ cao chạm công tắc, phanh kẹp chết đột ngột khiến tải nâng $12.2\text{ tấn}$ lắc dữ dội như quả lắc đồng hồ, có nguy cơ va đập vào kết cấu nhà xưởng.

---

## Tóm tắt 5 dòng để hiểu
1. Máy trạng thái hữu hạn FSM 6 trạng thái điều phối toàn diện hoạt động của biến tần từ khởi tạo đến dừng đỗ.
2. Phanh cơ điện từ là loại phanh thường đóng, hoạt động thuần túy như phanh giữ (Holding Brake) để chống mài mòn má phanh.
3. Chu trình tuần tự phanh điều khiển trễ mở $0.2\text{ s}$ (đợi từ hóa sinh mô men) và trễ đóng $0.3\text{ s}$ (đợi má phanh kẹp chết tại 0 rpm).
4. Phân cấp dừng an toàn chuẩn IEC 60204-1: Stop Cat. 0 ngắt cứng STO khi khẩn cấp tối hậu; Stop Cat. 1 hãm nhanh trong $1.5\text{ s}$ khi vận hành.
5. Bảo vệ hành trình 2 cấp biên ray: LS1 giảm tốc về tốc độ bò $0.012\text{ m/s}$, LS2 ngắt cứng an toàn trước cữ chặn cao su.

---

## Tự kiểm tra
- [x] Sơ đồ FSM đã có đủ 6 trạng thái và bao quát các nhánh sự cố (Fault, E-Stop) chưa? *(Đúng: INIT, READY, ACCEL, STEADY, DECEL, STOP_HOLD)*.
- [x] Giản đồ thời gian phanh cơ có đủ trễ mở $0.2\text{ s}$ và trễ đóng $0.3\text{ s}$ chưa? *(Đúng: đã ghi rõ bản chất và sơ đồ xung)*.
- [x] Đã phân biệt rành mạch Stop Category 0 và Stop Category 1 theo IEC 60204-1 chưa? *(Đúng: Cat 0 cắt cứng STO, Cat 1 hãm biến tần trong 1.5s)*.
- [x] Công tắc hành trình 2 cấp đã được bố trí hợp lý trên hành trình $15\text{ m}$ chưa? *(Đúng: LS1 cách cữ đệm $1.5\text{ m}$, LS2 cách $0.3\text{ m}$)*.
- [x] Mạch an toàn có tuân thủ nguyên tắc Fail-Safe (tiếp điểm thường đóng NC) không? *(Đúng: toàn bộ chuỗi an toàn dùng tiếp điểm NC)*.
