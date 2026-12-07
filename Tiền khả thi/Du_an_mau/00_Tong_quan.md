# 00. TỔNG QUAN DỰ ÁN & BẢN ĐỒ KỸ THUẬT HỆ THỐNG (SE)

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Nhóm thực hiện:** 6 thành viên (Mô hình Cross-Functional Team - CFT, Nhóm 8.5-EMG)  
**Trạng thái tài liệu:** Baseline A - Frozen (Đã khóa kỹ thuật)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Đề bài tập dài môn Thiết kế Truyền động điện với tham số khuyết $x = 2$ ($Q = 12,222\text{ kg}$, $m_{nh} = 222\text{ kg}$, $h = 12\text{ m}$, $v_{\max} = 0.12\text{ m/s}$, $a_{\max} \le 0.5\text{ m/s}^2$, $\rho_{\max} \le 2.0\text{ m/s}^3$, nguồn 3 pha $380\text{V}/50\text{Hz}$, chế độ $S3$).
  - Bộ tiêu chuẩn kỹ thuật thiết bị nâng: TCVN 4244:2005, FEM 1.001, IEC 60034-1, IEC 60204-1.
* **Đầu ra:**
  - Bản đồ luồng kỹ thuật hệ thống (SE Roadmap) theo V-model và các cổng kiểm duyệt (Milestone Gates).
  - Ma trận phân công trách nhiệm RACI cho nhóm 6 người (3 phân nhóm nhỏ).
  - Bảng thông số đề bài gốc đối chiếu và Bảng giả định kỹ thuật chung đã khóa (Single Source of Truth - SSoT).
  - Định nghĩa rõ ranh giới hệ thống:
    - *In-Scope:* Động cơ không đồng bộ (IM), biến tần (VFD), điện trở xả hãm ($R_h$), hộp giảm tốc, cụm bánh xe xe con, encoder, cảm biến, mạch logic phanh cơ và mạch an toàn dừng khẩn.
    - *Out-of-Scope:* Cơ cấu nâng hạ cáp tải, dầm chính cầu trục, ray dẫn hướng mặt sàn, hệ thống chống lắc chủ động bằng camera/cảm biến góc lắc.

```mermaid
flowchart TD
    subgraph PreA ["Giai đoạn 0: Tiền khả thi (Pre-Phase A)"]
        M0["Tiếp nhận đề bài (x=2)<br>Q=12,222 kg; v=0.12 m/s"] --> MCR{"Cổng MCR<br>Chọn Concept C (FOC + IM)"}
    end

    subgraph PhaseA ["Giai đoạn 1: Phân tích yêu cầu (Phase A)"]
        MCR --> SRR{"Cổng SRR<br>Khóa PRD v3.0 & 18 Shall SRS"}
        SRR --> BDiag["Boundary Diagram & P-Diagram"]
        SRR --> SSoT["Bảng Giả định Kỹ thuật SSoT"]
    end

    subgraph PhaseB ["Giai đoạn 2: Thiết kế kiến trúc & Chi tiết (Phase B/C)"]
        SSoT --> PDR{"Cổng PDR<br>Duyệt BOM & Kiến trúc"}
        PDR --> HW["Phần cứng: Phụ tải S3, Động cơ 4kW,<br>Hộp số i=187, Biến tần 5.5kW, Rh=75Ω"]
        PDR --> CTRL["Điều khiển: 14 tham số FOC,<br>PI dòng (MO), PI tốc độ (SO), S-Curve"]
        PDR --> LOGIC["Logic & An toàn: FSM 6 trạng thái,<br>Tuần tự phanh, IEC 60204-1 Stop Cat 0/1"]
    end

    subgraph PhaseD ["Giai đoạn 3: Tích hợp & Kiểm chứng (Phase D)"]
        HW & CTRL & LOGIC --> CDR{"Cổng CDR<br>Khóa thiết kế chi tiết"}
        CDR --> SIM["Mô phỏng Simulink / Python<br>Kiểm thử 3 kịch bản ép tải CTQ"]
        SIM --> DVP["Nghiệm thu DVP&R L0 (PASS 100%)"]
    end

    subgraph PhaseE ["Giai đoạn 4: Đóng gói & Báo cáo (Phase E)"]
        DVP --> TRR{"Cổng TRR<br>Sẵn sàng bảo vệ"}
        TRR --> DOC["Thuyết minh Word 5 chương & Slide 18 trang"]
    end
```

---

## 2. Phương pháp (Method)
* **Kỹ thuật hệ thống (Systems Engineering - SE) theo chuẩn NASA / INCOSE:**
  - Tiếp cận hệ thống từ trên xuống (Top-down decomposition) và tích hợp kiểm chứng từ dưới lên (Bottom-up verification).
  - Quản lý chất lượng qua các cổng xét duyệt bắt buộc:
    - **MCR (Mission Concept Review):** Đánh giá khả thi sơ bộ và chọn phương án truyền động.
    - **SRR (System Requirements Review):** Khóa tập yêu cầu chức năng, phi chức năng và bảng giả định.
    - **PDR (Preliminary Design Review):** Phê duyệt sơ bộ kiến trúc phần cứng và bảng BOM.
    - **CDR (Critical Design Review):** Khóa thiết kế chi tiết (thuật toán điều khiển, logic an toàn, tham số).
    - **TRR (Test Readiness Review):** Đánh giá kết quả mô phỏng nghiệm thu DVP&R trước khi đóng gói báo cáo.
* **Nguyên tắc "Nguồn sự thật duy nhất" (Single Source of Truth - SSoT):**
  - Toàn bộ 6 thành viên và tất cả các tài liệu (từ 00 đến 08) dùng chung một bộ thông số gốc và công thức tính. Không cho phép bất kỳ phân nhóm nào tự ý đổi số liệu độc lập.

---

## 3. Cách làm (How)

### Bước 1: Đối chiếu số liệu đề bài gốc ($x = 2$)
Theo đề bài gốc `De bai tap dai 2023.1 1.pdf`, số liệu với $x = 2$:
* Tải trọng nâng danh định: $Q = 12,222\text{ kg}$ ($1x,xxx\text{ kg}$).
* Khối lượng cụm nâng hạ: $m_{nh} = 222\text{ kg}$ ($2xx\text{ kg}$).
* Chiều cao nâng danh định: $h = 12\text{ m}$ ($1x\text{ m}$).
* Vận tốc di chuyển định mức: $v_{\max} = 0.12\text{ m/s}$ ($0.1x\text{ m/s}$).
* Giới hạn gia tốc động học: $a_{\max} \le 0.5\text{ m/s}^2$.
* Giới hạn độ giật động học: $\rho_{\max} \le 2.0\text{ m/s}^3$.
* Lưới điện công nghiệp: 3 pha $380\text{V} \pm 10\%, 50\text{Hz}$. Chế độ làm việc ngắn hạn lặp lại $S3$.

### Bước 2: Thiết lập Bảng Giả định Kỹ thuật SSoT Đã Khóa
Tra cứu từ `TRA_CUU_BROWSER.md` (chuẩn TCVN 4244, FEM 1.001, IEC 60034-1, Simscape Preset):

| STT | Thông số kỹ thuật | Ký hiệu | Giá trị chọn | Đơn vị | Cơ sở kỹ thuật / Nguồn tra cứu | Trạng thái |
| :---: | :--- | :---: | :---: | :---: | :--- | :---: |
| 1 | **Tổng khối lượng tịnh tiến** | $M_{tong}$ | **$12,444$** | kg | $M_{tong} = Q + m_{nh} = 12,222 + 222$. Bám sát đề bài, không tự cộng thêm khung xe | **Đã khóa (Frozen)** |
| 2 | **Đường kính bánh xe di chuyển** | $D_{bx}$ | **$300$** | mm | Tải trọng trục $\approx 3.1\text{ tấn/bánh}$, tiêu chuẩn TCVN 4244 / DIN 15070 | **Đã khóa (Frozen)** |
| 3 | **Số bánh xe & bánh chủ động** | $z_{bx}$ | **4 (2 chủ động)** | - | 2 bánh dẫn động đồng trục qua hộp giảm tốc trục chung | **Đã khóa (Frozen)** |
| 4 | **Cánh tay đòn ma sát lăn** | $f$ | **$0.5$** | mm | Cặp tiếp xúc bánh thép đúc - ray thép phẳng (TRA_CUU_BROWSER mục 1) | **Đã khóa (Frozen)** |
| 5 | **Đường kính ngỗng trục bánh xe** | $d$ | **$60$** | mm | Tiêu chuẩn ngỗng trục bánh xe $\phi 300\text{ mm}$ (TCVN 4244) | **Đã khóa (Frozen)** |
| 6 | **Hệ số ma sát ổ lăn** | $\mu_{ol}$ | **$0.015$** | - | Ổ lăn đỡ chặn ngỗng trục bôi trơn mỡ (TRA_CUU_BROWSER mục 1) | **Đã khóa (Frozen)** |
| 7 | **Hệ số cản phụ gờ ray** | $k_r$ | **$1.5$** | - | Hệ số cản do gờ bánh cọ má ray khi xe chạy lệch (chuẩn công nghiệp) | **Đã khóa (Frozen)** |
| 8 | **Hệ số cản riêng tổng hợp** | $w_0$ | **$0.0095$** | - | $w_0 = k_r \frac{2f + \mu_{ol} d}{D_{bx}} = 1.5 \frac{2(0.5) + 0.015(60)}{300} = 9.5\text{ kG/t}$ | **Đã khóa (Frozen)** |
| 9 | **Hiệu suất tổng cơ cấu** | $\eta_{cc}$ | **$0.90$** | - | $\eta_{cc} = \eta_{hgt} \cdot \eta_{kn} \cdot \eta_{bx} = 0.94 \cdot 0.98 \cdot 0.98 \approx 0.90$ | **Đã khóa (Frozen)** |
| 10 | **Động cơ KĐB 3 pha lồng sóc** | $P_{dm}$ | **$4.0$** | kW | 4 cực, $1430\text{ rpm}, 8.4\text{ A}$, chế độ $S3 - 40\%$, Preset chuẩn Simscape | **Đã khóa (Frozen)** |
| 11 | **Tỷ số truyền hộp giảm tốc** | $i$ | **$187$** | - | Hộp bánh răng trụ 3 cấp ($n_{bx} \approx 7.64\text{ rpm} \implies v_{thuc} = 0.1201\text{ m/s}$) | **Đã khóa (Frozen)** |
| 12 | **Công suất định mức Biến tần** | $P_{inv}$ | **$5.5$** | kW | Dòng định mức $12.5\text{ A}$ (Heavy Duty), quá tải $150\%/60\text{s}, 200\%/3\text{s}$ | **Đã khóa (Frozen)** |
| 13 | **Điện trở hãm xả DC-bus** | $R_h$ | **$75\,\Omega\ -\ 2\text{kW}$** | - | $R_{min} = 63.3\,\Omega \le 75\,\Omega \le R_{max} = 107\,\Omega$, ngưỡng mở chopper $760\text{V}$ | **Đã khóa (Frozen)** |
| 14 | **Hành trình xe con** | $L_{xc}$ | **$15$** | m | GIẢ ĐỊNH – công nghệ (khẩu độ dầm cầu $18\text{ m}$, chu kỳ $T_{ck} = 300\text{ s} \le 10\text{p}$) | Giả định hợp lý |

### Bước 3: Phân công trách nhiệm nhóm 6 người (Ma trận RACI)
* **Nhóm 1 – Phần cứng & Logic (HW & Logic):**
  - *Đặng Nguyên Bình (MSSV: 20231937) – PE-HW:* Phụ trách tính động lực học, chọn Động cơ 4kW, Hộp số $i=187$, Biến tần 5.5kW, Điện trở $R_h$, bảng BOM. **[R]**
  - *Nguyễn Bá Hưng (MSSV: 20232107) – PE-Logic:* Phụ trách biểu đồ phụ tải $M_c(t)$, FSM 6 trạng thái, dừng khẩn IEC 60204-1, tuần tự phanh cơ, quỹ đạo S-curve. **[R]**
* **Nhóm 2 – Điều khiển & Kiểm thử (Control & Test):**
  - *Trần Đỗ Khải (MSSV: 20232131) – PE-Control:* Phụ trách cấu trúc FOC vòng kín, 14 tham số động cơ, chỉnh định PI dòng (MO) và PI tốc độ (SO). **[R]**
  - *Phạm Văn Hưng (MSSV: 20232109) – QE-Sim:* Phụ trách DVP&R L0, mô hình Simulink/Python, chạy 3 kịch bản ép tải kiểm chứng CTQ ($a, \rho, v, t_{stop}$). **[R]**
* **Nhóm 3 – Quản trị Kỹ thuật hệ thống & Hồ sơ (PM/SE & Doc Lead):**
  - *Nghiêm Trọng Đông (MSSV: 20232001) – PM/SE Lead:* Quản trị tổng thể, giữ SSoT, chủ trì các cổng xét duyệt MCR, SRR, PDR, CDR, TRR. **[A/R]**
  - *Nguyễn Hải Trung (MSSV: 20232344) – Tech Writer:* Soạn thảo PRD v3.0, 18 Shall SRS, Ma trận RTM, quy chuẩn Thuyết minh Word và Slide báo cáo. **[R/S]**

---

## 4. Vì sao (Why)
* **Bản chất kỹ thuật:**
  - Một hệ thống truyền động điện công nghiệp không đơn thuần là một động cơ nối với tải, mà là sự tích hợp chặt chẽ giữa Cơ khí (bánh xe, ray, hộp số), Điện lực (lưới điện, biến tần, điện trở xả), Điều khiển tự động (FOC, PI, S-curve) và An toàn (phanh cơ fail-safe, liên khóa dừng khẩn).
  - Áp dụng phương pháp SE giúp định hình rõ ràng yêu cầu trước khi bắt tay tính toán, ngăn chặn việc thiết kế "mò mẫm" hoặc thay đổi thông số tùy tiện.
* **Vì sao cần nguyên tắc SSoT:**
  - Nếu không có SSoT, nhóm Phần cứng tính chọn động cơ dựa trên $M_{tong} = 15\text{ tấn}$ (tự cộng khung xe), trong khi nhóm Điều khiển mô phỏng với $M_{tong} = 12.2\text{ tấn}$, dẫn đến bộ thông số PI tính ra không triệt tiêu được sai số, mô hình mô phỏng bị mất ổn định.
* **Giải pháp thay thế và lý do bác bỏ:**
  - *Cách làm cũ:* Mỗi sinh viên làm một chương riêng lẻ rồi ghép lại vào đêm trước ngày nộp. Kết quả là ký hiệu mỗi chương một kiểu, công suất động cơ ở thuyết minh không khớp với tham số trong Simulink, dẫn đến điểm kém khi bị hội đồng hỏi chéo.

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 00
* Đã thiết lập được một bản đồ luồng SE hoàn chỉnh với 5 cổng kiểm duyệt.
* Toàn bộ 14 thông số kỹ thuật then chốt đã được lượng hóa, có cơ sở tiêu chuẩn tra cứu rõ ràng và đã được khóa cứng.
* Ma trận RACI đã định danh chính xác 6 thành viên với trách nhiệm không chồng chéo.

### Lỗi thường gặp của sinh viên
1. **Lẫn lộn chiều cao nâng ($h=12\text{ m}$) và quãng đường di chuyển ($L_{xc}$):**
   Nhiều bạn lấy $h = 12\text{ m}$ để tính công suất xe con chạy dốc hoặc tính thời gian di chuyển, trong khi chiều cao nâng thuộc cơ cấu nâng (*Out-of-Scope* của xe con). Ở xe con, chiều cao nâng chỉ dùng để kiểm tra tần số lắc riêng của dây treo tải ($T_0 = 2\pi\sqrt{L/g} \approx 6.95\text{ s}$).
2. **Tự ý cộng thêm khối lượng khung xe con khi đề không yêu cầu:**
   Đề bài đã cho cụ thể $Q$ và $m_{nh}$. Tự ý giả định thêm khung xe $2 - 3\text{ tấn}$ sẽ làm sai lệch đáp số giải tích so với đáp án chấm của giảng viên.
3. **Ký hiệu không nhất quán:**
   Chương 1 gọi tốc độ là $v$, chương 2 gọi là $V$, chương 3 mô phỏng lại gọi $\omega$. Cần chuẩn hóa: vận tốc dài là $v$ (m/s), tốc độ góc là $\omega$ (rad/s), tốc độ quay là $n$ (rpm).

---

## Tóm tắt 5 dòng để hiểu
1. Dự án thiết kế hệ truyền động xe con cầu trục $12.44\text{ tấn}$ ($x=2$) vận hành ở vận tốc $0.12\text{ m/s}$ theo phương pháp Kỹ thuật hệ thống (SE).
2. Quy trình kiểm soát chất lượng gồm 5 cổng xét duyệt (MCR $\to$ SRR $\to$ PDR $\to$ CDR $\to$ TRR) kết hợp mô hình V-model.
3. Nhóm 6 thành viên phân chia theo mô hình CFT với ma trận RACI rõ ràng: 2 phần cứng/logic, 2 điều khiển/mô phỏng, 2 quản trị/hồ sơ.
4. Bảng thông số kỹ thuật SSoT đã được khóa cứng: Động cơ $4\text{ kW}$ 4 cực, Hộp số $i=187$, Biến tần $5.5\text{ kW}$ HD, Điện trở $75\,\Omega$.
5. Ranh giới hệ thống được phân lập rành mạch: cơ cấu nâng hạ cáp tải là Out-of-Scope, chỉ dùng chiều dài cáp để kiểm tra chống cộng hưởng lắc tải.

---

## Tự kiểm tra
- [x] Đã đối chiếu đúng tham số khuyết $x = 2$ từ đề gốc chưa? *(Đúng: $Q=12,222\text{ kg}$, $m_{nh}=222\text{ kg}$, $h=12\text{ m}$, $v=0.12\text{ m/s}$)*.
- [x] Bảng RACI đã phân rõ ai chịu trách nhiệm tối cao [A] và ai thực hiện [R] chưa? *(Đúng: PM Nghiêm Trọng Đông giữ quyền A)*.
- [x] Các thông số kỹ thuật đã có nguồn tra cứu tiêu chuẩn (TCVN, FEM, IEC) chưa? *(Đúng: ghi rõ trong bảng SSoT)*.
- [x] Đã đánh dấu rõ ràng giả định nào là giả định công nghệ chưa? *(Đúng: $L_{xc} = 15\text{ m}$ là giả định công nghệ)*.
- [x] Cấu trúc tài liệu đã tuân thủ đúng 5 mục chuẩn và kết thúc bằng 2 mục tóm tắt / tự kiểm tra chưa? *(Đúng)*.
