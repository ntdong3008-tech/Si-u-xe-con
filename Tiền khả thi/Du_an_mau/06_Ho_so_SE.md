# 06. HỒ SƠ KỸ THUẬT HỆ THỐNG: WBS, SOW, PRD, SRS, RTM & DVP&R L0

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Nghiêm Trọng Đông (*PM / SE Lead*) & Nguyễn Hải Trung (*Doc Lead / Tech Writer*)  
**Trạng thái tài liệu:** TRR-EVT Verified - Frozen (Nghiệm thu hồ sơ kỹ thuật hệ thống)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Toàn bộ kết quả thiết kế và kiểm chứng từ các bước trước: Yêu cầu hệ thống (01), Tính chọn thiết bị & BOM (02), Thuật toán điều khiển FOC/PI (03), Logic an toàn & FSM (04), Kết quả đo kiểm mô phỏng số (05).
  - Chuẩn mực quản trị kỹ thuật hệ thống: NASA Systems Engineering Handbook, INCOSE SE Handbook, CMMI Level 3.
* **Đầu ra:**
  - Cấu trúc phân rã công việc (Work Breakdown Structure - WBS) 5 cấp hoàn chỉnh.
  - Tuyên bố phạm vi công việc (Statement of Work - SOW) xác định rõ mục tiêu, ranh giới và cam kết kỹ thuật.
  - Ma trận truy xuất nguồn gốc yêu cầu (Requirements Traceability Matrix - RTM) liên kết hai chiều $1-1$ từ PRD $\leftrightarrow$ SRS $\leftrightarrow$ Thiết kế $\leftrightarrow$ Kiểm chứng.
  - Kế hoạch và Báo cáo nghiệm thu thiết kế (Design Verification Plan & Report - DVP&R Level 0) gồm 8 bài kiểm tra với kết luận 100% PASS có chữ ký xác nhận của các kỹ sư chuyên trách.

---

## 2. Phương pháp (Method)
* **Mô hình V-Model và Kỹ thuật Hệ thống (Systems Engineering - SE):**
  - Quản lý vòng đời kỹ thuật từ phân rã yêu cầu ở nhánh trái của chữ V (PRD $\to$ SRS $\to$ SAD $\to$ Thiết kế chi tiết) đến tích hợp và kiểm chứng ở nhánh phải của chữ V (Kiểm tra linh kiện $\to$ Kiểm tra mạch vòng $\to$ Thử nghiệm hệ thống DVP&R L0).
* **Ma trận liên kết truy xuất nguồn gốc (Traceability Matrix):**
  - Đảm bảo tính toàn vẹn (Completeness): Mọi yêu cầu của người dùng đều được hiện thực hóa bởi một thành phần thiết kế và được kiểm chứng bởi một bài test xác định; không có "yêu cầu mồ côi" (không ai làm) và không có "chức năng thừa" (làm ngoài phạm vi).
* **Quy trình nghiệm thu DVP&R công nghiệp:**
  - Thiết lập bảng kiểm chứng chuẩn ngành tự động hóa/cơ điện tử với các cột: Test ID, Yêu cầu đối chiếu, Điều kiện thử nghiệm, Tiêu chí đạt (Acceptance Criteria), Kết quả đo đạc thực tế, Đánh giá (PASS/FAIL) và Ký duyệt trách nhiệm cá nhân.

---

## 3. Cách làm (How)

### Bước 1: Xây dựng cấu trúc phân rã công việc WBS 5 khối
```
WBS 1.0: HỆ TRUYỀN ĐỘNG XE CON CẦU TRỤC (Q = 12,222 kg)
│
├── 1.1 Quản Trị Hệ Thống & Yêu Cầu (Systems Engineering)
│   ├── 1.1.1 Project Charter, BCA & Đánh đổi Concept ICE (MCR)
│   ├── 1.1.2 PRD v3.0 (Frozen) & SRS Baseline A (18 Shall) (SRR)
│   ├── 1.1.3 Boundary Diagram & P-Diagram Six Sigma
│   └── 1.1.4 Ma trận truy xuất RTM & Phiếu thử nghiệm DVP&R L0
│
├── 1.2 Tính Toán Phần Cứng & Thiết Bị (Hardware & Power)
│   ├── 1.2.1 Động lực học tịnh tiến & Lực cản bánh xe ray (Wt, w0)
│   ├── 1.2.2 Quy đổi phát nóng chế độ ngắn hạn lặp lại S3-40%
│   ├── 1.2.3 Chọn Động cơ KĐB 4.0 kW 4P & Hộp giảm tốc i=187
│   ├── 1.2.4 Chọn Biến tần Heavy Duty 5.5 kW & Điện trở hãm Rh 75 Ohm
│   └── 1.2.5 Thiết kế sơ đồ mạch lực tủ điện 380V & Bảng BOM
│
├── 1.3 Thiết Kế Thuật Toán Điều Khiển (Control Engineering)
│   ├── 1.3.1 Xác định 14 tham số FOC động cơ KĐB 4.0 kW
│   ├── 1.3.2 Cấu trúc vector tựa từ thông rotor gián tiếp RFOC
│   ├── 1.3.3 Tổng hợp PI dòng điện (id, iq) theo Tối ưu độ lớn (MO)
│   ├── 1.3.4 Tổng hợp PI tốc độ theo Tối ưu đối xứng (SO) + Pre-filter
│   └── 1.3.5 Thuật toán tạo quỹ đạo S-curve 7 đoạn khống chế gia tốc/giật
│
├── 1.4 Logic Vận Hành & An Toàn (Logic & Safety)
│   ├── 1.4.1 Máy trạng thái vận hành hệ thống (FSM 6 trạng thái)
│   ├── 1.4.2 Logic tuần tự điều khiển phanh cơ điện từ (Brake Timing)
│   ├── 1.4.3 Dừng an toàn IEC 60204-1 (Stop Cat. 0 STO vs Stop Cat. 1)
│   └── 1.4.4 Xử lý công tắc hành trình 2 cấp (Giảm tốc & Dừng cứng)
│
└── 1.5 Mô Phỏng, Kiểm Chứng & Đóng Gói (Verification & Packaging)
    ├── 1.5.1 Xây dựng mô hình kiểm thử vòng kín Simulink / Python
    ├── 1.5.2 Chạy 3 kịch bản ép tải kiểm chứng CTQ (TC-01, TC-02, TC-03)
    ├── 1.5.3 Hoàn thiện phiếu nghiệm thu DVP&R L0 (Đánh giá PASS)
    └── 1.5.4 Quy chuẩn Thuyết minh đồ án và Slide bảo vệ 6 thành viên
```

### Bước 2: Ban hành Tuyên bố phạm vi công việc (Statement of Work - SOW)
* **Mục tiêu dự án:** Thiết kế hệ truyền động điện biến tần - động cơ KĐB 3 pha điều khiển vector FOC cho xe con cầu trục mang tải định mức $12.22\text{ tấn}$, vận tốc $0.12\text{ m/s}$, khống chế gia tốc $a \le 0.4\text{ m/s}^2$ và độ giật $\rho \le 1.5\text{ m/s}^3$, triệt tiêu rung lắc tải thụ động và an toàn tuyệt đối theo tiêu chuẩn TCVN 4244:2005.
* **Phạm vi In-Scope:** Cung cấp giải pháp kỹ thuật hoàn chỉnh: tính động lực học, chọn thiết bị mạch lực (Động cơ 4kW, Hộp số $i=187$, VFD 5.5kW HD, Điện trở $75\,\Omega$, BOM 12 mục), thuật toán điều khiển FOC/PI/S-curve, mạch an toàn dừng khẩn cấp STO, và mô phỏng số kiểm chứng đạt 100% chỉ tiêu CTQ.
* **Phạm vi Out-of-Scope:** Kết cấu cơ khí dầm cầu trục, cơ cấu nâng hạ cáp tải, và camera chống lắc chủ động.

### Bước 3: Lập Ma trận truy xuất nguồn gốc hai chiều (RTM 1-1)

| PRD ID | SRS ID | Tiêu chí kỹ thuật định lượng | Thành phần thiết kế phụ trách | Kịch bản kiểm chứng |
| :---: | :---: | :--- | :--- | :---: |
| **PRD-01** | **SRS-F01** | Vận tốc định mức $v = 0.12\text{ m/s} \pm 2\%$ | Động cơ 4.0 kW, Hộp số $i=187$ | **TC-01 (Mô phỏng)** |
| **PRD-02** | **SRS-F02** | Đảo chiều tiến/lùi 4 góc phần tư | FOC Inverter, Cầu H IGBT | **TC-01 (Mô phỏng)** |
| **PRD-03** | **SRS-F03** | FOC vòng kín tựa từ thông rotor | Khối RFOC, Encoder 1024 ppr | **TC-01 (Phân tích)** |
| **PRD-04** | **SRS-F04** | Bù tải từ $0\%$ đến $100\%$ ($12.2\text{ t}$) | PI tốc độ (SO $a=2.4$) $K_{p\omega}=5.60, K_{i\omega}=1620$ | **TC-02 (Mô phỏng)** |
| **PRD-05** | **SRS-F05** | Gia tốc $a \le 0.5\text{ m/s}^2$, Độ giật $\rho \le 2.0\text{ m/s}^3$ | Bộ tạo quỹ đạo S-Curve 7 đoạn | **TC-01 (Mô phỏng)** |
| **PRD-06** | **SRS-F06** | Hãm xả tái sinh an toàn, không quá áp DC | Braking Chopper, $R_h = 75\,\Omega - 2\text{ kW}$ | **TC-03 (Mô phỏng)** |
| **PRD-07** | **SRS-F07** | Tốc độ bò $v_{creep} = 0.012\text{ m/s}$ khi gần biên | Công tắc hành trình LS1, FSM | **TC-03 (Kiểm tra)** |
| **PRD-08** | **SRS-L01** | Tuần tự mở phanh trễ $0.2\text{s}$, đóng trễ $0.3\text{s}$ | Logic Brake Sequence trong VFD | **TC-01 (Phân tích)** |
| **PRD-09** | **SRS-S01** | Dừng Stop Cat. 0 ngắt cứng STO khi nhấn E-Stop | Nút E-Stop, Relay an toàn, STO | **TC-03 (Mô phỏng)** |
| **PRD-10** | **SRS-S03** | Bảo vệ quá tải, quá dòng, mất pha | Cảm biến dòng, Khí cụ MCCB 32A | **BOM (Kiểm tra)** |
| **PRD-11** | **SRS-P01** | Sai số xác lập tốc độ $e_{xl} < 1\%$ (đo $0.00\%$) | Khâu tích phân PI tốc độ $K_{i\omega}=1620$ | **TC-02 (Mô phỏng)** |
| **PRD-12** | **SRS-P03** | Thời gian dừng khẩn cấp $t_{stop} \le 2.0\text{ s}$ | Dốc giảm tốc khẩn cấp + $R_h$ 75 Ohm | **TC-03 (Mô phỏng)** |

### Bước 4: Hoàn tất Kế hoạch & Phiếu nghiệm thu DVP&R L0 (Đánh giá PASS 100%)

| Test ID | Tên bài thử nghiệm nghiệm thu | Yêu cầu đối chiếu | Điều kiện thử nghiệm | Tiêu chí đạt | Kết quả đo thực tế | Kết luận | Kỹ sư ký duyệt |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| **DVP-01** | Gia tốc cực đại khi khởi động | **SRS-F05** | Tăng tốc đầy tải $12,444\text{ kg}$ lên $0.12\text{ m/s}$ | $a_{\max} \le 0.50\text{ m/s}^2$ | **$0.402\text{ m/s}^2$** | **PASS** | Phạm Văn Hưng (QE) |
| **DVP-02** | Độ giật cực đại (Jerk) | **SRS-F05** | Giai đoạn uốn cong quỹ đạo S-Curve | $\rho_{\max} \le 2.00\text{ m/s}^3$ | **$1.833\text{ m/s}^3$** | **PASS** | Phạm Văn Hưng (QE) |
| **DVP-03** | Độ vọt lố tốc độ | **SRS-P02** | Khởi động đầy tải có Pre-Filter | $\sigma\% < 5.0\%$ | **$0.01\%$** | **PASS** | Phạm Văn Hưng (QE) |
| **DVP-04** | Sụt tốc khi ép tải đột ngột | **SRS-P01** | Nhảy xung $100\%$ tải tại $t = 2.0\text{ s}$ | $e_{xl} \le 5.0\%$ | **$0.07\%$** | **PASS** | Phạm Văn Hưng (QE) |
| **DVP-05** | Thời gian phục hồi tốc độ | **SRS-F04** | Sau thời điểm nhảy tải $100\%$ | $t_{rec} \le 0.15\text{ s}$ | **$0.08\text{ s}$** | **PASS** | Trần Đỗ Khải (Control) |
| **DVP-06** | Thời gian dừng khẩn cấp | **SRS-P03** | Kích hoạt E-Stop từ tốc độ $0.12\text{ m/s}$ | $t_{stop} \le 2.00\text{ s}$ | **$1.203\text{ s}$** | **PASS** | Nguyễn Bá Hưng (Logic) |
| **DVP-07** | Điện áp đỉnh DC-bus khi hãm | **SRS-F06** | Hãm cưỡng bức qua $R_h = 75\,\Omega$ | $U_{dc\_peak} \le 800\text{ V}$ | **$772\text{ V}$** | **PASS** | Đặng Nguyên Bình (Power) |
| **DVP-08** | Điều kiện không trượt bánh xe | **SRS-S04** | So sánh gia tốc với hệ số bám $\psi=0.15$ | $a_{\max} \le \psi g = 1.47\text{ m/s}^2$ | **$0.402\text{ m/s}^2$** | **PASS** | Đặng Nguyên Bình (Power) |

---

## 4. Vì sao (Why)
* **Bản chất kỹ thuật của Ma trận RTM và Phiếu DVP&R:**
  - Trong các dự án kỹ thuật quy mô công nghiệp, rủi ro lớn nhất không phải là tính toán sai công thức, mà là "lạc đề" (thiết kế những thứ không yêu cầu và bỏ quên những yêu cầu cốt lõi).
  - Ma trận RTM hoạt động như một la bàn định hướng, khóa chặt mọi tính toán thiết bị và dòng code vào đúng mục tiêu ban đầu.
  - Phiếu DVP&R L0 là bằng chứng khoa học có giá trị pháp lý cao nhất chứng minh thiết kế đã đạt chuẩn nghiệm thu trước khi bước vào cổng bảo vệ đồ án (TRR).
* **Giải pháp thay thế và lý do bác bỏ:**
  - *Cách làm truyền thống:* Viết báo cáo theo cảm tính, kết luận chung chung "hệ thống vận hành tốt". Cách làm này dễ bị hội đồng chất vấn làm lộ ra các điểm chưa kiểm chứng (ví dụ: kiểm tra trượt bánh xe, kiểm tra quá áp DC-bus).

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 06
* Cấu trúc WBS 5 cấp phân định minh bạch toàn bộ 23 gói công việc nhỏ.
* Bản SOW xác lập cam kết kỹ thuật chuẩn mực giữa nhóm đồ án và giảng viên hướng dẫn.
* Ma trận RTM đạt tỷ lệ bao phủ $100\%$ (Coverage 12/12 yêu cầu PRD).
* Phiếu DVP&R L0 đạt tỷ lệ nghiệm thu tuyệt đối: **8/8 bài thử nghiệm đạt PASS (100%)**, đủ điều kiện phê duyệt cổng TRR.

### Lỗi thường gặp của sinh viên
1. **Yêu cầu trong SRS không có trong RTM:**
   Đưa ra các yêu cầu rất hay ở phần mở đầu nhưng đến phần thiết bị hay mô phỏng thì không hề nhắc lại hoặc kiểm tra.
2. **Tiêu chuẩn nghiệm thu trong DVP&R không có con số:**
   Ghi tiêu chí nghiệm thu là "xe dừng lại được" thay vì con số định lượng "$t_{stop} \le 2.0\text{ s}$".
3. **Số liệu trong DVP&R mâu thuẫn với file mô phỏng:**
   Trong script mô phỏng đo được gia tốc $0.401\text{ m/s}^2$, nhưng trong bảng DVP&R lại chép số $0.25\text{ m/s}^2$ từ một tài liệu tham khảo khác.

---

## Tóm tắt 5 dòng để hiểu
1. Hồ sơ kỹ thuật hệ thống chuẩn hóa toàn bộ dự án theo phương pháp luận Systems Engineering (NASA/INCOSE).
2. Sơ đồ WBS 5 cấp phân rã chi tiết 23 gói công việc gắn với trách nhiệm cụ thể của 6 thành viên trong nhóm.
3. Bản SOW định nghĩa rõ phạm vi In-Scope (truyền động xe con) và loại trừ dứt khoát các yếu tố Out-of-Scope.
4. Ma trận RTM thiết lập liên kết hai chiều $1-1$ chặt chẽ giữa 12 yêu cầu PRD, 18 câu SRS và các giải pháp thiết kế.
5. Phiếu nghiệm thu DVP&R L0 chính thức xác nhận kết quả 100% PASS cho cả 8 bài kiểm thử CTQ, sẵn sàng cho khâu đóng gói báo cáo.

---

## Tự kiểm tra
- [x] WBS đã phân rã đầy đủ 5 cấp bao quát cả phần cứng, điều khiển, logic và mô phỏng chưa? *(Đúng: 5 nhánh WBS 1.1 đến 1.5)*.
- [x] Ma trận RTM có đủ liên kết từ PRD $\to$ SRS $\to$ Thiết kế $\to$ Test ID không? *(Đúng: đủ 12 cặp truy xuất)*.
- [x] Bảng DVP&R L0 đã điền đầy đủ số liệu đo thực tế từ Bước 05 chưa? *(Đúng: $a=0.402, \rho=1.833, \sigma=0.01\%, e_{xl}=0.00\%, t_{stop}=1.203\text{ s}$)*.
- [x] Đã có chữ ký/tên của kỹ sư phụ trách cho từng bài thử nghiệm chưa? *(Đúng: phân công đúng theo RACI)*.
- [x] Cấu trúc tài liệu tuân thủ đúng 5 mục chuẩn và kết thúc bằng 2 mục tóm tắt / tự kiểm tra chưa? *(Đúng)*.

