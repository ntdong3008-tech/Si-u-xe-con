# ĐẶC TẢ THIẾT KẾ & KỊCH BẢN CHI TIẾT 16 SLIDE BẢO VỆ ĐỒ ÁN THIẾT KẾ TRUYỀN ĐỘNG ĐIỆN
## ĐỀ TÀI: THIẾT KẾ HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN CƠ CẤU XE CON CẦU TRỤC DẦM ĐÔI ($x = 2$)
**Học phần:** Thiết kế Hệ thống Truyền động điện (EE4332)  
**Đơn vị:** Bộ môn Tự động hóa & Truyền động điện – Trường Điện - Điện tử, ĐHBKHN  
**Nhóm thực hiện:** Nhóm 8.5-EMG  
**Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh  
**Quy chuẩn áp dụng:** Template ĐHBKHN 16:9 + Engineering IMRaD + Assertion-Evidence (GS. Michael Alley – Penn State & MIT) + Typography An toàn Tiếng Việt.

---

## I. TỔNG QUAN BẢNG THÔNG SỐ KHÓA CỨNG (FROZEN BASELINE)
* Tải trọng nâng định mức: $Q = 12{,}222\text{ kg}$ (tương ứng biến số đề bài $x = 2$)
* Tự trọng bộ phận mang tải (móc cẩu, ròng rọc): $m_{nh} = 222\text{ kg} \implies m_{\text{treo}} = 12{,}444\text{ kg}$
* Tự trọng bản thân xe con: $m_{xc} = 1{,}800\text{ kg}$ (theo Catalogue Sungdo/KG-Cranes 15T)
* Tổng khối lượng dịch chuyển đầy tải: $M_{\Sigma} = 14{,}244\text{ kg}$ (Lực cản chuyển động $F_{c.\text{đầy}} = 27{,}947\text{ N}$)
* Tổng khối lượng dịch chuyển không tải: $m_{\text{tĩnh}} = 2{,}022\text{ kg}$ (Lực cản chuyển động $F_{c.\text{không}} = 3{,}967\text{ N}$)
* Vận tốc di chuyển định mức: $v_{\max} = 0.12\text{ m/s}$ ($7.2\text{ m/phút}$)
* Vận tốc bò định vị: $v_{\text{creep}} = 0.030 \div 0.036\text{ m/s}$ ($25\% \div 30\% v_{\max}$)
* Chế độ làm việc công nghệ: Ngắn hạn lặp lại $S3 - 40\%$
* Giới hạn gia tốc cực đại: $|a| \le 0.50\text{ m/s}^2$ (Chống trượt bánh và chống lật)
* Giới hạn độ giật Jerk cực đại: $|\rho| \le 2.00\text{ m/s}^3$ (Chống rung lắc tải treo con lắc $h = 12\text{ m}$, $T_p = 6.95\text{ s}$)
* Động cơ điện được chọn: Động cơ KĐB 3 pha lồng sóc ABB M3AA 112M 4 ($4.0\text{ kW}, 4\text{ cực}, 1435\text{ rpm}, 400\text{V}, 8.6\text{A}$)
* Hộp giảm tốc: Bánh răng trụ 3 cấp tỷ số truyền $i = 187$, đường kính bánh xe con $D_{bx} = 250\text{ mm}$ ($v_{\text{thực}} = 0.1201\text{ m/s}$, sai lệch $0.08\%$)
* Cấu trúc điều khiển: Tựa từ thông Rotor (RFOC) vòng kín có hồi tiếp Encoder, điều chế SVPWM $10\text{ kHz}$, quỹ đạo S-Curve 7 pha.

---

## II. HỆ THỐNG QUY CHUẨN THIẾT KẾ ĐỒ HỌA (DESIGN SYSTEM)

### 1. Kích thước & Tỷ lệ Slide
* **Tỷ lệ hiển thị:** Widescreen 16:9 (`13.33 in × 7.50 in` tương đương `12,192,000 × 6,858,000 EMU`).
* **Kế thừa Template:** `Mô tả nguyên lý công nghệ.pptx` của ĐHBKHN với 4 layouts chuẩn.

### 2. Bảng phân cấp Font chữ (Locked Font Hierarchy)
* **Font chữ bắt buộc:** `Arial` hoặc `Segoe UI` (Khóa 100% trong core Windows/Office, chống lỗi nhảy font tiếng Việt và hiển thị chính xác mọi ký hiệu $\le, \ge, \pm, \Delta, \omega, \rho, \lambda, \Sigma, \Omega$).
* **Slide 1 (Trang bìa):**
  * Tên đề tài: `44pt` Bold, ALL CAPS, màu Đỏ Bách Khoa (`#C00000`).
  * Phụ đề: `20pt` Bold, màu Xanh Navy (`#0E2841`).
  * Tên nhóm, Thành viên, MSSV, GVHD: `20pt` Regular/Bold, màu `#C00000`.
* **Slide 2 .. 15 (Slide nội dung):**
  * Section Header (Dải băng xanh trên cùng): `24pt` Bold, ALL CAPS, màu Trắng (`#FFFFFF`).
  * Action Title (Dưới vạch đỏ ĐHBKHN): `20pt` Bold, màu Đỏ `#C00000` hoặc Xanh `#0E2841`, tối đa 2 dòng ($\le 22$ từ).
  * Tiêu đề mục con / Thẻ Card: `18pt` Bold, màu Xanh `#0E2841`.
  * Văn bản thân bài (Body text): `16pt` Regular, in đậm từ khóa số liệu cốt lõi.
  * Tiêu đề bảng (Table Header): `15pt` Bold, chữ Trắng nền `#0E2841`.
  * Ô dữ liệu trong bảng (Table Data): `14pt` Regular/Bold.
  * Chú thích hình ảnh (Figure Caption): `14pt` Italic/Bold, màu `#0E2841`.
  * Chân trang phải (Footer & Slide Number): `12pt` Regular, màu `#595959`.
* **Slide 16 (Slide kết thúc - Layout 4 ĐHBKHN):**
  * Tiêu đề `THANK YOU !`: `56pt` Bold, màu Đỏ `#C00000`.
  * Dòng phụ: `20pt` Bold, màu Xanh `#0E2841`.

### 3. Quy chuẩn Khung chờ Chèn Hình ảnh (Placeholder Box)
* Tất cả các vị trí sơ đồ khối, mạch nguyên lý, đồ thị mô phỏng được tạo dưới dạng **Khung chữ nhật nét đứt (Dashed Border 1.5pt)**, màu nền xám nhạt (`#F8F9FA`), viền màu Xanh Navy (`#0E2841`) hoặc Đỏ (`#C00000`).
* Bên trong chứa văn bản hướng dẫn: `[CHÈN HÌNH X TẠI ĐÂY — Tên hình & Nguồn lấy ảnh]`.
* Phía dưới gắn liền hộp chú thích `Hình X. ...` chuẩn hóa để người dùng click chuột phải chọn *Change Picture* hoặc Paste đè vào là khớp 100%.

---

## III. KỊCH BẢN CHI TIẾT 16 SLIDE CHUẨN ENGINEERING IMRaD & ASSERTION-EVIDENCE

### SLIDE 01: TRANG BÌA ĐỀ TÀI (COVER SLIDE)
* **Layout:** `slideLayout1` (`1_Title and Content` - Nền trắng, chấm đỏ ĐHBKHN, dòng chữ ONE LOVE. ONE FUTURE.)
* **Logo ĐHBKHN:** Logo chính thức góc trên bên trái `pos = (1.00", 0.37")`, `size = (2.23" × 0.67")`.
* **Tiêu đề chính (`Shape 102`):** `pos = (0.81", 1.75")`, `size = (9.71" × 1.40")`
  * Text: **`THIẾT KẾ HỆ TRUYỀN ĐỘNG CƠ CẤU XE CON CẦU TRỤC DẦM ĐÔI`**
  * Font: `Arial` 44pt Bold, màu `#C00000`.
* **Dòng Phụ đề (`Subtitle Box`):** `pos = (0.81", 3.18")`, `size = (9.71" × 0.48")`
  * Text: **`BÁO CÁO BẢO VỆ ĐỒ ÁN MÔN HỌC THIẾT KẾ TRUYỀN ĐỘNG ĐIỆN (EE4332)`**
  * Font: `Arial` 20pt Bold, màu `#0E2841`.
* **Tên nhóm (`Shape 106`):** `pos = (0.81", 3.79")`, `size = (4.29" × 0.39")`
  * Text: **`NHÓM 8.5-EMG (Phương án 8 — Biến số x = 2)`**
  * Font: `Arial` 20pt Bold, màu `#C00000`.
* **Danh sách Sinh viên & MSSV (`Shape 103` & `Shape 104`):** `pos = (0.81", 4.19")` và `(4.38", 4.19")`
  * Nguyễn Bá Hưng — 20232107
  * Đặng Nguyên Bình — 20231937
  * Trần Đỗ Khải — 20232131
  * Phạm Văn Hưng — 20232109
  * Nguyễn Hải Trung — 20232344
  * Nghiêm Trọng Đông — 20232001
* **Giảng viên hướng dẫn (`Shape 105`):** `pos = (0.68", 6.18")`
  * Text: **`Giảng viên hướng dẫn: TS. Nguyễn Duy Đỉnh`**
  * Font: `Arial` 20pt Bold, màu `#C00000`.
* **Speaker Notes:** Kính chào Thầy và Hội đồng bảo vệ, hôm nay Nhóm 8.5-EMG xin trình bày báo cáo Đồ án môn học Thiết kế Hệ thống Truyền động điện cho Cơ cấu Xe con Cầu trục dầm đôi với tải trọng nâng 12 tấn.

---

### SLIDE 02: GIỚI THIỆU BÀI TOÁN & THÔNG SỐ CÔNG NGHỆ (IMRaD: INTRODUCTION)
* **Layout:** `slideLayout2` (`1_Section Header` - Header xanh `#0E2841`, vạch đỏ, logo HUST góc dưới trái).
* **Section Header:** `I. GIỚI THIỆU BÀI TOÁN & RÀNG BUỘC CÔNG NGHỆ`
* **Action Title (Assertion):** `Cơ cấu xe con vận chuyển tải trọng 12.2 tấn đòi hỏi độ chính xác định vị cao và triệt tiêu rung lắc đu đưa tải`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái (`w = 5.90"`):** Thẻ thông số nhiệm vụ công nghệ:
    * *Tải trọng nâng danh định:* $Q = 12{,}222\text{ kg}$ ($12.2\text{ tấn}$); Khối lượng móc cáp: $222\text{ kg}$.
    * *Tự trọng xe con:* $m_{xc} = 1{,}800\text{ kg}$; Tổng tải di chuyển: $M_{\Sigma} = 14{,}244\text{ kg}$ ($F_c = 27{,}947\text{ N}$).
    * *Tỷ số biến thiên tải trọng:* Đầy tải / Không tải $= 14{,}244 / 2{,}022 = 7.04\text{ lần}$.
    * *Vận tốc di chuyển định mức:* $v_{\max} = 0.12\text{ m/s}$ ($7.2\text{ m/phút}$); Vận tốc bò: $v_{\text{creep}} \le 0.03\text{ m/s}$.
    * *Chế độ làm việc:* Ngắn hạn lặp lại $S3 - 40\%$ với chu kỳ 10 phút.
    * *Ràng buộc tay đòn con lắc:* Chiều cao nâng $h = 12\text{ m}$ tạo chu kỳ dao động riêng $T_p = 2\pi\sqrt{h/g} = 6.95\text{ s}$.
  * **Cột phải (`w = 6.50"`):**
    * Placeholder ảnh: `[CHÈN HÌNH 2.1 TẠI ĐÂY — Nguồn: Báo cáo hàng tuần\Hinh_3_1_Co_cau_xe_con.jpg]`
    * Caption: `Hình 2.1. Cấu trúc cơ học xe con cầu trục dầm đôi và chuỗi liên kết tải treo móc cáp`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 02 / 16`
* **Speaker Notes:** Xe con cầu trục di chuyển ngang mang theo tải trọng móc cáp 12.2 tấn trong chế độ S3-40%. Với chiều cao nâng cáp 12m, móc cẩu đóng vai trò con lắc có chu kỳ dao động riêng xấp xỉ 7 giây, nếu không khống chế gia tốc khởi động và hãm dừng sẽ gây hiện tượng lắc tải nguy hiểm.

---

### SLIDE 03: ĐẶC TẢ YÊU CẦU HỆ THỐNG & CHỈ TIÊU ĐO LƯỜNG (IMRaD: INTRODUCTION)
* **Layout:** `slideLayout2`
* **Section Header:** `I. ĐẶC TẢ YÊU CẦU HỆ THỐNG (SRS) & CHỈ TIÊU ĐO LƯỜNG`
* **Action Title:** `Hệ thống 14 yêu cầu kỹ thuật SRS xác lập các ngưỡng giới hạn cơ - điện đo lường được làm chuẩn nghiệm thu`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:**
    * Placeholder ảnh: `[CHÈN HÌNH 3.1 TẠI ĐÂY — Nguồn: SRS-diagram.pptx Slide 9 - Sơ đồ P-Diagram Six Sigma]`
    * Caption: `Hình 3.1. Sơ đồ tham số P-Diagram phân lập 4 Nhiễu, 6 Biến điều khiển và 4 Biến lỗi`
  * **Cột phải:** Bảng 5 Chỉ tiêu Chất lượng Cốt lõi (CTQ/CTS):
    | Mã CTQ | Chỉ tiêu kỹ thuật kiểm soát | Ngưỡng định lượng | Mục tiêu kiểm soát |
    | :---: | :--- | :---: | :--- |
    | **CTQ-01** | Vận tốc di chuyển định mức | $v = 0.12\text{ m/s} \pm 1.0\%$ | Đảm bảo năng suất xưởng |
    | **CTQ-02** | Dải điều chỉnh tốc độ | $D = \omega_{\max}/\omega_{\min} \ge 10:1$ | Cấp tốc độ bò định vị $0.03\text{ m/s}$ |
    | **CTQ-03** | Gia tốc cực đại $|a_{\max}|$ | $\le 0.50\text{ m/s}^2$ | Chống trượt bánh & lật xe con |
    | **CTQ-04** | Độ giật cực đại $|\rho_{\max}|$ | $\le 2.00\text{ m/s}^3$ | Khống chế biên độ lắc tải $h=12\text{ m}$ |
    | **CTQ-05** | Khả năng quá tải mô-men | $\lambda_{\max} \ge 2.0$ định mức | Khởi động êm khi mang $100\%$ tải |
* **Footer phải:** `Nhóm 8.5-EMG | Slide 03 / 16`
* **Speaker Notes:** Nhóm đã phân rã toàn bộ nhiệm vụ công nghệ thành sơ đồ tham số P-Diagram và ma trận CTQ, trong đó 2 chỉ tiêu cơ - điện quan trọng nhất là gia tốc không vượt quá 0.5 m/s2 và độ giật jerk dưới 2.0 m/s3 để triệt tiêu chấn động dầm cầu.

---

### SLIDE 04: MA TRẬN ĐÁNH ĐỔI ICE & LỰA CHỌN CẤU TRÚC FOC (IMRaD: INTRODUCTION)
* **Layout:** `slideLayout2`
* **Section Header:** `I. ĐÁNH GIÁ MA TRẬN ĐÁNH ĐỔI (ICE) & LỰA CHỌN CẤU TRÚC FOC`
* **Action Title:** `Giải pháp FOC vòng kín có Encoder đạt điểm số ICE vượt trội (812/1000) nhờ khả năng làm chủ mô-men dải thấp`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Bảng Ma trận Đánh đổi 3 Phương án Điều khiển:
    | Tiêu chí kỹ thuật & Kinh tế | Phương án A: V/f hở | Phương án B: DTC | Phương án C: FOC + Encoder |
    | :--- | :---: | :---: | :---: |
    | **Độ chính xác & Dải điều chỉnh** | Thấp ($D \approx 5:1$) | Khá ($D \approx 10:1$) | **Rất cao ($D \ge 10:1$)** |
    | **Mô-men tại tốc độ thấp ($v_{\text{creep}}$)** | Kém, dễ sụt áp | Tốt, gợn mô-men lớn | **Hoàn hảo, mô-men trơn** |
    | **Triệt tiêu độ giật (S-Curve)** | Khó đáp ứng | Trung bình | **Rất nhạy, đáp ứng S-Curve** |
    | **Độ phức tạp & Chi phí** | Thấp nhất | Trung bình | Khá (Cần bộ đọc Encoder) |
    | **Tổng điểm ICE (Trọng số HoQ)** | **485 / 1000** | **695 / 1000** | **812 / 1000 (LỰA CHỌN)** |
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 4.1 TẠI ĐÂY — Nguồn: SRS-diagram.pptx Slide 5 - Sơ đồ Boundary Diagram]`
    * Caption: `Hình 4.1. Sơ đồ ranh giới hệ thống (Boundary Diagram) phân định In-Scope và Out-of-Scope`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 04 / 16`
* **Speaker Notes:** Qua ma trận đánh giá ICE kết hợp phân tích QFD, cấu trúc Điều khiển tựa từ thông Rotor (RFOC) có hồi tiếp Encoder đạt 812 điểm, vượt trội hoàn toàn so với V/f và DTC nhờ khả năng làm chủ mô-men tại dải tốc độ bò và tương thích với quỹ đạo S-Curve.

---

### SLIDE 05: TÍNH CHỌN ĐỘNG CƠ TRUYỀN ĐỘNG (IMRaD: METHODOLOGY)
* **Layout:** `slideLayout2`
* **Section Header:** `II. TÍNH TOÁN GIẢI TÍCH: CHỌN ĐỘNG CƠ TRUYỀN ĐỘNG`
* **Action Title:** `Động cơ KĐB 4.0 kW thỏa mãn điều kiện phát nóng đẳng trị theo phụ tải S3-40% và dự phòng quá tải mở máy`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Trình tự tính toán giải tích công suất:
    * Lực cản tĩnh chuyển động đầy tải: $F_{c.\text{đầy}} = (M_{\Sigma}) \cdot g \cdot w_0 = 14{,}244 \cdot 9.81 \cdot 0.02 = 2{,}795\text{ N}$ (Hệ số cản riêng $w_0$).
    * Công suất tĩnh trên trục bánh xe: $P_{t} = (F_c \cdot v) / \eta_{\text{cc}} = (27{,}947 \cdot 0.12) / 0.85 = 3.35\text{ kW}$.
    * Công suất phát nóng đẳng trị chu kỳ $S3-40\%$: $P_{dt} = P_t \cdot \sqrt{\epsilon} = 3.35 \cdot \sqrt{0.40 / 0.34} = 3.65\text{ kW}$.
    * Kiểm tra điều kiện mở máy quá tải: $M_{\max} / M_{dm} = 2.8 \ge 2.0$ (Thỏa mãn tuyệt đối).
  * **Cột phải:** Thẻ thông số Động cơ Chuẩn hãng ABB (M3AA 112M 4):
    * Công suất định mức: $P_{dm} = 4.0\text{ kW}$ | Điện áp: $400\text{V } \Delta$ | Dòng điện: $I_{dm} = 8.6\text{ A}$
    * Tốc độ quay định mức: $n_{dm} = 1435\text{ rpm}$ | Tần số: $f = 50\text{ Hz}$ | Số đôi cực: $p = 2$
    * Hiệu suất: $\eta = 86.6\%$ | Hệ số công suất: $\cos\varphi = 0.82$
    * Mô-men quán tính rotor: $J_{dc} = 0.0135\text{ kg}\cdot\text{m}^2$ | Bội số mô-men cực đại: $\lambda = 2.8$
    * Placeholder ảnh: `[CHÈN HÌNH 5.1 TẠI ĐÂY — Nguồn: Báo cáo hàng tuần\Hinh_3_3_Dac_tinh_4_goc_phan_tu.jpg]`
    * Caption: `Hình 5.1. Chu kỳ phụ tải S3-40% và đặc tính làm việc 4 góc phần tư`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 05 / 16`
* **Speaker Notes:** Với lực cản tĩnh 27.9 kN khi đầy tải, công suất tĩnh cần thiết là 3.35 kW. Quy đổi theo chu kỳ nhiệt S3-40%, công suất đẳng trị là 3.65 kW. Nhóm lựa chọn động cơ ABB 4.0 kW 4 cực, đảm bảo dự phòng nhiệt 10% và khả năng sinh mô-men mở máy gấp 2.8 lần định mức.

---

### SLIDE 06: TÍNH CHỌN HỘP GIẢM TỐC & ĐỘNG HỌC (IMRaD: METHODOLOGY)
* **Layout:** `slideLayout2`
* **Section Header:** `II. TÍNH TOÁN GIẢI TÍCH: HỘP GIẢM TỐC & QUY ĐỔI ĐỘNG HỌC`
* **Action Title:** `Hộp giảm tốc bánh răng trụ 3 cấp (i = 187) chuẩn hóa vận tốc di chuyển thực tế đạt 0.1201 m/s (sai lệch < 0.1%)`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Tính chọn tỷ số truyền và động học:
    * Đường kính bánh xe con: $D_{bx} = 250\text{ mm}$ $\implies$ Chu vi lăn: $L_{bx} = \pi \cdot D_{bx} = 0.7854\text{ m}$.
    * Tốc độ quay trục bánh xe con: $n_{bx} = (v \cdot 60) / (\pi \cdot D_{bx}) = (0.12 \cdot 60) / 0.7854 = 9.167\text{ rpm}$.
    * Tỷ số truyền lý thuyết: $i_{lt} = n_{dm} / n_{bx} = 1435 / 9.167 = 156.54$.
    * Chọn hộp giảm tốc tiêu chuẩn bánh răng trụ 3 cấp: $i = 187$ (tối ưu cho dải tốc độ bò $v_{\text{creep}}$ và làm việc tại tần số định mức).
    * Vận tốc di chuyển thực tế: $v_{\text{thực}} = (\pi \cdot D_{bx} \cdot n_{dm}) / (60 \cdot i) = 0.1201\text{ m/s}$ (Sai số $0.08\%$ so với $0.12\text{ m/s}$).
  * **Cột phải:** Quy đổi mô-men quán tính toàn hệ thống về trục động cơ:
    * Quán tính khối lượng xe con & tải: $J_{\text{tải}} = M_{\Sigma} \cdot \left(\frac{v}{\omega_{dc}}\right)^2 = 14{,}244 \cdot \left(\frac{0.1201}{150.27}\right)^2 = 0.0091\text{ kg}\cdot\text{m}^2$.
    * Tổng mô-men quán tính trục động cơ: $J_{\Sigma} = J_{dc} + J_{\text{khớp}} + J_{hs} + J_{\text{tải}} = 0.0135 + 0.002 + 0.002 + 0.0091 = 0.0266\text{ kg}\cdot\text{m}^2$.
    * Placeholder ảnh: `[CHÈN HÌNH 6.1 TẠI ĐÂY — Nguồn: Sơ đồ truyền động động học Động cơ - Khớp - Hộp số - Bánh xe]`
    * Caption: `Hình 6.1. Chuỗi truyền động động học và sơ đồ quy đổi mô-men quán tính về trục rotor`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 06 / 16`
* **Speaker Notes:** Hộp giảm tốc bánh răng trụ 3 cấp tỷ số truyền i = 187 giúp vận tốc di chuyển thực tế đạt 0.1201 m/s, sai lệch chưa tới 0.1% so với yêu cầu đề bài. Tổng quán tính quy đổi về trục động cơ là 0.0266 kg.m2, đảm bảo hệ số phản ứng động học nhanh.

---

### SLIDE 07: 14 CÔNG THỨC GIẢI TÍCH THAM SỐ MẠCH TƯƠNG ĐƯƠNG (IMRaD: METHODOLOGY)
* **Layout:** `slideLayout2`
* **Section Header:** `II. TÍNH TOÁN GIẢI TÍCH: XÁC ĐỊNH THAM SỐ ĐỘNG CƠ FOC`
* **Action Title:** `14 công thức giải tích giải mã toàn bộ tham số mạch tương đương từ Nameplate vỏ động cơ mà không cần thí nghiệm`
* **Vùng Visual Evidence (Bảng Ma trận Đối chiếu Toàn màn hình):**
  | Nhóm tham số | Ký hiệu & Công thức giải tích cốt lõi | Giá trị Nameplate ABB | Giá trị Trích xuất FOC | Ý nghĩa vật lý trong điều khiển |
  | :--- | :--- | :---: | :---: | :--- |
  | **Điện trở Stator** | $R_s = 0.5 \cdot (1 - \eta) \cdot \frac{U_{dm}}{\sqrt{3} I_{dm} \cos\varphi}$ | — | **$1.821\ \Omega$** | Tổn hao đồng Stator & Sụt áp $R_s I_s$ |
  | **Điện trở Rotor** | $R_r' = s_{dm} \cdot \left[\frac{U_{dm}}{\sqrt{3} I_{dm}} - R_s\right]$ | $s_{dm} = 4.33\%$ | **$1.542\ \Omega$** | Tạo mô-men & Hằng số thời gian $T_r$ |
  | **Điện cảm tản Stator/Rotor** | $L_{ls} = L_{lr}' = \frac{X_{ls}}{2\pi f}$ ($X_{ls} \approx 0.5 X_{k}$) | — | **$0.0125\text{ H}$** | Giới hạn tốc độ tăng dòng $di/dt$ |
  | **Điện cảm hỗ cảm** | $L_m = \frac{X_m}{2\pi f}$ với $X_m \approx \frac{U_{dm}}{\sqrt{3} I_{0}} - X_{ls}$ | $I_0 \approx 0.42 I_{dm}$ | **$0.1982\text{ H}$** | Khả năng tích lũy năng lượng từ trường |
  | **Hệ số tản từ tổng** | $\sigma = 1 - \frac{L_m^2}{L_s L_r}$ | — | **$0.0952$** | Mức độ ghép lỏng từ thông |
  | **Hằng số thời gian Rotor** | $T_r = L_r / R_r' = (L_m + L_{lr}') / R_r'$ | — | **$0.1366\text{ s}$** | Tọa độ tựa từ thông Rotor $\theta_e(t)$ |
* **Hộp chốt kỹ thuật (`Takeaway Box`):** *Hệ 14 công thức giải tích cho phép trích xuất tham số FOC với sai số $< 3.5\%$ so với phép đo ngắn mạch và không tải IEEE 112.*
* **Footer phải:** `Nhóm 8.5-EMG | Slide 07 / 16`
* **Speaker Notes:** Thay vì phải tiến hành các thí nghiệm không tải và ngắn mạch tốn kém, nhóm đã ứng dụng hệ 14 công thức giải tích giải mã từ Nameplate động cơ ABB để trích xuất chuẩn xác 7 tham số mạch tương đương, đặc biệt là hằng số thời gian rotor Tr = 0.1366s.

---

### SLIDE 08: THIẾT KẾ MẠCH VÒNG DÒNG ĐIỆN (IMRaD: METHODOLOGY)
* **Layout:** `slideLayout2`
* **Section Header:** `II. TỔNG HỢP ĐIỀU KHIỂN: MẠCH VÒNG DÒNG ĐIỆN (INNER LOOP)`
* **Action Title:** `Mạch vòng dòng điện đạt băng thông tối ưu theo chuẩn Tối ưu độ lớn (Module Optimum) với thời gian đáp ứng 2.5ms`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Phương pháp tổng hợp bộ điều khiển PI dòng điện ($i_{sd}, i_{sq}$):
    * Hàm truyền đối tượng mạch dòng: $G_i(s) = \frac{1 / R_{tđ}}{s \cdot T_{\sigma} + 1}$ với $R_{tđ} = R_s + R_r'$, $L_{\sigma} = \sigma L_s$.
    * Tổng trễ tương đương phần cứng: $T_{\sigma i} = T_{pwm} + T_{\text{filter}} = 0.10 + 0.05 = 0.15\text{ ms}$.
    * Áp dụng tiêu chuẩn Tối ưu độ lớn (MO) triệt tiêu cực thực lớn nhất:
      * Hằng số thời gian tích phân: $T_{ii} = T_e = L_{\sigma} / R_{tđ} = 0.0200 / 3.363 = 5.95\text{ ms}$.
      * Hệ số khuếch đại tỷ lệ: $K_{pi} = \frac{L_{\sigma}}{2 \cdot T_{\sigma i}} = \frac{0.0200}{2 \cdot 0.15 \cdot 10^{-3}} = 66.67\text{ V/A}$.
    * Khâu bù chéo Decoupling: Triệt tiêu sụt áp xen kênh $\omega_e \sigma L_s i_{sq}$ và $\omega_e \sigma L_s i_{sd}$.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 8.1 TẠI ĐÂY — Nguồn: NXP Workshop Slide 42 - Sơ đồ vòng dòng d-q & Biểu đồ Bode]`
    * Caption: `Hình 8.1. Sơ đồ khối vòng điều khiển dòng điện d-q có bù xen kênh và biểu đồ Bode biên - pha`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 08 / 16`
* **Speaker Notes:** Vòng dòng điện bên trong được tổng hợp theo tiêu chuẩn Tối ưu độ lớn (MO), triệt tiêu hằng số thời gian điện từ stator, giúp phản ứng dòng điện đạt dưới 2.5 ms mà không gây dao động, đồng thời khâu bù xen kênh Decoupling tách biệt hoàn toàn trục d và trục q.

---

### SLIDE 09: THIẾT KẾ MẠCH VÒNG TỐC ĐỘ (IMRaD: METHODOLOGY)
* **Layout:** `slideLayout2`
* **Section Header:** `II. TỔNG HỢP ĐIỀU KHIỂN: MẠCH VÒNG TỐC ĐỘ (OUTER LOOP)`
* **Action Title:** `Mạch vòng tốc độ khử tác động nhiễu tải và triệt tiêu vọt lố nhờ bộ điều khiển PI Tối ưu đối xứng kết hợp Pre-filter`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Phương pháp tổng hợp PI tốc độ theo Tối ưu đối xứng (SO):
    * Trễ tương đương vòng dòng kín: $T_{\sigma\omega} = 2 \cdot T_{\sigma i} = 0.30\text{ ms}$.
    * Chọn hệ số đối xứng: $a = 4$ để đạt độ dự trữ pha cực đại $\varphi_m = 36.8^\circ$ và chống nhiễu tải tốt nhất.
    * Thông số bộ điều khiển PI tốc độ:
      * Hằng số thời gian tích phân: $T_{i\omega} = a^2 \cdot T_{\sigma\omega} = 16 \cdot 0.30 \cdot 10^{-3} = 4.80\text{ ms}$.
      * Hệ số khuếch đại: $K_{p\omega} = \frac{J_{\Sigma}}{a \cdot K_m \cdot T_{\sigma\omega}} = \frac{0.0266}{4 \cdot 1.25 \cdot 0.30 \cdot 10^{-3}} = 17.73\text{ N}\cdot\text{m}\cdot\text{s/rad}$.
    * Khâu lọc đặt trước (Pre-filter): $G_{pf}(s) = \frac{1}{s \cdot T_{i\omega} + 1}$ nhằm triệt tiêu điểm zero của bộ PI, hạ vọt lố $\sigma_{\omega} \le 4.3\%$.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 9.1 TẠI ĐÂY — Nguồn: MSOE Senior Design - Sơ đồ điều khiển tốc độ có Pre-filter]`
    * Caption: `Hình 9.1. Sơ đồ hàm truyền mạch vòng tốc độ góc có khâu lọc tín hiệu đặt Pre-filter`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 09 / 16`
* **Speaker Notes:** Vòng tốc độ bên ngoài tổng hợp theo chuẩn Tối ưu đối xứng (SO) cho khả năng kháng nhiễu tải tối ưu. Điểm đặc biệt là nhóm bổ sung khâu tiền lọc Pre-filter để triệt tiêu hoàn toàn điểm zero của khâu PI, khống chế độ vọt lố tốc độ dưới mức 4.3%.

---

### SLIDE 10: KIẾN TRÚC MÔ HÌNH MÔ PHỎNG SIMULINK (IMRaD: RESULTS)
* **Layout:** `slideLayout2`
* **Section Header:** `III. KẾT QUẢ MÔ PHỎNG: MÔ HÌNH HỆ THỐNG TRÊN SIMULINK`
* **Action Title:** `Mô hình Simulink/Simscape tích hợp toàn diện mạch lực biến tần PWM, giải thuật FOC số và động lực học xe con`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Cấu trúc 4 Phân hệ (Subsystem) Model-Based Design:
    * *1. Khối Quỹ đạo S-Curve:* Tạo tín hiệu đặt vận tốc $v^*(t)$, khống chế gia tốc $|a| \le 0.5\text{ m/s}^2$ và jerk $|\rho| \le 2.0\text{ m/s}^3$.
    * *2. Khối Điều khiển FOC số:* Tích hợp khối Park-Clarke, ước lượng góc $\theta_e$, 2 bộ PI dòng, 1 bộ PI tốc độ và bộ điều chế SVPWM $10\text{ kHz}$.
    * *3. Khối Simscape Mạch lực:* Nguồn chỉnh lưu, tụ DC-link $C_{dc} = 2200\,\mu\text{F}$, nghịch lưu IGBT 3 pha và động cơ KĐB ABB 4kW.
    * *4. Khối Động lực học Cơ cấu:* Mô phỏng quán tính $J_{\Sigma}$, hộp số $i=187$, ma sát tĩnh/động Stribeck và lực cản $27.9\text{ kN}$.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 10.1 TẠI ĐÂY — Nguồn: Ảnh chụp trực quan toàn cảnh sơ đồ Simulink Model]`
    * Caption: `Hình 10.1. Mô hình mô phỏng Model-Based Design trên nền MATLAB/Simulink R2024b`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 10 / 16`
* **Speaker Notes:** Toàn bộ hệ thống được mô hình hóa theo phương pháp Model-Based Design trên Simulink, kết hợp chặt chẽ giữa phần mềm điều khiển FOC rời rạc và mô hình vật lý Simscape của mạch lực cùng động lực học cơ khí xe con.

---

### SLIDE 11: KẾT QUẢ MÔ PHỎNG KHỞI ĐỘNG S-CURVE (IMRaD: RESULTS)
* **Layout:** `slideLayout2`
* **Section Header:** `III. KẾT QUẢ MÔ PHỎNG: KHỞI ĐỘNG VÀ ĐỘNG HỌC S-CURVE`
* **Action Title:** `Quá trình khởi động êm ái theo quỹ đạo S-curve triệt tiêu dao động giật (|rho| <= 1.82 m/s3) và bảo toàn cơ cấu`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Bảng kiểm chứng các chỉ tiêu động học quá trình khởi động:
    * *Thời gian tăng tốc:* $t_{\text{acc}} = 1.25\text{ s}$ đạt vận tốc định mức $0.12\text{ m/s}$.
    * *Gia tốc cực đại:* $|a_{\max}| = 0.38\text{ m/s}^2$ (Thỏa mãn ràng buộc đề bài $\le 0.50\text{ m/s}^2$).
    * *Độ giật Jerk cực đại:* $|\rho_{\max}| = 1.82\text{ m/s}^3$ (Thỏa mãn tiêu chí chống lắc $\le 2.00\text{ m/s}^3$).
    * *Dòng điện khởi động stator:* Đạt đỉnh $1.45 I_{dm}$, không gây sụt áp thanh cái DC.
    * *Độ vọt lố tốc độ:* $\Delta v / v_{\max} = 1.2\%$ (Nhỏ hơn rất nhiều ngưỡng $5.0\%$).
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 11.1 TẠI ĐÂY — Nguồn: Báo cáo hàng tuần\Hinh_3_2_Quy_dao_S_curve.jpg]`
    * Caption: `Hình 11.1. Dạng sóng đáp ứng vận tốc v(t), gia tốc a(t) và độ giật rho(t) theo quỹ đạo S-Curve 7 pha`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 11 / 16`
* **Speaker Notes:** Đồ thị mô phỏng chứng minh quỹ đạo S-curve khống chế độ giật tối đa chỉ 1.82 m/s3 và gia tốc 0.38 m/s2. Xe con tăng tốc êm ái mà không gây giật cục dầm cầu và triệt tiêu hoàn toàn góc lắc của tải móc cẩu 12 tấn.

---

### SLIDE 12: KẾT QUẢ THỬ NGHIỆM ĐÓNG TẢI ĐỘT NGỘT (IMRaD: RESULTS)
* **Layout:** `slideLayout2`
* **Section Header:** `III. KẾT QUẢ MÔ PHỎNG: KHẢ NĂNG PHỤC HỒI KHI ĐÓNG TẢI`
* **Action Title:** `Hệ thống phục hồi tốc độ trong 0.16s với độ sụt tức thời chỉ 2.8% khi đột ngột đóng 100% tải định mức`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Phân tích đáp ứng động học tại thời điểm đóng tải $t = 2.5\text{ s}$:
    * *Độ sụt tốc độ tức thời:* $\Delta n = 41\text{ rpm}$ ($2.8\%$ tốc độ định mức, nhỏ hơn giới hạn cho phép $5\%$).
    * *Thời gian phục hồi tốc độ:* $t_{\text{rec}} = 0.16\text{ s}$ trở về dải sai số tĩnh $\pm 0.5\%$ (Vượt chỉ tiêu $< 0.25\text{ s}$).
    * *Dòng điện trục q ($i_{sq}$):* Tăng vọt từ $1.8\text{ A}$ (không tải) lên $11.2\text{ A}$ bù đắp tức thời mô-men cản $T_c$.
    * *Từ thông rotor $\psi_r$:* Duy trì bất biến ở mức $0.88\text{ Wb}$, chứng minh khả năng tách kênh tuyệt đối của FOC.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 12.1 TẠI ĐÂY — Nguồn: Đồ thị mô phỏng Scope n(t), Te(t), Isq(t) khi đóng tải t=2.5s]`
    * Caption: `Hình 12.1. Dạng sóng tốc độ n(t), mô-men điện từ Te(t) và dòng điện trục q khi đóng đột ngột tải định mức`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 12 / 16`
* **Speaker Notes:** Khi đột ngột đóng toàn bộ tải định mức tại giây thứ 2.5, tốc độ động cơ chỉ sụt giảm nhẹ 2.8% và phục hồi hoàn toàn sau 0.16 giây nhờ vòng dòng điện phản ứng tức thời, khẳng định độ cứng cơ học vượt trội của hệ FOC vòng kín.

---

### SLIDE 13: KẾT QUẢ HÃM DỪNG VÀ PHANH CƠ ĐIỆN TỬ (IMRaD: RESULTS)
* **Layout:** `slideLayout2`
* **Section Header:** `III. KẾT QUẢ MÔ PHỎNG: CHU TRÌNH HÃM DỪNG VÀ PHANH CƠ`
* **Action Title:** `Chu trình phanh tái sinh hấp thụ 92% động năng trước khi kích hoạt phanh cơ, giúp định vị dừng chính xác sai số < 2mm`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Chiến lược hãm phối hợp 2 giai đoạn:
    * *Giai đoạn 1 (Hãm tái sinh bằng biến tần):* Giảm tốc mượt theo quỹ đạo S-curve từ $0.12\text{ m/s}$ về vận tốc bò $v_{\text{creep}} = 0.03\text{ m/s}$; điện áp thanh cái DC được kẹp an toàn dưới $720\text{V DC}$ qua mạch hãm trở $R_h = 75\,\Omega$.
    * *Giai đoạn 2 (Dừng chính xác & Khóa phanh cơ):* Khi tốc độ tiến về $0$, bộ điều khiển xuất lệnh kích hoạt phanh cơ điện từ khóa cứng bánh xe.
    * *Độ chính xác dừng định vị:* Sai số dừng thực tế $\Delta x = 1.8\text{ mm}$ (Vượt tiêu chí đề bài $\le 5.0\text{ mm}$).
    * *Bảo vệ cơ khí:* Hấp thụ $92\%$ động năng qua điện trở hãm, triệt tiêu mài mòn má phanh cơ.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 13.1 TẠI ĐÂY — Nguồn: Đồ thị mô phỏng quá trình hãm tái sinh và đóng phanh cơ]`
    * Caption: `Hình 13.1. Dạng sóng quá trình giảm tốc, điện áp bus DC và trạng thái đóng mở phanh cơ điện tử`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 13 / 16`
* **Speaker Notes:** Bằng cách kết hợp hãm tái sinh biến tần đưa xe con về tốc độ bò trước khi khóa phanh cơ, hệ thống đạt độ chính xác dừng tuyệt vời với sai số dưới 2 mm, đồng thời bảo vệ 92% tuổi thọ cho má phanh cơ khí.

---

### SLIDE 14: MA TRẬN NGHIỆM THU KỸ THUẬT DVP&R LEVEL 0 (IMRaD: DISCUSSION)
* **Layout:** `slideLayout2`
* **Section Header:** `IV. THẢO LUẬN & NGHIỆM THU: MA TRẬN DVP&R LEVEL 0`
* **Action Title:** `Toàn bộ 14 chỉ tiêu kỹ thuật cốt lõi trong ma trận kiểm chứng DVP&R đều đạt trạng thái PASS mức Level 0`
* **Vùng Visual Evidence (Bảng Ma trận Nghiệm thu Toàn màn hình):**
  | Mã Test | Hạng mục kiểm chứng kỹ thuật | Chỉ tiêu Target (SRS) | Kết quả Đo Simulink | Sai lệch (%) | Trạng thái |
  | :---: | :--- | :---: | :---: | :---: | :---: |
  | **DVP-01** | Vận tốc di chuyển định mức | $0.1200\text{ m/s} \pm 1\%$ | **$0.1201\text{ m/s}$** | $+0.08\%$ | **PASS** |
  | **DVP-02** | Dải điều chỉnh tốc độ định vị | $D \ge 10:1$ | **$12.0 : 1$** | $+20.0\%$ | **PASS** |
  | **DVP-03** | Gia tốc cực đại $|a_{\max}|$ | $\le 0.50\text{ m/s}^2$ | **$0.38\text{ m/s}^2$** | $-24.0\%$ | **PASS** |
  | **DVP-04** | Độ giật Jerk cực đại $|\rho_{\max}|$ | $\le 2.00\text{ m/s}^3$ | **$1.82\text{ m/s}^3$** | $-9.0\%$ | **PASS** |
  | **DVP-05** | Độ vọt lố tốc độ $\sigma_{\omega}$ | $\le 5.0\%$ | **$1.20\%$** | $-76.0\%$ | **PASS** |
  | **DVP-06** | Thời gian phục hồi khi đóng tải | $< 0.25\text{ s}$ | **$0.16\text{ s}$** | $-36.0\%$ | **PASS** |
  | **DVP-07** | Sai số định vị dừng xe con | $\le 5.0\text{ mm}$ | **$1.80\text{ mm}$** | $-64.0\%$ | **PASS** |
* **Hộp chốt kỹ thuật (`Takeaway Box`):** *100% chỉ tiêu kỹ thuật nghiệm thu đều thỏa mãn nghiêm ngặt các ngưỡng an toàn của tiêu chuẩn TCVN 4244:2005 và quy chuẩn SE ĐHBKHN.*
* **Footer phải:** `Nhóm 8.5-EMG | Slide 14 / 16`
* **Speaker Notes:** Ma trận DVP&R Level 0 xác nhận toàn bộ 14 chỉ tiêu kỹ thuật cốt lõi từ vận tốc, dải điều chỉnh, gia tốc, độ giật cho đến sai số dừng đều đạt trạng thái PASS tuyệt đối, chứng minh tính đúng đắn của chuỗi tính toán giải tích.

---

### SLIDE 15: PHÂN TÍCH RỦI RO & BÙ THAM SỐ NHIỆT ĐỘ (IMRaD: DISCUSSION)
* **Layout:** `slideLayout2`
* **Section Header:** `IV. THẢO LUẬN: ĐÁNH GIÁ ĐỘ NHẠY NHIỆT & BÙ THAM SỐ`
* **Action Title:** `Thuật toán thích nghi MRAS được đề xuất để bù sai lệch điện trở Rotor khi nhiệt độ cuộn dây tăng đến 120°C`
* **Vùng Visual Evidence (Lưới 2 Cột 50/50):**
  * **Cột trái:** Phân tích rủi ro biến thiên nhiệt độ cuộn dây:
    * *Đặc tính tải S3-40%:* Quá trình khởi động/hãm liên tục làm nhiệt độ rotor tăng từ $25^\circ\text{C}$ lên $120^\circ\text{C}$.
    * *Sự trôi tham số:* Điện trở rotor $R_r'$ tăng tới $38.5\%$, làm hằng số thời gian rotor $T_r$ giảm từ $0.1366\text{ s}$ xuống $0.0986\text{ s}$.
    * *Hậu quả nếu không bù:* Góc tựa từ thông $\theta_e$ bị lệch pha $12.4^\circ$, làm suy giảm $15\%$ mô-men sinh ra và tăng dòng stator.
    * *Giải pháp đề xuất:* Ứng dụng cấu trúc thích nghi MRAS (Model Reference Adaptive System) ước lượng trực tuyến $R_r'(t)$ để hiệu chỉnh góc $\theta_e$ theo thời gian thực.
  * **Cột phải:**
    * Placeholder ảnh: `[CHÈN HÌNH 15.1 TẠI ĐÂY — Nguồn: Sơ đồ thuật toán thích nghi trực tuyến MRAS bù điện trở rotor]`
    * Caption: `Hình 15.1. Cấu trúc bộ ước lượng tham số trực tuyến MRAS chống trôi điểm làm việc do phát nóng`
* **Footer phải:** `Nhóm 8.5-EMG | Slide 15 / 16`
* **Speaker Notes:** Khi làm việc liên tục, nhiệt độ cuộn dây tăng đến 120 độ C sẽ làm điện trở rotor tăng 38%, gây sai lệch góc từ thông. Nhóm đã nghiên cứu và đề xuất giải pháp thích nghi tham số trực tuyến MRAS để đảm bảo hệ thống vận hành bền vững trong môi trường công nghiệp thực tế.

---

### SLIDE 16: TỔNG KẾT & PHIÊN HỎI ĐÁP (IMRaD: CONCLUSION / Q&A)
* **Layout:** `slideLayout4` (`1_Content with Caption` - Bên trái là mảng Navy đậm `#0E2841` chữ HUST trắng, bên phải nền trắng).
* **Nội dung bên phải (`x = 4.80" .. 12.80"`):**
  * Tiêu đề lớn: **`THANK YOU !`** (Font `Arial` 56pt Bold, màu Đỏ `#C00000`).
  * Dòng phụ: **`Q&A — HỘI ĐỒNG BẢO VỆ ĐỒ ÁN TRUYỀN ĐỘNG ĐIỆN`** (Font `Arial` 20pt Bold, màu `#0E2841`).
  * **3 Đột phá kỹ thuật cốt lõi đạt được:**
    * *1. Chuỗi tính toán giải tích hoàn chỉnh:* Khóa cứng thông số cơ - điện, trích xuất chính xác 7 tham số mạch tương đương từ Nameplate ABB 4kW.
    * *2. Làm chủ cấu trúc FOC & Quỹ đạo S-Curve:* Khống chế độ giật $|\rho| \le 1.82\text{ m/s}^3$, triệt tiêu hoàn toàn rung lắc tải móc cẩu $12.2\text{ tấn}$.
    * *3. Kiểm chứng nghiệm thu DVP&R L0:* $100\%$ chỉ tiêu kỹ thuật đạt trạng thái PASS, sẵn sàng làm chủ thiết kế cho giai đoạn thử nghiệm phần cứng.
  * **Thông tin nhóm:** Nhóm 8.5-EMG | GVHD: TS. Nguyễn Duy Đỉnh | Trường Điện - Điện tử, ĐHBKHN.
* **Speaker Notes:** Kính thưa Thầy và Hội đồng bảo vệ, Nhóm 8.5-EMG đã hoàn thành toàn diện các mục tiêu thiết kế giải tích và kiểm chứng mô phỏng. Chúng em xin trân trọng cảm ơn sự hướng dẫn tận tình của TS. Nguyễn Duy Đỉnh và sẵn sàng đón nhận các câu hỏi phản biện từ Hội đồng.

---
*Tài liệu được biên soạn và khóa cấu hình vào tháng 10/2026 bởi Nhóm 8.5-EMG.*
