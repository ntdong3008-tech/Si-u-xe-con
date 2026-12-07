# BỐI CẢNH DỰ ÁN BÀI TẬP LỚN: THIẾT KẾ HỆ TRUYỀN ĐỘNG CƠ CẤU XE CON CẦU TRỤC

---

## 1. THÔNG TIN CHUNG
- **Học phần:** Thiết kế Hệ thống Truyền động điện
- **Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh – Viện Điện, Trường Điện - Điện tử, ĐHBK Hà Nội.
- **Đơn vị thực hiện:** Nhóm 8.5-EMG
  - Nguyễn Bá Hưng (MSSV: 20232107)
  - Đặng Nguyên Bình (MSSV: 20231937)
  - Trần Đỗ Khải (MSSV: 20232131)
  - Phạm Văn Hưng (MSSV: 20232109)
  - Nguyễn Hải Trung (MSSV: 20232344)
  - Nghiêm Trọng Đông (MSSV: 20232001)

---

## 2. ĐỀ BÀI VÀ THÔNG SỐ CÔNG NGHỆ GỐC (TRANG 1 ĐỀ BÀI TẬP DÀI)
Căn cứ theo trang 1 tài liệu [De bai tap dai 2023.1 1.pdf](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/De bai tap dai 2023.1 1.pdf), đề bài thuộc nhóm **Đề 0~9: Thiết kế hệ truyền động cơ cấu xe con cầu trục**.

Quy tắc gán số liệu: $x$ là chữ số hàng đơn vị của số thứ tự trong danh sách lớp.  
**Với nhóm hiện tại: $x = 2$**.

### 2.1. Thông số đề bài quy định ($x = 2$)
| Ký hiệu | Đại lượng | Công thức / Giá trị đề bài | Giá trị tính toán ($x = 2$) | Đơn vị |
| :--- | :--- | :--- | :--- | :--- |
| $Q$ | Tải trọng nâng định mức | $1x,xxx\text{ kg}$ | **$12,222$** | $\text{kg}$ |
| $m_{nh}$ | Khối lượng cơ cấu nâng hạ (móc cẩu) | $2xx\text{ kg}$ | **$222$** | $\text{kg}$ |
| $h$ | Chiều cao nâng (chiều dài dây cáp lớn nhất) | $1x\text{ m}$ | **$12$** | $\text{m}$ |
| $v_{\max}$ | Tốc độ di chuyển tối đa của xe con | $0.1x\text{ m/s}$ | **$0.12$** | $\text{m/s}$ |
| $a_{\max}$ | Gia tốc cực đại cho phép | $a \le 0.5\text{ m/s}^2$ | **$\le 0.5$** | $\text{m/s}^2$ |
| $\rho_{\max}$ | Độ giật cực đại cho phép | $\rho \le 2\text{ m/s}^3$ | **$\le 2$** | $\text{m/s}^3$ |

### 2.2. Các yêu cầu kỹ thuật cần đạt
1. Mô tả nguyên lý hoạt động, yêu cầu công nghệ cơ cấu xe con cầu trục dầm đôi.
2. Xây dựng yêu cầu truyền động điện, cấu trúc hệ truyền động (biến tần - động cơ xoay chiều 3 pha).
3. Tính toán phụ tải tĩnh, động học, công suất đẳng trị phát nhiệt (chu trình S3-40%) và tính chọn công suất động cơ, biến tần, hộp giảm tốc, phanh hãm.
4. Ước lượng 14 tham số mô hình toán động cơ từ dữ liệu nhãn máy (Class 3 - AC Motor Drive).
5. Thiết kế các mạch vòng điều chỉnh (cấu trúc FOC - Field Oriented Control).
6. Thiết kế logic hoạt động, liên động bảo vệ an toàn của hệ thống.
7. Mô phỏng kiểm chứng hệ thống theo các kịch bản làm việc.

---

## 3. THÔNG SỐ THIẾT KẾ GIẢ THIẾT & THIẾT BỊ ĐÃ CHỌN
Dựa trên tính toán tối ưu tại file [00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx) và báo cáo [Siêu xe con.pptx](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/Siêu xe con.pptx):

### 3.1. Thông số giả định công nghệ
- Khối lượng bản thân xe con: $m_{xc} = 1,800\text{ kg}$ (khoảng $15\% Q$).
- Tổng khối lượng đầy tải: $M_\Sigma = Q + m_{nh} + m_{xc} = 14,244\text{ kg}$.
- Tổng khối lượng không tải: $m_0 = m_{nh} + m_{xc} = 2,022\text{ kg}$.
- Đường kính bánh xe di chuyển: $D_{bx} = 0.25\text{ m} = 250\text{ mm}$ (4 bánh, 2 bánh dẫn động).
- Suất cản lăn tương đương trên ray: $w_0 = 0.015$.
- Hiệu suất truyền động cơ khí: $\eta = 0.90$.
- Hệ số quán tính khối lượng quay: $\delta = 1.15$.
- **Giả thiết tải treo:** Coi tải gắn cố định với xe con (bỏ qua dao động con lắc của cáp treo, quy tổng khối lượng tịnh tiến về một khối lượng duy nhất $M_\Sigma$ khi đầy tải hoặc $m_0$ khi không tải).
- Gia tốc đặt vận hành thực tế (S-curve): $a^* = 0.10\text{ m/s}^2$ (thỏa mãn $\le 0.5\text{ m/s}^2$).
- Độ giật đặt vận hành: $\rho^* = 0.40\text{ m/s}^3$ (thời gian jerk $T_j = a^*/\rho^* = 0.25\text{ s}$).

### 3.2. Cấu hình thiết bị đã chọn
1. **Động cơ truyền động:**
   - Hãng sản xuất: **SEW-EURODRIVE (Đức)**, dòng **DRN71M4** (IE3 Premium Efficiency, 4 cực, làm việc với biến tần).
   - Công suất định mức: $P_N = 0.37\text{ kW}$ (yêu cầu phát nhiệt $P_{N,yc} = 0.242\text{ kW}$).
   - Điện áp / Tần số: $400\text{ V}$ (đấu $\text{Y}$), $50\text{ Hz}$.
   - Dòng điện định mức: $I_N = 1.02\text{ A}$.
   - Tốc độ định mức: $n_N = 1415\text{ vg/ph}$ ($\omega_N = 148.18\text{ rad/s}$), tốc độ đồng bộ $n_s = 1500\text{ vg/ph}$.
   - Mô-men định mức: $M_N = 2.50\text{ N}\cdot\text{m}$.
   - Bội số mô-men cực đại (tới hạn): $\lambda_K = M_K / M_N = 2.8$.
   - Quán tính rotor kèm tang phanh: $J_B = 0.00262\text{ kg}\cdot\text{m}^2$.
2. **Hộp giảm tốc:**
   - **SEW R87**, tỉ số truyền thực tế $i = 155.34$.
   - Bán kính quy đổi động học: $k = \dfrac{D_{bx}}{2 i} = \dfrac{0.25}{2 \times 155.34} \approx 8.047 \times 10^{-4}\text{ m/rad}$.
   - Tốc độ góc động cơ tại $v_{\max}$: $\omega_m = \dfrac{v_{\max}}{k} = \dfrac{0.12}{8.047 \times 10^{-4}} \approx 149.13\text{ rad/s}$ ($1424\text{ vg/ph}$, tiệm cận sát $n_N = 1415\text{ vg/ph}$).
3. **Biến tần:**
   - **ABB ACS380-04xS-01A8-4** ($P_{Hd} = 0.37\text{ kW}$, dòng Heavy Duty $I_{Hd} = 1.2\text{ A} \ge I_N$).
4. **Phanh cơ khí & Điện trở xả:**
   - Phanh điện từ tích hợp đuôi động cơ **SEW BE1**, mô-men phanh đặt $M_B = 5\text{ N}\cdot\text{m}$.
   - Điện trở hãm $R_h = 210\,\Omega$, công suất $200\text{ W}$, ngưỡng đóng chopper $700\text{ V}$.

---

## 4. TIẾN ĐỘ THỰC TẾ HIỆN TẠI (WORK IN PROGRESS)
Nhóm đang trong quá trình thực hiện bài tập lớn, các kết quả và sản phẩm đã đạt được gồm có:

### 4.1. Các sản phẩm đã có
1. **File tính toán kỹ thuật chi tiết:**
   - File: [00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx)
   - Chứa toàn bộ chuỗi tính: Phụ tải $\rightarrow$ Quy đổi động cơ $\rightarrow$ Chọn động cơ & biến tần $\rightarrow$ 14 tham số động cơ $\rightarrow$ Bộ hiệu chỉnh Solver $\rightarrow$ Bảng kiểm tra 19 tiêu chí nghiệm thu (đều ĐẠT).
2. **Slide báo cáo tiến độ:**
   - File: [Siêu xe con.pptx](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/Siêu xe con.pptx) (gồm 34 slide hoàn chỉnh về mặt kết cấu, số liệu và hình ảnh thuyết minh).

### 4.2. Mức độ hoàn thành trong mô phỏng (Điểm dừng hiện tại)
Nhóm đã hoàn thành các bước kiểm chứng mô phỏng ban đầu:
1. **Kiểm chứng tham số mô hình toán động cơ (Slide 26–27):**
   - Đã nạp 14 tham số ước lượng và bộ tham số hiệu chỉnh vào mô hình động cơ không đồng bộ trong phần mềm mô phỏng.
   - Kết quả: Khi cấp nguồn định mức $400\text{ V} - 50\text{ Hz}$, các giá trị dòng điện ($1.07\text{ A}$ so với $1.02\text{ A}$), tốc độ ($1406\text{ rpm}$ so với $1415\text{ rpm}$), hệ số công suất $\cos\varphi$ và công suất hữu ích đều sai lệch $< 5\%$, đảm bảo tính đúng đắn của mô hình động cơ.
2. **Mô hình hóa phương trình tải xe con (Slide 28–30):**
   - Lực cản thuần ma sát lăn (phụ tải phản kháng, không đổi theo độ lớn vận tốc, đổi chiều theo hướng quay):
     $$T_c = \text{sign}(\omega_m) \cdot M \cdot g \cdot w_0 \cdot \frac{k}{\eta}$$
   - Giá trị mô-men cản tĩnh quy đổi:
     - Khi đầy tải ($M_\Sigma = 14,244\text{ kg}$): $T_c = +1.874\text{ N}\cdot\text{m}$ (chạy tiến) và $-1.874\text{ N}\cdot\text{m}$ (chạy lùi).
     - Khi không tải ($m_0 = 2,022\text{ kg}$): $T_c = +0.266\text{ N}\cdot\text{m}$ (chạy tiến) và $-0.266\text{ N}\cdot\text{m}$ (chạy lùi).
   - Mô-men quán tính quy đổi về trục động cơ:
     $$J = J_{tai} + J_m = \delta \cdot M \cdot k^2 / \eta + J_B$$
     Đầy tải $J = 0.0132\text{ kg}\cdot\text{m}^2$, không tải $J = 0.0041\text{ kg}\cdot\text{m}^2$.
3. **Kiểm chứng khả năng kéo tải của động cơ khi nối vào phương trình tải xe con (Slide 31–32):**
   - Đã ghép nối trực tiếp mô hình động cơ với khối phương trình tải xe con.
   - Đã mô phỏng phản ứng tốc độ, dòng điện và mô-men khi khởi động kéo tải ở cả hai chế độ đầy tải và không tải.
   - **Kết luận bước này:** Động cơ SEW DRN71M4 hoàn toàn đủ khỏe, khởi động êm, không bị kẹt tải, đạt điểm làm việc ổn định tại tốc độ định mức.

---

## 5. ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI & CÁC PHẦN CÒN LẠI CẦN THỰC HIỆN
Đối chiếu trực tiếp **6 yêu cầu trong đề bài** ([De bai tap dai 2023.1 1.pdf](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/De bai tap dai 2023.1 1.pdf) - Trang 1) với nội dung đã có trong [Siêu xe con.pptx](file:///d:/Tài liệu học tập/Truyền động điện/Project/Mô phỏng đáp ứng động cơ/Siêu xe con.pptx):

| STT | Yêu cầu trong đề bài (Trang 1 PDF) | Trạng thái hiện tại | Vị trí đã có / Ghi chú |
| :--- | :--- | :--- | :--- |
| 1 | Mô tả nguyên lý, công nghệ | **Đã có** | Slide 3–8 (`Siêu xe con.pptx`) |
| 2 | Xây dựng yêu cầu truyền động, cấu trúc hệ truyền động | **Đã có** | Slide 9–13 (`Siêu xe con.pptx`) |
| 3 | Tính chọn công suất động cơ (kèm tính 14 tham số & kiểm chứng động cơ kéo tải) | **Đã có** | Slide 14–32 (`Siêu xe con.pptx`) & Excel |
| 4 | **Thiết kế các mạch vòng điều chỉnh** | **Chưa có** | Cần tính toán thông số bộ điều khiển (mạch vòng dòng điện, mạch vòng tốc độ theo cấu trúc FOC đã chọn ở Slide 13) |
| 5 | **Thiết kế logic hoạt động của hệ thống** | **Chưa có** | Lưu đồ / máy trạng thái vận hành (khởi động, nhả phanh, chạy theo lệnh tốc độ, dừng hãm, đóng phanh, xử lý lỗi) |
| 6 | **Mô phỏng kiểm chứng theo ít nhất một kịch bản làm việc** | **Mới xong bước thử tải động cơ** | Đã mô phỏng động cơ nối tải (Slide 31–32); cần ghép thêm mạch vòng điều chỉnh & chạy theo kịch bản làm việc |

