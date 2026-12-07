# 01. NGUYÊN LÝ CÔNG NGHỆ, KIẾN TRÚC & YÊU CẦU HỆ THỐNG (SE)

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Trạng thái tài liệu:** SRS Baseline A - Frozen (Đã phê duyệt qua cổng SRR)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Đề bài tập dài: Xe con di chuyển mang tải nâng định mức $Q = 12,222\text{ kg}$, cụm nâng $m_{nh} = 222\text{ kg}$ ($M_{tong} = 12,444\text{ kg}$), vận tốc $v_{\max} = 0.12\text{ m/s}$, chiều cao nâng $h = 12\text{ m}$, gia tốc $a_{\max} \le 0.5\text{ m/s}^2$, độ giật $\rho_{\max} \le 2.0\text{ m/s}^3$.
  - Tiêu chuẩn an toàn và công nghệ: TCVN 4244:2005 (Quy phạm an toàn thiết bị nâng), IEC 60204-1 (An toàn điện máy công nghiệp).
* **Đầu ra:**
  - Phân tích bản chất phụ tải phản kháng và cơ chế làm việc trên 4 góc phần tư ($4\text{Q}$).
  - Ma trận đánh đổi ICE lựa chọn giải pháp điều khiển tối ưu (Concept C: FOC vòng kín + Encoder).
  - Sơ đồ ranh giới hệ thống Boundary Diagram (phân lập rõ In-Scope và Out-of-Scope).
  - Biểu đồ tham số P-Diagram Six Sigma (nhận diện Tín hiệu, 5 Yếu tố Nhiễu, 7 Yếu tố Điều khiển, 5 Đầu ra CTQ).
  - Bộ 18 yêu cầu kỹ thuật chuẩn hóa dạng khẳng định đo lường được (18 Shall Statements - SRS Baseline A).

---

## 2. Phương pháp (Method)
* **Phân tích động lực học phụ tải phản kháng 4 góc phần tư:**
  - Khác với cơ cấu nâng hạ (phụ tải thế năng - trọng lực luôn kéo xuống), xe con là **phụ tải phản kháng thuần túy** do lực cản ma sát lăn giữa bánh xe thép và mặt ray thép luôn ngược chiều vận tốc chuyển động.
  - Khi xe tăng tốc hoặc chạy đều (Góc I & III): hệ thống làm việc ở chế độ động cơ ($P_{co} > 0$).
  - Khi xe hãm giảm tốc (Góc II & IV): hệ thống làm việc ở chế độ máy phát / hãm tái sinh ($P_{co} < 0$), động năng tịnh tiến chuyển hóa thành điện năng dội về DC-bus đòi hỏi phải có cụm xả hãm (Braking Chopper + Điện trở $R_h$).
* **Ma trận đánh đổi ICE (Impact, Confidence, Ease):**
  - Đánh giá định lượng có trọng số giữa 3 phương án: Concept A (Biến tần V/f vòng hở), Concept B (Biến tần Vector vòng hở - SVC), Concept C (Biến tần Vector FOC vòng kín có Encoder).
* **Six Sigma P-Diagram (Parameter Diagram):**
  - Mô hình hóa tính bền vững (Robustness) của hệ thống: liên kết các yếu tố điều khiển để triệt tiêu ảnh hưởng của các tác nhân nhiễu ngoại cảnh nhằm đảm bảo các chỉ tiêu chất lượng trọng yếu (Critical-to-Quality - CTQ).
* **Soạn thảo yêu cầu hệ thống theo chuẩn IEEE 29148:**
  - Chuẩn hóa 18 yêu cầu dưới dạng "Hệ thống *phải*..." (Shall statements) có mã định danh truy xuất (F, L, S, P, E) và tiêu chí nghiệm thu định lượng không mập mờ.

---

## 3. Cách làm (How)

### Bước 1: Mô hình hóa đặc tính cơ 4 góc phần tư
Hệ truyền động xe con hoạt động luân phiên trên cả 4 góc phần tư mặt phẳng Tốc độ - Mô men $(\omega - M)$:
```
              Tốc độ (+n) - Chạy Thuận (Forward)
                      │
     Góc II (Hãm tái sinh) │ Góc I (Động cơ)
     - Hãm giảm tốc khi    │ - Khởi động tăng tốc (+a)
       đang chạy thuận     │ - Chạy đều thuận (v_max)
     - Động cơ phát điện   │ - Động cơ sinh mô men kéo (+M)
     - Chopper xả điện áp  │
──────────────────────┼────────────────────── Mô men (M)
     Góc III (Động cơ)     │ Góc IV (Hãm tái sinh)
     - Khởi động ngược (-a)│ - Hãm giảm tốc khi
     - Chạy đều ngược (-v) │   đang chạy ngược
     - Động cơ sinh mô men │ - Động cơ phát điện
       kéo ngược (-M)      │ - Chopper xả điện trở Rh
                      │
              Tốc độ (-n) - Chạy Ngược (Reverse)
```

### Bước 2: Phân tích đánh đổi công nghệ bằng Ma trận ICE
Tại cổng duyệt MCR, so sánh 3 phương án để ra quyết định:

| Tiêu chí kỹ thuật (Trọng số) | Concept A: KĐB + Biến tần V/f | Concept B: KĐB + Vector SVC vòng hở | Concept C: KĐB + FOC vòng kín + Encoder |
| :--- | :---: | :---: | :---: |
| **Độ chính xác & Giữ mô men 0 rpm (30%)** | 4.0 / 10 (Sụt tốc $2-5\%$, trôi xe) | 7.0 / 10 (Ước lượng từ thông, sai số $1\%$) | **9.5 / 10 (Sai số $< 0.1\%$, giữ tải tại 0 rpm)** |
| **Kiểm soát độ giật $\rho \le 2\text{ m/s}^3$ (25%)** | 5.0 / 10 (Khó uốn cong mượt mà) | 7.5 / 10 (Khá mượt nhưng còn trễ) | **9.5 / 10 (Khống chế chính xác S-curve 7 đoạn)** |
| **Mô men mở máy tần số thấp (20%)** | 4.0 / 10 (Yếu ở tần số $< 3\text{ Hz}$) | 8.0 / 10 ($150\%$ tại $0.5\text{ Hz}$) | **9.5 / 10 ($180 - 200\%$ ngay tại $0\text{ rpm}$)** |
| **Độ tin cậy & Chi phí bảo trì (15%)** | 9.0 / 10 (Rẻ nhất, bền cơ bản) | 8.0 / 10 (Không cần encoder) | **7.0 / 10 (Thêm card & cáp bọc kim encoder)** |
| **Độ tương thích môn học & Mô phỏng (10%)** | 9.0 / 10 (Quá đơn giản) | 7.0 / 10 (Trung bình) | **8.5 / 10 (Chuẩn đồ án chuyên sâu ngành ĐK&TĐH)** |
| **TỔNG ĐIỂM CÓ TRỌNG SỐ** | **5.75 / 10** | **7.40 / 10** | **8.90 / 10 (CHỌN CONCEPT C)** |

### Bước 3: Thiết lập sơ đồ ranh giới hệ thống (Boundary Diagram)
Phân định dứt khoát phạm vi thiết kế truyền động xe con:
* **Phạm vi trong hệ thống (In-Scope):**
  - Tủ điều khiển: Aptomat QF, Contactor KM, Biến tần VFD (thuật toán FOC), Braking Chopper, Điện trở hãm $R_h = 75\,\Omega$, Relay an toàn dừng khẩn cấp.
  - Hệ động lực & Chấp hành: Động cơ KĐB 3 pha lồng sóc $4.0\text{ kW}$ (4 cực, 1430 rpm, S3-40%), Khớp nối đàn hồi, Hộp giảm tốc bánh răng trụ 3 cấp ($i = 187$), Cụm 4 bánh xe $\phi 300\text{ mm}$ (2 bánh chủ động).
  - Cảm biến & Cơ cấu an toàn: Bộ mã hóa xung vòng quay Incremental Encoder (1024 ppr), Phanh cơ điện từ thường đóng (Fail-safe brake), Công tắc hành trình 2 cấp biên ray.
* **Phạm vi ngoài hệ thống (Out-of-Scope):**
  - Cơ cấu nâng hạ cáp tải (động cơ nâng, tang cuốn cáp, móc cẩu, tải treo $Q = 12,222\text{ kg}$).
  - Kết cấu cơ khí dầm cầu trục, ray thép đặt trên dầm, cữ chặn cao su giảm chấn cuối ray.
  - Hệ thống camera thị giác máy tính chống lắc chủ động (bài toán này giải quyết bằng S-curve thuần túy).

### Bước 4: Thiết lập biểu đồ tham số Six Sigma P-Diagram
```mermaid
flowchart LR
    subgraph Inputs ["TÍN HIỆU VÀO (Signals)"]
        S1["Tốc độ đặt: v_ref = 0 -> 0.12 m/s"]
        S2["Lệnh chuyển hướng: FWD / REV"]
        S3["Tín hiệu dừng an toàn: E-Stop, LS"]
    end

    subgraph Noise ["5 YẾU TỐ NHIỄU (Noise)"]
        N1["Tải dao động: Q = 0 đến 12,222 kg"]
        N2["Ma sát biến thiên: Ray ẩm, mu = 0.15 - 0.25"]
        N3["Áp lưới dao động: 380V +/- 10%"]
        N4["Nhiệt độ motor: 20°C - 100°C đổi Rs, Rr"]
        N5["Lắc con lắc tải treo cáp L <= 12m"]
    end

    subgraph Control ["7 YẾU TỐ ĐIỀU KHIỂN (Controls)"]
        C1["Cấu trúc RFOC tựa từ thông rotor"]
        C2["PI dòng điện (Tối ưu độ lớn MO)"]
        C3["PI tốc độ + Pre-filter (Tối ưu đối xứng SO)"]
        C4["Bộ tạo quỹ đạo S-curve 7 đoạn (rho, a)"]
        C5["Điện trở xả Rh = 75 Ohm & ngưỡng DC 760V"]
        C6["Trễ mở/đóng phanh cơ điện từ 0.2s/0.3s"]
        C7["Hộp số 3 cấp i = 187, D_bx = 300 mm"]
    end

    subgraph Plant ["HỆ TRUYỀN ĐỘNG XE CON"]
        SYS["Biến tần FOC + Động cơ 4kW + Hộp số i=187 + Xe 12.4t"]
    end

    subgraph Outputs ["5 ĐẦU RA CHỈ TIÊU CTQ (Outputs)"]
        O1["CTQ-1: Gia tốc a_max <= 0.5 m/s² (PASS)"]
        O2["CTQ-2: Độ giật rho_max <= 2.0 m/s³ (PASS)"]
        O3["CTQ-3: Sai số tốc độ e_xl <= 5% (PASS)"]
        O4["CTQ-4: Thời gian dừng E-stop t_stop <= 2.0 s (PASS)"]
        O5["CTQ-5: Không trượt bánh xe a_max < psi * g (PASS)"]
    end

    Inputs --> Plant
    Noise -.-> Plant
    Control ==> Plant
    Plant --> Outputs
```

### Bước 5: Chuẩn hóa bộ 18 yêu cầu kỹ thuật đo lường được (SRS Baseline A)
* **Yêu cầu chức năng (Functional - F):**
  - **SRS-F01:** Hệ thống *phải* kéo chuyển động tịnh tiến xe con đạt vận tốc định mức $v_{\max} = 0.12\text{ m/s} \pm 2\%$.
  - **SRS-F02:** Hệ thống *phải* đảo chiều quay êm dịu theo lệnh FWD/REV không gây giật quá ngưỡng cho phép.
  - **SRS-F03:** Biến tần *phải* thực hiện điều khiển vector tựa từ thông rotor gián tiếp (RFOC) vòng kín có phản hồi encoder.
  - **SRS-F04:** Hệ thống *phải* duy trì tốc độ không đổi khi tải biến thiên từ $0\%$ đến $100\%$ ($12,222\text{ kg}$).
  - **SRS-F05:** Hệ thống *phải* giới hạn gia tốc $a \le 0.5\text{ m/s}^2$ (chọn $0.4\text{ m/s}^2$) và độ giật $\rho \le 2.0\text{ m/s}^3$ (chọn $1.5\text{ m/s}^3$).
  - **SRS-F06:** Hệ thống *phải* tiêu tán an toàn động năng hãm qua điện trở $R_h = 75\,\Omega$ khi điện áp DC-bus vượt $760\text{V}$.
  - **SRS-F07:** Hệ thống *phải* có dải tốc độ bò (Creep speed) ở mức $10\% v_{\max}$ ($0.012\text{ m/s}$) khi định vị điểm dừng.
  - **SRS-F08:** Động cơ *phải* giữ mô men đầy đủ tại $0\text{ rpm}$ trong tối thiểu $0.3\text{ s}$ trước khi phanh cơ kẹp chặt.
* **Yêu cầu logic & Khí cụ (Logic - L):**
  - **SRS-L01:** Hệ thống *phải* tuân thủ chu trình tuần tự phanh cơ: mở phanh khi động cơ đã kích từ đủ ($0.2\text{ s}$) và đóng phanh khi tốc độ giảm về $< 2\text{ rpm}$.
  - **SRS-L02:** Hệ thống *phải* xử lý tín hiệu công tắc hành trình 2 cấp: cấp 1 giảm tốc về tốc độ bò; cấp 2 ngắt an toàn trước cữ chặn $0.3\text{ m}$.
  - **SRS-L03:** Hệ thống *phải* có liên khóa an toàn ngăn cấp lệnh chạy khi cửa cabin/sàn dầm cầu đang mở.
* **Yêu cầu an toàn & Tiêu chuẩn (Safety - S):**
  - **SRS-S01:** Hệ thống *phải* thực hiện dừng khẩn Stop Category 0 (ngắt cứng STO và phanh cơ đóng lập tức) khi nhấn nút E-Stop.
  - **SRS-S02:** Hệ thống *phải* thực hiện dừng khẩn Stop Category 1 (hãm nhanh bằng biến tần trong $1.5\text{ s}$ rồi mới đóng phanh) khi vi phạm hành trình nhẹ.
  - **SRS-S03:** Hệ thống *phải* tự ngắt nguồn bảo vệ khi xảy ra quá tải ($> 150\%$), quá áp ($> 800\text{V}$), hoặc mất pha nguồn.
  - **SRS-S04:** Tủ điện và mạch lực *phải* tuân thủ nghiêm ngặt tiêu chuẩn an toàn thiết bị nâng TCVN 4244:2005 và IEC 60204-1.
* **Yêu cầu chất lượng & Hiệu năng (Performance - P):**
  - **SRS-P01:** Sai số tốc độ xác lập $e_{xl}$ *không được vượt quá* $5\%$ định mức ở mọi dải tải trọng.
  - **SRS-P02:** Độ quá điều chỉnh tốc độ $\sigma\%$ *không được vượt quá* $10\%$ trong quá trình khởi động đầy tải.
  - **SRS-P03:** Thời gian dừng khẩn cấp từ vận tốc định mức đến khi đứng yên hoàn toàn *phải nhỏ hơn* $2.0\text{ s}$.

---

## 4. Vì sao (Why)
* **Bản chất kỹ thuật của việc chọn FOC vòng kín (Concept C):**
  - Cầu trục chở tải treo nặng $12.44\text{ tấn}$ với cáp treo dài tới $12\text{ m}$. Nếu dùng biến tần V/f (vòng hở), động cơ không sinh đủ mô men ở tần số thấp ($0 - 3\text{ Hz}$). Khi nhả phanh cơ, xe con sẽ bị giật khựng hoặc trôi tự do gây nguy hiểm nghiêm trọng.
  - FOC vòng kín tách biệt hoàn toàn kênh điều khiển từ thông ($i_d$) và kênh mô men ($i_q$), cho phép sinh $180 - 200\%$ mô men định mức ngay tại $0\text{ rpm}$, giúp quá trình đóng/mở phanh cơ diễn ra êm ái tuyệt đối.
* **Bản chất của việc khống chế gia tốc $a$ và độ giật $\rho$ (S-curve):**
  - Tần số dao động riêng của con lắc tải treo cáp dài $h = 12\text{ m}$ là $\omega_n = \sqrt{g/L} = \sqrt{9.81/12} \approx 0.904\text{ rad/s}$ (chu kỳ lắc $T_0 \approx 6.95\text{ s}$).
  - Gia tốc đột ngột dạng hình thang ($\rho = \infty$) sẽ kích thích dao động lắc mạnh của móc tải. Bằng việc khống chế độ giật $\rho \le 1.5\text{ m/s}^3$ và thời gian tăng tốc $t_a = 0.567\text{ s} \ll T_0$, phổ năng lượng của quá trình khởi động hoàn toàn nằm ngoài vùng tần số cộng hưởng, giúp xe con chạy êm mà móc tải không bị lắc lư.
* **Giải pháp thay thế và lý do bác bỏ:**
  - *Dùng biến tần Vector vòng hở (SVC):* Tiết kiệm được cảm biến encoder nhưng tại dải tốc độ cực thấp ($< 1\text{ Hz}$), mô hình quan sát từ thông bị sai lệch do sụt áp trên điện trở stator $R_s$, không đảm bảo kiểm soát độ giật $\rho$.

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 01
* Bản phân tích 4 góc phần tư chứng minh rõ ràng sự cần thiết của cụm xả hãm điện trở $R_h = 75\,\Omega$.
* Ma trận ICE chấm điểm thuyết phục Concept C đạt $8.90 / 10$ điểm.
* P-Diagram xác lập mối liên kết chặt chẽ giữa 7 yếu tố điều khiển và 5 chỉ tiêu CTQ.
* 18 câu yêu cầu kỹ thuật SRS Baseline A là cơ sở thiết kế trực tiếp cho Bước 02 và lập ma trận RTM tại Bước 06.

### Lỗi thường gặp của sinh viên
1. **Xem nhẹ vai trò của hãm tái sinh (Góc II & IV):**
   Nhiều đồ án chỉ tập trung tính công suất kéo mà quên tính toán năng lượng hãm xả, dẫn đến bỏ quên cụm Braking Chopper và điện trở $R_h$. Khi xe con tải nặng giảm tốc, biến tần sẽ lập tức báo lỗi quá áp DC-bus (Overvoltage Fault) và mất kiểm soát.
2. **Nhầm lẫn giữa gia tốc ($a$) và độ giật ($\rho$):**
   Gia tốc là đạo hàm bậc 1 của vận tốc ($a = \text{d}v/\text{d}t$, đơn vị $\text{m/s}^2$). Độ giật là đạo hàm bậc 2 của vận tốc ($\rho = \text{d}a/\text{d}t$, đơn vị $\text{m/s}^3$). Độ giật quyết định độ êm dịu cơ khí; gia tốc thuần túy không thể triệt tiêu được sốc cơ khí nếu độ giật là vô cùng (bước nhảy gia tốc đột ngột).
3. **Viết yêu cầu chung chung, không đo lường được:**
   Viết yêu cầu kiểu "Hệ thống phải chạy êm và an toàn" sẽ bị hội đồng trừ điểm nặng vì không thể kiểm chứng. Cần viết chuẩn định lượng như SRS-F05: "$a \le 0.5\text{ m/s}^2, \rho \le 2.0\text{ m/s}^3$".

---

## Tóm tắt 5 dòng để hiểu
1. Cơ cấu xe con là phụ tải phản kháng thuần túy, vận hành trên cả 4 góc phần tư và bắt buộc phải có cụm xả hãm $R_h$ để tiêu tán năng lượng khi giảm tốc.
2. Ma trận ICE lựa chọn phương án điều khiển Vector FOC vòng kín có Encoder (đạt $8.9/10$ điểm) để đảm bảo giữ mô men tại $0\text{ rpm}$ và khống chế độ giật.
3. Boundary Diagram phân định rạch ròi phạm vi thiết kế truyền động xe con, loại bỏ cơ cấu nâng hạ và kết cấu dầm cầu ra khỏi In-Scope.
4. Biểu đồ P-Diagram định hình 5 chỉ tiêu CTQ then chốt: gia tốc $a \le 0.4\text{ m/s}^2$, độ giật $\rho \le 1.5\text{ m/s}^3$, sai số $e_{xl} \le 5\%$, dừng khẩn $t_{stop} \le 2\text{ s}$, không trượt bánh.
5. Bộ 18 yêu cầu kỹ thuật SRS Baseline A đo lường được theo chuẩn IEEE 29148 thiết lập chuẩn mực nghiệm thu cho toàn bộ dự án.

---

## Tự kiểm tra
- [x] Đã giải thích rõ bản chất phụ tải phản kháng và hoạt động 4 góc phần tư chưa? *(Đúng: Góc I/III chạy động cơ, Góc II/IV hãm xả điện trở)*.
- [x] Ma trận ICE đã có trọng số và luận cứ kỹ thuật thuyết phục cho FOC vòng kín chưa? *(Đúng: đạt 8.90 điểm nhờ giữ mô men tại 0 rpm)*.
- [x] Boundary Diagram đã bóc tách rõ In-Scope và Out-of-Scope chưa? *(Đúng: dầm cầu và nâng hạ nằm ngoài In-Scope)*.
- [x] P-Diagram đã cập nhật đúng thông số đã chốt ($i = 187, D_{bx} = 300\text{ mm}, R_h = 75\,\Omega$) chưa? *(Đúng: khớp 100% với SSoT)*.
- [x] Toàn bộ 18 câu yêu cầu kỹ thuật đã có mã ID và viết đúng chuẩn Shall statement chưa? *(Đúng: SRS-F01 đến P03)*.
