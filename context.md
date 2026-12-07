# CONTEXT BTL TRUYỀN ĐỘNG ĐIỆN — BẢN ĐỒ KIỂM SOÁT CỦA NGƯỜI THỰC HIỆN

- **Học phần:** Thiết kế Hệ thống Truyền động điện (ĐH Bách khoa Hà Nội)
- **Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh – Trường Điện - Điện tử, ĐHBK Hà Nội
- **Đề tài:** Đề 0~9 — Thiết kế hệ truyền động cơ cấu xe con cầu trục ($x = 2$, STT 22)
- **Nhóm thực hiện:** Nhóm 8.5-EMG
  - Nguyễn Bá Hưng (MSSV: 20232107)
  - Đặng Nguyên Bình (MSSV: 20231937)
  - Trần Đỗ Khải (MSSV: 20232131)
  - Phạm Văn Hưng (MSSV: 20232109)
  - Nguyễn Hải Trung (MSSV: 20232344)
  - **Nghiêm Trọng Đông (MSSV: 20232001)** — người nắm giữ `context.md` này
- **Phân vai & Công cụ mô phỏng:**
  - Thành viên khác trong nhóm đảm nhiệm **chạy mô phỏng chính trên PSIM**.
  - Tôi (**Nghiêm Trọng Đông**) phụ trách **thiết kế Logic hoạt động hệ thống** và **viết bộ Test cases / Kịch bản mô phỏng** bàn giao cho họ.
  - Khi làm việc trực tiếp với AI, sử dụng **MATLAB/Simulink** để tính toán, dựng mô hình và kiểm chứng độc lập.
- **Ngày làm mới nhận thức (Reset):** 07/12/2026 *(Cập nhật bổ sung từ buổi trao đổi ngày 03/12 với TS. Nguyễn Duy Đỉnh)*
- **Vai trò của file này:** Nguồn sự thật duy nhất (*Single Source of Truth*) về thông số đề bài, baseline tính toán/thiết bị hiện hành, những gì tôi **thực sự nắm chắc**, những gì **đang làm/rà soát**, vùng **tạm khóa**, và **luật bắt buộc với AI**.

---

## 1. MỤC TIÊU HIỆN TẠI & ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI

### 1.1. Mục tiêu ngắn hạn hiện tại
1. **Hoàn thiện phần đang thiếu của nhóm:** Thiết kế **Logic hoạt động hệ thống** (máy trạng thái FSM, trình tự mở/đóng phanh cơ, liên động bảo vệ) và xây dựng **bộ Test cases mô phỏng** để bàn giao cho thành viên chạy PSIM, đồng thời kiểm chứng độc lập trên **MATLAB/Simulink**.
2. **Ôn bảo vệ & làm chủ từng con số:** Rà soát, chỉnh sửa công thức (khi cần) và hiểu rõ bản chất vật lý từ phụ tải, chọn thiết bị đến các mạch vòng điều khiển để bảo vệ được mọi con số trước thầy Đỉnh.

### 1.2. Bảng đối chiếu yêu cầu trong Đề bài
Căn cứ trang 1 [De bai tap dai 2023.1 1.pdf](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Tài%20liệu%20tham%20khảo/De%20bai%20tap%20dai%202023.1%201.pdf) và sản phẩm hiện có tại [Siêu-xe-con.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Siêu-xe-con.pptx) (43 slide):

| STT | Yêu cầu đề bài (Trang 1 PDF) | Trạng thái hiện tại | Vị trí / Ghi chú |
| :---: | :--- | :--- | :--- |
| 1 | Mô tả nguyên lý, công nghệ | Đã có (cần rà soát để nắm chắc) | Slide 3–8 (`Siêu-xe-con.pptx`) |
| 2 | Xây dựng yêu cầu truyền động, cấu trúc hệ truyền động | Đã có (cần rà soát để nắm chắc) | Slide 9–13 (`Siêu-xe-con.pptx`) |
| 3 | Tính chọn công suất động cơ (kèm tính tham số & kiểm chứng tải) | Đã có (công thức còn chỉnh sửa) | Slide 14–35 & Excel `v2.1_a040.xlsx` |
| 4 | Thiết kế các mạch vòng điều chỉnh (RFOC 2 mạch vòng PI) | Đã có sơ bộ (cần đối chiếu & rà soát) | Slide 36–37 (`Siêu-xe-con.pptx`), tham chiếu `[NHÓM 2]` |
| 5 | **Thiết kế logic hoạt động của hệ thống** | **ĐANG THIẾU — ƯU TIÊN LÀM NGAY** | Cần thiết kế FSM, phối hợp phanh cơ, cấm đảo chiều khi $v \ne 0$, bảo vệ lỗi |
| 6 | **Mô phỏng kiểm chứng theo ít nhất một kịch bản làm việc** | **Mới xong khởi động đầy tải trên PSIM** | Slide 38–41 mới chạy pha khởi động + chạy đều; **thiếu bộ Test cases đầy đủ** (giảm tốc/hãm, không tải, đảo chiều, xử lý sự cố) |
| BS-1 | Soạn Slide PowerPoint trình bày tuần 10–16 (điểm giữa kỳ) | Đang hoàn thiện | `Siêu-xe-con.pptx` (43 slide) |
| BS-2 | Soạn Báo cáo chi tiết nộp tại phòng thi cuối kỳ | 🔒 **TẠM KHÓA** | Chỉ mở sau khi chốt Logic, Test cases và bộ công thức |

### 1.3. Chốt thứ tự ưu tiên sau buổi trao đổi ngày 03/12 (TS. Nguyễn Duy Đỉnh)
- **Đang tập trung ngay:** **Vướng mắc 2 — Thiết kế & mô phỏng Logic hoạt động hệ thống (FSM)** bằng **MATLAB/Simulink Stateflow** (máy đã cài sẵn **MATLAB R2024a + Simulink + Stateflow** tại `D:\Circuit design\Matlab R2024a`) để có sản phẩm chạy được trước.
- **Làm kế tiếp sau khi xong Logic:**
  - Hoàn thiện đề xuất giả thiết bỏ qua dao động lắc tải ($h = 12\text{ m}$) theo khung **Giả thiết – Lý do/Rủi ro – Ảnh hưởng (được duyệt / không được duyệt) – Biện pháp kiểm soát** để trình thầy phê duyệt trên [Siêu-xe-con.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Siêu-xe-con.pptx).
  - Viết lại **Báo cáo tiến độ** chuẩn **SMART + Bloom's Taxonomy + IADT**.
  - Lập **Bộ Test Cases** đủ 3 nhóm (**Normal / WCA / SFC**) + **Root Cause Analysis** (thực hiện sau khi nắm chắc phương trình tải, mô hình hóa và bộ biến đổi).
- **Tạm hoãn xử lý sau:** P-Diagram cho mạch vòng dòng & mô hình tải; phân tích sai số tham số (tuyến tính hóa số gia nhỏ & 4 căn cứ nghiệm thu); các ghi chú mở ở vở ghi (kiểm chứng PSIM bằng MATLAB/Python, cân nhắc đổi thông số/động cơ nếu có).

---

## 2. BỘ THÔNG SỐ CHUẨN (SINGLE SOURCE OF TRUTH)

> **Quy tắc phân tầng:** Mục **2.1** là thông số đề bài **đóng băng cứng**. Mục **2.2** là baseline tính toán & thiết bị tạm lấy theo [00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Huong_dan_doc_Excel_xe_con/00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx) và bộ điều khiển tham chiếu từ [NHÓM 2](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Các%20ac/Tài%20liệu%20của%20ac/Bản%20sao%20của%20[NHÓM%202]%20Thiết%20kế%20truyền%20động%20xe%20con%20cầu%20trục%202.pptx) / `Siêu-xe-con.pptx` — **được phép chỉnh sửa khi tôi yêu cầu**, nhưng AI không được tự ý đổi ngầm.

### 2.1. Thông số Đề bài ĐÓNG BĂNG CỨNG (Đề 0~9, $x = 2$)
| Ký hiệu | Đại lượng | Công thức đề bài | Giá trị đóng băng ($x = 2$) | Đơn vị |
| :---: | :--- | :---: | :---: | :---: |
| $Q$ | Tải trọng nâng định mức | $1x,xxx$ | **$12,222$** | $\text{kg}$ |
| $m_{nh}$ | Khối lượng cơ cấu nâng hạ | $2xx$ | **$222$** | $\text{kg}$ |
| $h$ | Chiều cao nâng (dây cáp lớn nhất) | $1x$ | **$12$** | $\text{m}$ |
| $v_{\max}$ | Tốc độ di chuyển tối đa | $0.1x$ | **$0.12$** | $\text{m/s}$ |
| $a_{\max}$ | Gia tốc cực đại cho phép | $\le 0.5$ | **$\le 0.5$** | $\text{m/s}^2$ |
| $\rho_{\max}$ | Độ giật cực đại cho phép | $\le 2$ | **$\le 2$** | $\text{m/s}^3$ |

### 2.2. Baseline tính toán, thiết bị & điều khiển hiện hành

#### A. Giả định công nghệ & Phụ tải quy đổi (từ `Params` & `Phu_tai` — `v2.1_a040.xlsx`)
- **Khối lượng & Hình học:** $m_{xc} = 1,800\text{ kg}$; $M_\Sigma = 14,244\text{ kg}$ (đầy tải); $m_0 = 2,022\text{ kg}$ (không tải); $D_{bx} = 0.25\text{ m}$ (4 bánh, 2 bánh dẫn động $k_{\text{dẫn}} = 0.5$); $w_0 = 0.015$; $\varphi = 0.20$; $\eta = 0.90$; $\delta = 1.15$.
- **Chế độ & Nguồn lưới:** Ngắn hạn lặp lại **$S3 - 40\%$** ($T_{ck} = 600\text{ s}$, $\sum t_{lv} = 240\text{ s}$, $\sum t_0 = 360\text{ s}$); lưới 3 pha $380\text{ V} \pm 10\% / 50\text{ Hz}$.
- **Giả thiết tải:** Coi tải gắn cứng vào xe con (chưa xét dao động con lắc cáp treo $h = 12\text{ m}$).
- **Quỹ đạo S-curve 7 đoạn (chuẩn Excel `v2.1_a040`):** $a^* = 0.40\text{ m/s}^2$, $\rho^* = 1.6\text{ m/s}^3$ $\Rightarrow T_j = 0.25\text{ s}$, $T_a = 0.05\text{ s}$, $t_{\text{acc}} = 0.55\text{ s}$, $s_{\text{acc}} = 0.033\text{ m}$.
- **Phụ tải & Quy đổi về trục động cơ (với $i = 155.34$, $k_{qđ} = \frac{D_{bx}}{2i} \approx 8.0469 \times 10^{-4}\text{ m/rad}$):**
  - Tốc độ bánh xe: $\omega_{bx} = 0.96\text{ rad/s}$ ($n_{bx} \approx 9.17\text{ vg/ph}$); tốc độ động cơ tại $v_{\max}$: $\omega_m = 149.13\text{ rad/s}$ ($1424.1\text{ vg/ph}$).
  - Lực cản tĩnh: $F_c = 2,096.0\text{ N}$ (đầy tải), $F_{c,0} = 297.5\text{ N}$ (không tải); công suất cản tĩnh $P_{\text{tĩnh}} = 279.5\text{ W}$; lực bám $F_{\text{bám}} = 13,973.4\text{ N}$.
  - Mô-men cản tĩnh quy đổi: $M_c = 1.874\text{ N}\cdot\text{m}$ (đầy tải), $M_{c,0} = 0.266\text{ N}\cdot\text{m}$ (không tải).
  - Mô-men động & cực đại tại $a^* = 0.40\text{ m/s}^2$: $M_{\text{đg}} = 7.161\text{ N}\cdot\text{m}$, $M_{\max} = 9.035\text{ N}\cdot\text{m}$ (tăng tốc đầy tải), $M_h = -5.287\text{ N}\cdot\text{m}$ (giảm tốc đầy tải), $M_{h,0} = -1.868\text{ N}\cdot\text{m}$ (giảm tốc không tải).
  - Quán tính quy đổi: $J_{\text{tải}} = 0.01061\text{ kg}\cdot\text{m}^2$ (đầy tải), $J_{\text{tải},0} = 0.00151\text{ kg}\cdot\text{m}^2$ (không tải); cộng $J_B = 0.00262\text{ kg}\cdot\text{m}^2 \Rightarrow J_\Sigma = 0.01323\text{ kg}\cdot\text{m}^2$ (đầy tải) / $0.00413\text{ kg}\cdot\text{m}^2$ (không tải).
  - Yêu cầu chọn động cơ: $M_{\text{đt}} = 1.376\text{ N}\cdot\text{m}$, $P_{\text{đt}} = 205.1\text{ W}$, $P_{N,yc} = 0.246\text{ kW}$, $M_{N,yc} = 1.874\text{ N}\cdot\text{m}$, $M_{K,yc}(-10\%) = 10.842\text{ N}\cdot\text{m}$.

#### B. Cấu hình phần cứng đang chọn (19/19 tiêu chí `KT-01..KT-19` ĐẠT trong `v2.1_a040.xlsx`)
- **Động cơ:** **SEW-EURODRIVE DRN80M4** ($P_N = 0.75\text{ kW}$, $400\text{ V}$ đấu Y, $50\text{ Hz}$, $I_N = 1.75\text{ A}$, $n_N = 1440\text{ vg/ph}$, $p = 2$, $\cos\varphi = 0.74$, $M_N = 4.95\text{ N}\cdot\text{m}$, $\lambda_K = 3.4$, IE3, $J_B = 0.00262\text{ kg}\cdot\text{m}^2$, $M_K(-10\%) = 12.30\text{ N}\cdot\text{m}$).
- **Hộp giảm tốc:** **SEW R87** ($i = 155.34$, $M_{ra} = 1,081.0\text{ N}\cdot\text{m} \le M_{a,\max} = 1,550\text{ N}\cdot\text{m}$).
- **Biến tần:** **ABB ACS380-04xS-03A3-4** ($I_{Hd} = 2.6\text{ A} \ge I_N = 1.75\text{ A}$, $I_{\text{đỉnh}} = 2.82\text{ A} \le 1.5 I_{Hd} = 3.90\text{ A}$).
- **Phanh cơ điện từ:** **SEW BE1**, đặt $M_B = 7\text{ N}\cdot\text{m}$ ($M_{B,\min} = 5.94 \le M_B \le M_{B,\max} = 10.12\text{ N}\cdot\text{m}$).
- **Điện trở hãm:** **Danotherm CBH 360 C T 406 210R** ($R_h = 210\,\Omega \in [99; 428]\,\Omega$, ngưỡng đóng chopper $700\text{ V}$, $P_{dc}(a_{\max}) = 529.3\text{ W} \le P_{BR,\max} = 1,130\text{ W}$).
- **Đóng cắt & bảo vệ:** Cầu chì gG **OFAF000H6 (6 A)**, Contactor nguồn **ABB AF09-30-10-13**.

#### C. Hai bộ tham số động cơ DRN80M4 & Bộ điều khiển RFOC hiện có
- **Tham số mạch thay thế DRN80M4 (`Tham_so_DC` trong `v2.1_a040.xlsx`):**
  - **Cột D (14 công thức gốc — đang nạp trên Slide 39):** $R_s = 5.404\,\Omega$, $R_r = 5.279\,\Omega$, $L_{\sigma s} = 0.0588\text{ H}$, $L_{\sigma r} = 0.0420\text{ H}$, $L_m = 0.6667\text{ H}$ ($L_s = 0.7255\text{ H}, L_r = 0.7087\text{ H}, \sigma = 0.1355, T_r = 0.1343\text{ s}$).
  - **Cột G (Bộ hiệu chỉnh Solver — sai số lớn nhất $1.96\%$):** $R_s = 8.386\,\Omega$, $R_r' = 6.641\,\Omega$, $L_{\sigma s} = L_{\sigma r} = 0.0294\text{ H}$, $L_m = 0.6033\text{ H}$.
- **Bộ điều khiển RFOC 2 mạch vòng hiện có trên Slide 36–37 (`Siêu-xe-con.pptx`, tham chiếu `[NHÓM 2]`):**
  - Nguồn & đóng cắt: $V_{dc} = 600\text{ V}$, $f_{sw} = 20\text{ kHz}$ ($T_{\text{PWM}} = 50\,\mu\text{s}$), $I_{sd}^* = 1.262\text{ A}$, $K_T = 2.375\text{ N}\cdot\text{m/A}$, $T_e = 9.75\text{ ms}$.
  - **PI dòng điện** ($T_{id} = T_{iq} = 9.75\text{ ms}$): PA 1 ($T_{cl,i} = 5 T_{\text{PWM}} = 0.25\text{ ms}$): $K_{pi} = 393.13\text{ V/A}$ ($K_{p,\text{mod}} = 0.655\text{ A}^{-1}$); PA 2 ($T_{cl,i} = 10 T_{\text{PWM}} = 0.50\text{ ms}$): $K_{pi} = 196.57\text{ V/A}$ ($K_{p,\text{mod}} = 0.328\text{ A}^{-1}$).
  - **PI tốc độ** ($J_\Sigma = 0.0132\text{ kg}\cdot\text{m}^2, T_{0\omega} = 1.25\text{ ms}$): Đa thức bậc 2 ($\xi = 0.7$) $\Rightarrow T_{i\omega} = 1.75\text{ ms}, K_{p\omega} = 6.238\text{ A/(rad/s)}$; Tối ưu Đối xứng ($a=4$) $\Rightarrow T_{i\omega} = 5.00\text{ ms}, K_{p\omega} = 2.228\text{ A/(rad/s)}$.

### 2.3. Các điểm lệch & lưu ý mở cần theo dõi (chưa tự sửa)
1. **Lệch thông số S-curve giữa Excel và Slide:** Excel `v2.1_a040` đặt S-curve 7 đoạn ($a^* = 0.40\text{ m/s}^2, \rho^* = 1.6\text{ m/s}^3, t_{\text{acc}} = 0.55\text{ s}$), còn Slide 38–40 đang mô phỏng Sine-Jerk ($a^* = 0.45\text{ m/s}^2, \rho^* = 1.5\text{ m/s}^3, t_{\text{acc}} = 0.709\text{ s}$).
2. **Hai bộ tham số động cơ:** Slide 39 đang nạp Cột D (14 công thức gốc), còn Excel ghi kết luận dùng Cột G (Solver) cho FOC và mô phỏng — cần thống nhất khi rà soát bộ điều khiển.
3. **File MATLAB cũ bị lỗi thời:** Các file trong `Mô phỏng đáp ứng động cơ/Workspace/` (`init_sew_drn71m4_foc.m`, `Mo_phong_DRN71M4_chua_hieu_chinh.slx`, `Keo_tai_DRN.slx`) thuộc động cơ cũ **DRN71M4 (0.37 kW)**, **không** dùng lại số liệu đó cho **DRN80M4 (0.75 kW)**.

---

## 3. BẢN ĐỒ NĂNG LỰC CÁ NHÂN (TRẠNG THÁI KIỂM SOÁT — RESET 07/12/2026)

> **Nguyên tắc:** Chỉ chuyển một mục lên **Mức 1** khi **chính tôi xác nhận** đã tự hiểu, tự suy luận được và giải thích/bảo vệ lại được.

### Mức 1 — ĐÃ NẮM CHẮC (Self-Verified)
- [x] Nắm được đề bài $x = 2$ (Đề 0~9), danh sách 6 yêu cầu kỹ thuật và phân vai công việc trong nhóm.

### Mức 2 — ĐANG LÀM & RÀ SOÁT TỪNG BƯỚC
- **Nhánh A — Nhiệm vụ đang làm (Ưu tiên bàn giao nhóm):**
  - [ ] Thiết kế **Logic hoạt động hệ thống** (máy trạng thái FSM, trình tự khởi động / giữ mô-men / nhả phanh cơ / chạy S-curve / dừng kẹp phanh, cấm đảo chiều khi $v \ne 0$, liên động bảo vệ quá dòng / quá áp DC-link / lỗi cảm biến) và mô phỏng bằng **MATLAB R2024a — Simulink & Stateflow**.
  - [ ] Thiết kế **Bộ Test cases & Kịch bản mô phỏng** đủ 3 nhóm (**Normal / WCA / SFC**) + **Root Cause Analysis** (làm sau khi xong Logic, phương trình tải và mô hình hóa/bộ biến đổi).
  - [ ] Đóng khung đề xuất giả thiết bỏ lắc tải $h = 12\text{ m}$ (**Giả thiết – Rủi ro – Ảnh hưởng – Kiểm soát giả thiết**) và viết lại **Báo cáo tiến độ** theo **SMART + Bloom's Taxonomy + Verification Methods (IADT)**.
- **Nhánh B — Rà soát công thức & Ôn bảo vệ từng con số:**
  - [ ] Nắm chắc chuỗi tính phụ tải tĩnh, kiểm tra bánh xe/bám ray, quy đổi $M_c, J_\Sigma$, chu trình $S3-40\%$ và 3 điều kiện chọn động cơ **DRN80M4** + biến tần + $R_h$ + phanh **BE1** trong `v2.1_a040.xlsx`.
  - [ ] Hiểu bản chất 14 công thức ước lượng tham số động cơ (phương pháp tham chiếu `[NHÓM 2]` Slide 14) và lý do hiệu chỉnh Solver (Cột D vs Cột G).
  - [ ] Nắm chắc mô hình động cơ $d$-$q$ (RFOC), khử xen kênh, cách tổng hợp PI dòng điện & PI tốc độ (`[NHÓM 2]` Slide 19–28 & `Siêu-xe-con.pptx` Slide 36–37).
  - [ ] Hiểu công thức & dạng sóng quỹ đạo S-curve (7 đoạn vs Sine-Jerk).
  - [ ] *(Hoãn xử lý sau)* Áp dụng khung **P-Diagram** cho mạch vòng dòng điện/mô hình tải & đánh giá sai số tham số theo **4 căn cứ nghiệm thu**.

### Mức 3 — TẠM KHÓA (CẤM AI TỰ Ý ĐỤNG VÀO KHI CHƯA MỞ KHÓA)
- 🔒 **[KHÓA] Soạn Báo cáo đồ án chi tiết cuối kỳ:** Chưa triển khai cho đến khi hoàn thành Logic, Test cases và chốt công thức.
- 🔒 **[KHÓA] Mô hình dao động con lắc cáp treo ($h = 12\text{ m}$) & bộ điều khiển chống lắc:** Hiện giữ nguyên giả thiết tải gắn cứng vào xe con.

---

## 4. LỘ TRÌNH LÀM VIỆC THEO TỪNG CHẶNG (PHASED PLAN)

1. **Chặng 0 (Đã xong):** Lập mới bộ `AGENT.md`, `context.md`, `README.md` tại thư mục gốc làm chuẩn mới.
2. **Chặng 1 (Hiện tại):** Thiết kế **Logic hoạt động** (FSM + liên động phanh/bảo vệ) và viết **Bộ Test cases mô phỏng** bàn giao thành viên chạy **PSIM** + dựng kiểm chứng trên **MATLAB/Simulink**.
3. **Chặng 2 (Song song / Kế tiếp):** Rà soát, chỉnh sửa công thức (khi cần) và kiểm tra từng con số để ôn bảo vệ, chuyển dần các mục từ **Mức 2 → Mức 1**.
4. **Chặng 3 (🔒 TẠM KHÓA):** Hoàn thiện báo cáo đồ án chi tiết mang vào phòng thi cuối kỳ.

---

## 5. NGUỒN TÀI LIỆU CHÍNH THỨC & PHÂN BIỆT BẢN CŨ (LEGACY)

### 5.1. Tài liệu chuẩn hiện hành
- **Đề bài:** [De bai tap dai 2023.1 1.pdf](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Tài%20liệu%20tham%20khảo/De%20bai%20tap%20dai%202023.1%201.pdf)
- **Excel tính toán chuẩn:** [00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Huong_dan_doc_Excel_xe_con/00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx)
- **Slide báo cáo đang làm của nhóm:** [Siêu-xe-con.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Siêu-xe-con.pptx)
- **Slide tham chiếu tham số ĐC & bộ điều khiển FOC:** [Bản sao của [NHÓM 2] Thiết kế truyền động xe con cầu trục 2.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Các%20ac/Tài%20liệu%20của%20ac/Bản%20sao%20của%20[NHÓM%202]%20Thiết%20kế%20truyền%20động%20xe%20con%20cầu%20trục%202.pptx)
- **Kho giáo trình & tài liệu tham khảo:** Thư mục `Mô phỏng đáp ứng động cơ/Tài liệu tham khảo/` (bài giảng thầy Đỉnh, TCVN 4244:2005, sách Truyền động điện, tài liệu S-curve & cầu trục) và [Huong_dan_cong_thuc_Excel_xe_con.pdf](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Huong_dan_doc_Excel_xe_con/Huong_dan_cong_thuc_Excel_xe_con.pdf).
- **Mẫu báo cáo tiến độ chuẩn:** [Mau_Bao_cao_Tien_do_Chuan.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mau_Bao_cao_Tien_do_Chuan.md) (5 mục chuẩn SMART + Bloom, ranh giới NC/Đề xuất vs. Phát sinh).

### 5.2. Bản cũ / Lưu trữ lịch sử (KHÔNG dùng làm nguồn hiện hành)
- `Mô phỏng đáp ứng động cơ/context.md` (bản cũ 16/11/2026 — dùng DRN71M4).
- `Mô phỏng đáp ứng động cơ/Workspace/init_sew_drn71m4_foc.m`, `Mo_phong_DRN71M4_chua_hieu_chinh.slx`, `Keo_tai_DRN.slx` (thuộc DRN71M4 cũ).
- `Lưu đồ dự án/` (`README.md`, `WORKFLOW_RULES.md`, `Block 0/`, `Block 1/`) và `Tiền khả thi/` (hồ sơ SE giai đoạn tháng 10/2026).

---

## 6. QUY TẮC LÀM VIỆC BẮT BUỘC VỚI AI (GUARDRAILS)

1. **Luôn đọc `context.md` ở thư mục gốc đầu tiên** trước mọi phân tích, chỉnh sửa công thức, thiết kế logic, viết test case hay dựng MATLAB/Simulink.
2. **Báo ngay mọi `[ĐIỂM MỚI SO VỚI CONTEXT]`:** Khi gặp khái niệm, công thức, ký hiệu, giả thiết hoặc khối điều khiển chưa có trong **Mức 1**, dừng lại báo rõ nguồn gốc, ý nghĩa và đề xuất hành động trước khi dùng tiếp.
3. **Không tự đổi ngầm thông số/công thức:** Khi có yêu cầu chỉnh sửa công thức, phải liệt kê các đại lượng/bài kiểm tra kéo theo thay đổi và chờ xác nhận.
4. **Tuyệt đối tôn trọng vùng `TẠM KHÓA`:** Không tự động viết Báo cáo cuối kỳ hoặc đưa mô hình con lắc chống lắc vào khi chưa mở khóa.
5. **Chống "vibe code" & giữ chuẩn MATLAB/PSIM rõ vai:** Nêu luồng logic ngắn trước khi viết code/kịch bản, kèm cách kiểm chứng đơn giản và câu hỏi kiểm tra ngược; chỉ tích `[x]` lên **Mức 1** sau khi tôi xác nhận đã hiểu và bảo vệ được.
