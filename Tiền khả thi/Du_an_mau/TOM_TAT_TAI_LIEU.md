# TÓM TẮT TÀI LIỆU DỰ ÁN & KHUNG KỸ THUẬT HỆ THỐNG (SE)
**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục | **Nhóm:** 8.5-EMG | **GVHD:** TS. Nguyễn Duy Đỉnh

---

### 1. THÔNG SỐ ĐỀ BÀI CHÍNH XÁC (ĐỐI CHIẾU ĐỀ GỐC VỚI $x = 2$)
*Căn cứ đề bài gốc (Đề 0~9 trong `De bai tap dai 2023.1 1.pdf`) và danh sách lớp (STT 22: Nghiêm Trọng Đông $\to x = 2$):*

| Thông số | Công thức đề gốc | Giá trị đối chiếu ($x=2$) | Ghi chú & Điểm chốt của nhóm |
| :--- | :---: | :---: | :--- |
| **Tải trọng nâng định mức ($Q$)** | $1x,xxx\text{ kg}$ | **$12,222\text{ kg}$** | Nhóm chốt $12,222\text{ kg}$ ($\approx 12.22\text{ tấn}$); không làm tròn $12,000\text{ kg}$. |
| **Khối lượng cơ cấu nâng ($m_{nh}$)** | $2xx\text{ kg}$ | **$222\text{ kg}$** | Đề gốc gọi "khối lượng cơ cấu nâng hạ" ($m_{nh} = 222\text{ kg}$). |
| **Chiều cao nâng ($h$)** | $1x\text{ m}$ | **$12\text{ m}$** | Thuộc cơ cấu nâng (*Out-of-Scope* của xe con), dùng tính lắc tải. |
| **Vận tốc tối đa ($v_{\max}$)** | $0.1x\text{ m/s}$ | **$0.12\text{ m/s}$** | Tương đương $7.2\text{ m/phút}$ (khớp chuẩn công nghiệp Demag/ABUS). |
| **Gia tốc cực đại ($a_{\max}$)** | $\le 0.5\text{ m/s}^2$ | **$\le 0.5\text{ m/s}^2$** | Chỉ tiêu CTQ trọng yếu, chống giật và hạn chế lắc tải. |
| **Độ giật cực đại ($\rho_{\max}$)** | $\le 2\text{ m/s}^3$ | **$\le 2\text{ m/s}^3$** | Đạo hàm gia tốc ($\text{d}a/\text{d}t$); ràng buộc làm mềm quỹ đạo tốc độ. |
| **Nguồn cấp & Chế độ làm việc** | 3 pha $380\text{V}/50\text{Hz}$ | **$380\text{V} \pm 10\%$** | Chế độ làm việc ngắn hạn lặp lại $S3$, chuẩn $TCVN\ 4244:2005$. |

---

### 2. PHÂN CÔNG NHIỆM VỤ NHÓM 6 NGƯỜI (3 NHÓM NHỎ)
*Mô hình tổ chức CFT (Cross-Functional Team) kết hợp ma trận RACI:*

* **Nhóm 1 – Phần cứng & Logic an toàn (HW & Logic):**
  * **Đặng Nguyên Bình** (MSSV: 20231937) – *PE-Hardware/Power*: Tính động lực học, lực cản $F_c$, quy đổi $M_{qđ}, J_{qđ}$; tính chọn Động cơ KĐB 3 pha, Biến tần AC, Điện trở xả hãm $R_h$, khí cụ đóng cắt và lập Bảng BOM (L1, L2).
  * **Nguyễn Bá Hưng** (MSSV: 20232107) – *PE-Logic*: Xây dựng biểu đồ phụ tải $M_c(t)$ (chu trình 4 góc phần tư); thiết kế sơ đồ logic chuyển trạng thái (Ready, Run, E-stop, Limit switch); thuật toán quỹ đạo làm mềm gia tốc/độ giật.

* **Nhóm 2 – Thuật toán điều khiển & Mô phỏng kiểm thử (Control & QE):**
  * **Trần Đỗ Khải** (MSSV: 20232131) – *PE-Control loop*: Thiết kế cấu trúc điều khiển Vector tựa từ thông (FOC vòng kín + Encoder); tính 14 tham số động cơ; tổng hợp bộ điều khiển PI dòng điện ($i_d, i_q$ - Tối ưu Module) và PI tốc độ ($\omega$ - Tối ưu Đối xứng).
  * **Phạm Văn Hưng** (MSSV: 20232109) – *QE-Simulation*: Kỹ sư kiểm thử độc lập; lập kế hoạch DVP&R L0; dựng khung và ghép nối mô hình MATLAB/Simulink; chạy các kịch bản kiểm thử ép tải để nghiệm thu CTQ ($a, \rho, v$, độ quá điều chỉnh $\le 10\%$).

* **Nhóm 3 – Quản trị Kỹ thuật hệ thống & Tài liệu/Đóng gói (PM/SE & Doc Lead):**
  * **Nghiêm Trọng Đông** (MSSV: 20232001) – *PM / SE Lead*: Quản trị xương sống dự án (WBS, RACI); xây dựng Boundary Diagram, P-Diagram; chủ trì các cổng xét duyệt kỹ thuật; giữ quyền phê duyệt (A - Accountable).
  * **Nguyễn Hải Trung** (MSSV: 20232344) – *Tech Writer / Doc Lead*: Soạn thảo PRD, SRS Baseline A, Ma trận truy xuất RTM; tổng hợp và quy chuẩn Thuyết minh đồ án (Word/PDF theo TCVN 4244) và Slide thuyết trình.

---

### 3. CÁC MỐC & CỔNG KỸ THUẬT HỆ THỐNG (SE GATES & ARTIFACTS)

```
[Khối 0: Pre-A] ──► (Cổng MCR) ──► [Khối 1: SRS Baseline A] ──► (Cổng SRR-EVT) ──► [Khối 2: Kiến trúc] ──► (Cổng PDR-EVT) ──► [Khối 3-5: Simulink & Report]
  BCA, Charter,                      PRD (Frozen), 18 SRS,               SAD, ICD, BOM,                      14 tham số FOC, DVP&R L0 Pass,
  Ma trận ICE                        Boundary & P-Diagram, RTM, DVP&R    Chọn Động cơ & VFD                  Báo cáo Giữa kỳ / Cuối kỳ
```

1. **Khối 0: Tiền khả thi (Pre-Phase A) & Cổng MCR (Mission Concept Review):**
   * Lập Project Charter, Báo cáo khả thi sơ bộ (BCA), Bảng nhận diện 5 rủi ro (SRM).
   * Phân tích đánh đổi 3 Concept bằng ma trận ICE: Chọn **Concept C** (Động cơ KĐB + Biến tần FOC + Encoder - đạt 607.5 điểm).
2. **Khối 1: Yêu cầu hệ thống (EVT - System Requirements) & Cổng SRR-EVT:**
   * **Khóa PRD v3.0 (Frozen)** làm chuẩn tham chiếu bất biến.
   * **SRS Baseline A:** Chuẩn hóa 18 câu yêu cầu kỹ thuật đo lường được (Shall Statements: F01-F08, L01-L03, S01-S04, P01-P03, E01-E04).
   * **Boundary Diagram:** Tách bạch rõ *In-Scope* (Biến tần, Motor, Hộp số, Cụm bánh xe, Cảm biến, Phanh cơ, Điện trở hãm, Mạch an toàn) và *Out-of-Scope* (Dầm cầu, ray, cơ cấu nâng hạ, tải móc, chống lắc chủ động bằng camera).
   * **P-Diagram (Six Sigma):** Định nghĩa Tín hiệu vào ($v_{ref}$, hướng), Biến điều khiển (PI, $R_h$, tỷ số truyền $i$), Yếu tố nhiễu ($N_1 \div N_5$: tải biến thiên $0 \div 12.2\text{t}$, ma sát ray $\mu=0.15 \div 0.25$, áp lưới $\pm 10\%$) và Đầu ra CTQ ($a \le 0.5\text{ m/s}^2, \rho \le 2\text{ m/s}^3, e_{xl} \le 5\%$, dừng E-stop $\le 2\text{s}$).
   * **RTM & DVP&R L0:** Thiết lập liên kết truy xuất 1-1 ($PRD \leftrightarrow SRS \leftrightarrow Test$) và chỉ định rõ phương pháp kiểm chứng (Analysis, Simulation, Inspection).
3. **Khối 2: Kiến trúc hệ thống (EVT - Architecture) & Cổng PDR-EVT:**
   * Ban hành Tài liệu kiến trúc SAD, quy định giao diện ICD; tính chọn Động cơ IM, Biến tần AC, Hộp số ($i \approx 100$), cụm $R_h$ và chốt Bảng BOM.
4. **Khối 3 $\to$ 5: Thiết kế chi tiết, Mô phỏng & Đóng gói:**
   * Cổng **CDR-EVT**: Chốt sơ đồ nguyên lý tủ điện 380V, 14 tham số FOC, thuật toán S-Curve.
   * Mô phỏng MATLAB/Simulink: Điền kết quả vào cột Report của DVP&R L0 (đánh giá PASS) và đóng gói thuyết minh cuối kỳ.
