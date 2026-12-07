# BẢNG THEO DÕI TIẾN ĐỘ TỔNG THỂ DỰ ÁN SE — NHÓM 8.5-EMG (ĐỀ $x = 2$)

> **Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Di Chuyển Ngang Xe Con Cầu Trục ($x = 2$)  
> **Nhóm thực hiện:** `NHÓM 8.5-EMG` (6 thành viên — PM/SE Lead: Nghiêm Trọng Đông, MSSV 20232001, STT 22 $\Rightarrow x = 2$)  
> **Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh — Đại học Bách Khoa Hà Nội (HUST)  
> **Bộ thông số gốc Đề bài ($x = 2$) & Giả định khóa cứng tại Cổng MCR (`Frozen`):**
> - **Tải nâng định mức:** $Q = 10,000 + 1,111 \times 2 = \mathbf{12,222\text{ kg}}$ (`INP-01` — cấm làm tròn $12,000\text{ kg}$).
> - **Khối lượng cơ cấu nâng hạ đi kèm:** $m_{nh} = 200 + 11 \times 2 = \mathbf{222\text{ kg}}$ (`INP-02`).
> - **Tự trọng bản thân khung xe con dầm đôi:** $m_{xc} = \mathbf{1,800\text{ kg}}$ (`ASM-01` — tra cứu Catalogue KG-Cranes / Sungdo 15 tấn).
> - **Tổng khối lượng dịch chuyển ngang:** Đầy tải $\mathbf{M_\Sigma = 14,244\text{ kg}}$ ($F_{c.\text{đầy}} \approx \mathbf{27,947\text{ N}}$); Không tải $\mathbf{m_{\text{tĩnh}} = 2,022\text{ kg}}$ ($F_{c.\text{không}} \approx \mathbf{3,967\text{ N}}$) $\Rightarrow$ Biến thiên tải **$7.04\text{ lần}$**.
> - **Chiều cao nâng tối đa (chiều dài cáp treo tải):** $h = 10 + 2 = \mathbf{12\text{ m}}$ (`INP-03` — *Out-of-Scope* tính động cơ nâng; đóng vai trò điều kiện biên con lắc đơn $\omega_p = \sqrt{g/h} \approx \mathbf{0.904\text{ rad/s}}$, chu kỳ $T_p \approx \mathbf{6.95\text{ s}}$).
> - **Vận tốc di chuyển ngang định mức:** $v_{\max} = 0.1 + 0.01 \times 2 = \mathbf{0.12\text{ m/s}}$ ($7.2\text{ m/phút}$, bánh xe $d = 0.25\text{ m} \Rightarrow \omega_{\text{bx}} = 0.96\text{ rad/s} \approx 9.17\text{ rpm}$).
> - **Cấp tốc độ bò định vị (*Creep speed*) & Dải điều chỉnh:** $v_{\text{creep}} \in \mathbf{[0.030;\ 0.036]\text{ m/s}}$ ($25\% \div 30\%\ v_{\max}$), dải điều chỉnh $\mathbf{D \ge 10:1}$.
> - **Giới hạn động học & chất lượng điều khiển:** $\mathbf{|a(t)| \le 0.50\text{ m/s}^2}$ (`MOP-02`), $\mathbf{|\rho(t)| = |da/dt| \le 2.00\text{ m/s}^3}$ (`MOP-03`), sai lệch tốc độ tĩnh $\mathbf{e_{xl} \le 5.0\%}$ (`TPM-01`), độ quá điều chỉnh tốc độ $\mathbf{M_p \le 10.0\%}$ (`TPM-02`).
> - **Thông số truyền động & chế độ nhiệt:** Hệ số cản quy đổi $\mathbf{\mu = 0.20}$, hiệu suất cơ khí hộp số 3 cấp $\mathbf{\eta = 0.96}$, lưới 3 pha $\mathbf{380\text{V} \pm 10\% / 50\text{Hz}}$, chế độ ngắn hạn lặp lại $\mathbf{S3\text{--}40\%}$ (`ISO M5`), hệ số dự trữ công suất nhiệt $\mathbf{k_{dt} \in [1.20;\ 1.50]}$, quá tải mô-men $\mathbf{\lambda_{\max} \ge 2.0}$, kẹp áp thanh cái DC-Link khi hãm tái sinh $\mathbf{U_{\text{dc}}(t) < 780\text{ V DC}}$.

---

## 1. DANH SÁCH THÀNH VIÊN NHÓM LIÊN CHỨC NĂNG (`CFT 8.5-EMG`)

| STT | Họ và Tên | MSSV | Tiểu ban Chuyên môn | Vai trò SE (`RACI`) | Trách nhiệm Trọng tâm Xuyên suốt 6 Khối |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **1** | **Nghiêm Trọng Đông** | `20232001` | Tiểu ban 3: Quản trị SE & Doc | **PM / SE Lead** *(STT 22 $\to x=2$)* | Quản trị WBS, RACI; dựng Sơ đồ Biên & P-Diagram; chốt `CTQ/CTS`; phê duyệt cổng (`A`). |
| **2** | **Nguyễn Hải Trung** | `20232344` | Tiểu ban 3: Quản trị SE & Doc | **Doc Lead** | Chuẩn hóa `PRD v3.0`, `SOW v1.0`, `SRS Baseline A`, `RTM`; đóng gói thuyết minh & Slide. |
| **3** | **Đặng Nguyên Bình** | `20231937` | Tiểu ban 1: Phần cứng & Logic | **PE-Hardware / Power** | Tính lực cản $F_c$, quy đổi $M_{qđ}, J_{qđ}$; chọn ĐC KĐB $S3$, Biến tần, $R_h$; vẽ mạch lực, lập `BOM`. |
| **4** | **Nguyễn Bá Hưng** | `20232107` | Tiểu ban 1: Phần cứng & Logic | **PE-Logic** | Đồ thị phụ tải 4 góc phần tư $M_c(t)$; máy trạng thái logic, khóa chéo $v=0$ & đồng bộ phanh cơ. |
| **5** | **Trần Đỗ Khải** | `20232131` | Tiểu ban 2: Điều khiển & Mô phỏng | **PE-Control Loop** | Tính 14 tham số ĐC; thiết kế Vector `RFOC + Encoder`, S-Curve 7 đoạn, tổng hợp PI (`MO/SO`). |
| **6** | **Phạm Văn Hưng** | `20232109` | Tiểu ban 2: Điều khiển & Mô phỏng | **QE-Simulation** | Lập kế hoạch `DVP&R L0`; chuẩn hóa môi trường Simulink (Solver, lọc $\rho$); chạy `TS-01..04`. |

---

## 2. TRẠNG THÁI TIẾN ĐỘ TỔNG THỂ 6 KHỐI — 7 CỔNG (`EVLEP003_HBK`)

| Khối WBS | Tên Khối Công việc | Cổng Soát xét | Hồ sơ Bàn giao Đã Khóa / Cần Lập | Trạng thái |
| :---: | :--- | :---: | :--- | :---: |
| **Khối 0** (`WBS 0.0`) | **Tiền khả thi & Định nghĩa Hệ thống (`Pre-A`)** | **Cổng 1: `MCR`** | • `prd_xe_con_cau_truc_x2_nhom_8_5_emg.md` (`PRD v3.0` — 8 mã `FUNC/PERM` In-Scope)<br>• `sow_xe_con_cau_truc_x2_nhom_8_5_emg.md` (`SOW v1.0` — 18 gói WBS, 5 `CDRL`, 7 `QCD`)<br>• `bao_cao_case_study_qfd_hoq_ice_xe_con_x2_nhom_8_5_emg.md` (9 CS, 7 Gaps, HoQ 8×8, ICE chốt `Solution C = 812/1000`, 5 `RRM`)<br>• `Bao_cao_Tien_do_Khoi_0_MCR_Nhom_8_5_EMG.pptx` (**22 slides = 15 Main + 7 Backup**, đã nhúng sơ đồ **Draw.io 300 DPI** tại **Slide 13** & **Backup B0-7**) | **HOÀN THÀNH 100% (`FROZEN`)** |
| **Khối 1** (`WBS 1.0`) | **Đặc tả Yêu cầu Hệ thống & Kế hoạch Kiểm chứng (`EVT`)** | **Cổng 2: `SRR-EVT`** | • `srs_xe_con_cau_truc_x2_nhom_8_5_emg (1).md` (`SRS Baseline A` — Boundary Diagram, P-Diagram `N1..N4`, 14 mã `SRS-FUNC-01..07` & `SRS-PERM-01..07`)<br>• `rtm_dvp_xe_con_cau_truc_x2_nhom_8_5_emg.md` (8 `CTQ-01..08`, 5 `CTS-01..05`, RTM 2 chiều Xuôi/Ngược DMAIC, 14 bài đo `DVP-L0-01..14`, 4 kịch bản `TS-01..04`, quy tắc lọc độ giật $\rho(t)$)<br>• `Bao_cao_Tien_do_Khoi_1_SRR_Nhom_8_5_EMG.pptx` (**23 slides = 16 Main + 7 Backup**, đã thay thế ảnh sơ đồ cũ bằng **Draw.io 300 DPI** tại **Slide 03, 04, 05, 08, 10, 14** & **Backup B1-7**) | **HOÀN THÀNH 100% (`FROZEN`)** |
| **Khối 2** (`WBS 2.0`) | **Kiến trúc Hệ thống Sơ bộ & Danh mục BOM (`EVT`)** | **Cổng 3: `PDR-EVT`** | • Sơ đồ kiến trúc phân hệ `SAD`, Đặc tả giao diện `ICD`, Bảng `BOM` sơ bộ, Phân tích `DFMEA` | *Sẵn sàng mở khóa sau SRR-EVT* |
| **Khối 3** (`WBS 3.0`) | **Thiết kế Chi tiết Phần lực, Điều khiển & Logic (`EVT`)** | **Cổng 4: `CDR-EVT`** | • Tính chọn ĐC KĐB $S3$, Biến tần, $R_h$; tính 14 tham số ĐC; tổng hợp PI dòng (`MO`), PI tốc độ (`SO`), S-Curve 7 đoạn | *Theo lộ trình WBS 3.0* |
| **Khối 4** (`WBS 4.0`) | **Chuẩn bị Môi trường & Sẵn sàng Thử nghiệm (`EVT`)** | **Cổng 5: `TRR-EVT`** | • Ghép nối mô hình Simulink tích hợp `.slx`, kiểm tra Solver `ode23tb/ode4`, $T_s \le 10^{-4}\text{ s}$, bộ lọc $G_d(s)$ | *Theo lộ trình WBS 4.0* |
| **Khối 5** (`WBS 5.0`) | **Tích hợp, Kiểm chứng `DVP&R` & Nghiệm thu (`EVT`)** | **Cổng 6 & 7: `SIR / SAR`** | • Chạy 4 kịch bản `TS-01..04`, điền số liệu thực tế vào 14 bài đo `DVP-L0-01..14`, đóng gói 5 bộ `CDRL-01..05` | *Theo lộ trình WBS 5.0* |

---

## 3. DANH MỤC 10 SƠ ĐỒ KỸ THUẬT DRAW.IO (`SE_Hoc/drawio/`) & ẢNH KẾT XUẤT 300 DPI NHÚNG SLIDE PPTX

| STT | File nguồn Draw.io (`SE_Hoc/drawio/`) | Ảnh 300 DPI (`SE_Hoc/drawio/png_exports/` & `assets_media/`) | Vị trí Nhúng trên Slide PowerPoint (`Khối 0` & `Khối 1`) |
| :---: | :--- | :--- | :--- |
| **01** | `01_Luu_Do_Du_An_6_Khoi_7_Cong_EVLEP003_HBK.drawio` | `01_Luu_Do_Du_An_6_Khoi_7_Cong_EVLEP003_HBK.png`<br>`drawio_01_evlep003_6blocks.png` | **Khối 0 — Slide 22 (`Backup B0-7`, nửa trên):** Lưu đồ tổng thể 6 Khối – 7 Cổng chuẩn `EVLEP003_HBK` |
| **02** | `02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model.drawio` | `02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model.png`<br>`drawio_02_vmodel_full.png` | **Khối 0 — Slide 22 (`Backup B0-7`, nửa dưới)** & **Khối 1 — Slide 23 (`Backup B1-7`, cột phải):** Chuỗi 5 tầng & V-Model |
| **03** | `03_Kien_Truc_PDS_IEC_61800_2_Solution_C.drawio` | `03_Kien_Truc_PDS_IEC_61800_2_Solution_C.png`<br>`drawio_03_pds_iec61800.png` | **Khối 0 — Slide 13 (Khung trái):** Sơ đồ Kiến trúc phân lớp `PDS` chuẩn quốc tế `IEC 61800-2` (`Solution C`) |
| **04** | `04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C.drawio` | `04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C.png`<br>`drawio_04_rfoc_scurve.png` | **Khối 0 — Slide 13 (Khung phải):** Sơ đồ 3 mạch vòng điều khiển `RFOC + S-Curve 7 đoạn + Logic Phanh 0 rpm` |
| **05** | `05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS.drawio` | `05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS.png`<br>`srs_s05_sh2.png`, `srs_zone1_top.png`, `srs_zone2_mid.png` | **Khối 1 — Slide 03 (Khung trái)** & **Slide 04 (Phân vùng 1 & 2):** Thay thế ảnh chụp Draw.io cũ sai số liệu |
| **06** | `06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.drawio` | `06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.png`<br>`srs_zone3_bot.png`, `drawio_06_boundary_10_interfaces.png` | **Khối 1 — Slide 04 (Phân vùng 3)** & **Slide 23 (`Backup B1-7`, cột trái):** Bản đồ 10 giao diện `IF-01..IF-10` |
| **07** | `07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS.drawio` | `07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS.png`<br>`srs_s09_sh3.png` | **Khối 1 — Slide 05 (Khung trái):** Sơ đồ thông số `P-Diagram` 5 khối chuẩn `IATF 16949` cho đề $x = 2$ |
| **08** | `08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1.drawio` | `08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1.png` | Lưu trữ chuẩn hóa tại `SE_Hoc/drawio/` mô tả cấu trúc kịch bản 2 bộ Slide Khối 0 (`22 slides`) & Khối 1 (`23 slides`) |
| **09** | `09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM.drawio` | `drawio_09_part1_steps_only.png`<br>`drawio_09_rtm_funnel_vertical.png` | **Khối 1 — Slide 08 (Nửa dưới):** 6 bước Phanh 0 rpm & Stop Cat. 1 \| **Slide 10 (Cột trái):** Phễu `RTM` 4 tầng |
| **10** | `10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink.drawio` | `10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink.png`<br>`drawio_10_simulink_block_only.png` | **Khối 1 — Slide 14 (Nửa dưới):** Sơ đồ khối trích xuất $a_{xe}(t)$ trước khâu `1/s` & lọc độ giật $G_d(s) = \frac{s}{T_f s + 1}$ |

