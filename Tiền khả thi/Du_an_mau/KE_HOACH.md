# KẾ HOẠCH TRIỂN KHAI VÀ BỘ GIẢ ĐỊNH KỸ THUẬT ĐÃ CHỐT (KE_HOACH.md)

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Trạng thái kế hoạch:** **FROZEN (ĐÃ KHÓA SAU PHẢN BIỆN GRILL-ME)**  
**Ngày phê duyệt:** 12/10/2026  
**Chủ trì phê duyệt:** Kỹ sư trưởng & Nhóm đồ án (CFT 6 thành viên)

---

## 1. Kết Quả Phản Biện Kỹ Thuật (Grill-Me Outcomes)

Qua quá trình phản biện 5 câu hỏi trọng yếu, các quyết định thiết kế đã được thống nhất tuyệt đối:

1. **Khối lượng tính toán ($M_{tong}$):**
   * **Quyết định chốt:** Chỉ bám sát đúng số liệu đề bài, không tự ý cộng thêm khối lượng khung xe con để tránh làm sai lệch dữ liệu đề.
   * Với $x = 2$: $Q = 12,222\text{ kg}$, $m_{nh} = 222\text{ kg} \implies M_{tong} = Q + m_{nh} = \mathbf{12,444\text{ kg}}$.
   * **Mở rộng cho các trường hợp $x = 0 \div 9$:** Toàn bộ công thức tính toán được xây dựng dưới dạng tham số tổng quát: $Q(x) = 1x,xxx\text{ kg}$, $m_{nh}(x) = 2xx\text{ kg} \implies M_{tong}(x) = Q(x) + m_{nh}(x)$.

2. **Công suất động cơ KĐB 3 pha:**
   * **Quyết định chốt:** Giữ động cơ công suất định mức **$4.0\text{ kW}$** (4 cực, $1430\text{ rpm}$).
   * **Luận điểm kỹ thuật:** Mặc dù công suất chạy tĩnh chỉ $0.155\text{ kW}$ và công suất gia tốc đỉnh $0.92\text{ kW}$, việc chọn 4.0 kW là chuẩn xác để:
     - Thỏa mãn điều kiện phát nóng ở chế độ ngắn hạn lặp lại $S3 - 40\%$ ($P_{qd} \approx 2.3\text{ kW}$ kèm dự phòng đảo chiều).
     - Đảm bảo bội số mô men mở máy $M_{max}/M_n \ge 2.5$ ($66.8\text{ N}\cdot\text{m}$) thắng quán tính mở máy đầy tải và bù ma sát khi ray xấu.
     - Khớp chính xác với mô hình chuẩn (preset) trong thư viện Simscape Electrical của MATLAB.

3. **Đường kính bánh xe & Tỷ số truyền hộp giảm tốc:**
   * **Quyết định chốt:** Chọn đường kính bánh xe **$D_{bx} = 300\text{ mm}$** ($0.3\text{ m}$), động cơ 4 cực ($1430\text{ rpm}$) và **hộp giảm tốc bánh răng trụ 3 cấp** với tỷ số truyền **$i = 187$**.
   * **Luận điểm kỹ thuật:** Tốc độ xe con chậm ($v_{\max} = 0.12\text{ m/s} \implies n_{bx} \approx 7.64\text{ rpm}$). Hộp số bánh răng trụ 3 cấp (chuẩn ZQ-350 hoặc SEW KH87) là giải pháp tiêu chuẩn công nghiệp cho xe con cầu trục tải nặng, cho vận tốc thực tế $v_{thuc} = 0.1201\text{ m/s}$ (sai số $< 0.1\%$).

4. **Quỹ đạo S-curve và bài toán con lắc tải:**
   * **Quyết định chốt:** Bộ điều khiển xe con dừng ở mức **S-curve 7 đoạn khống chế gia tốc $a \le 0.4\text{ m/s}^2$ và độ giật $\rho \le 1.5\text{ m/s}^3$** thuần túy (đúng phạm vi chuẩn của môn học Truyền động điện).
   * **Ghi điểm với hội đồng:** Trong thuyết minh đưa vào phần phân tích kiểm tra tần số dao động riêng của con lắc dây cáp $L \le 12\text{ m}$ ($\omega_n \approx 0.904\text{ rad/s}, T_0 \approx 6.95\text{ s}$). Thời gian tăng tốc $t_a = 0.567\text{ s} \ll T_0$ chứng minh phổ kích thích S-curve không rơi vào vùng cộng hưởng lắc tải.

5. **Công cụ mô phỏng bàn giao:**
   * **Quyết định chốt:** Cung cấp giải pháp kép:
     - **Script Python / NumPy độc lập:** Mô phỏng số nhanh, xuất kết quả nghiệm thu CTQ (PASS) ngay tức thì mà không cần cài MATLAB.
     - **Hướng dẫn & Cấu trúc mô hình MATLAB/Simulink (.slx):** Đáp ứng chuẩn báo cáo môn học truyền thống của khoa Điện.

---

## 2. Bảng Giả Định Kỹ Thuật Chung Đã Chốt & Nguồn Tra Cứu

| STT | Thông số kỹ thuật | Ký hiệu | Giá trị chốt ($x=2$) | Đơn vị | Công thức / Cơ sở lựa chọn | Nguồn tra cứu & Tiêu chuẩn |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- |
| 1 | **Tải trọng nâng định mức** | $Q$ | **$12,222$** | kg | Khuyết $x=2$ từ đề gốc ($1x,xxx$) | Đề bài tập dài 2023.1 |
| 2 | **Khối lượng cơ cấu nâng** | $m_{nh}$ | **$222$** | kg | Khuyết $x=2$ từ đề gốc ($2xx$) | Đề bài tập dài 2023.1 |
| 3 | **Chiều cao nâng danh định** | $h$ | **$12$** | m | Chiều dài cáp treo tối đa của con lắc | Đề bài tập dài 2023.1 |
| 4 | **Vận tốc tối đa xe con** | $v_{\max}$ | **$0.12$** | m/s | $7.2\text{ m/phút}$, chuẩn công nghiệp | Đề bài tập dài 2023.1 |
| 5 | **Gia tốc cực đại cho phép** | $a_{\max}$ | **$\le 0.5$** (chọn $0.4$) | $\text{m/s}^2$ | Chỉ tiêu CTQ chống sốc cơ khí | Đề bài tập dài 2023.1 |
| 6 | **Độ giật cực đại cho phép** | $\rho_{\max}$ | **$\le 2.0$** (chọn $1.5$) | $\text{m/s}^3$ | Làm mịn gia tốc (S-curve) | Đề bài tập dài 2023.1 |
| 7 | **Điện áp nguồn cung cấp** | $U_{grid}$ | **$380 \pm 10\%$** | V | 3 pha 50 Hz công nghiệp | Tiêu chuẩn điện lực VN |
| 8 | **Đường kính bánh xe di chuyển** | $D_{bx}$ | **$300$** | mm | Tải trục $\approx 3.1\text{ tấn/bánh}$ | TCVN 4244 / DIN 15070 |
| 9 | **Số bánh xe & bánh chủ động**| $z_{bx}$ | **4 bánh (2 chủ động)** | - | Dẫn động đồng trục qua hộp số | Giáo trình Máy trục ĐHBKHN |
| 10 | **Cánh tay đòn ma sát lăn** | $f$ | **$0.5$** | mm | Ma sát bánh thép - ray thép | Giáo trình Máy trục ĐHBKHN |
| 11 | **Ma sát ổ trục ngỗng trục** | $\mu_{ol}$ | **$0.015$** | - | Ổ lăn ngỗng trục $d = 60\text{ mm}$ | Giáo trình Chi tiết máy |
| 12 | **Hệ số cản gờ ray** | $k_r$ | **$1.5$** | - | Cản do gờ bánh cọ má ray | Giáo trình Máy trục ĐHBKHN |
| 13 | **Hệ số cản riêng tính toán** | $w_0$ | **$0.0095$** ($9.5\text{ kG/t}$) | - | $w_0 = k_r \frac{2f + \mu_{ol} d}{D_{bx}}$ | Công thức Máy trục BKHN |
| 14 | **Hiệu suất tổng cơ cấu** | $\eta_{cc}$ | **$0.90$** | - | $\eta_{cc} = \eta_{hgt} \cdot \eta_{kn} \cdot \eta_{bx}$ | Giáo trình Chi tiết máy |
| 15 | **Chế độ làm việc động cơ** | Chế độ | **S3 - 40%** | - | Ngắn hạn lặp lại ($T_{ck} \le 10\text{p}$) | FEM 1.001 / IEC 60034-1 |
| 16 | **Công suất Động cơ KĐB** | $P_{dm}$ | **$4.0$** | kW | 4 cực, $1430\text{ rpm}$, $I_n = 8.4\text{ A}$ | Siemens 1LE1 / Simscape |
| 17 | **Tỷ số truyền hộp giảm tốc** | $i$ | **$187$** | - | $i = n_{dc} / n_{bx} = 1430 / 7.64$ | SEW-Eurodrive / ZQ-350 |
| 18 | **Công suất Biến tần VFD** | $P_{inv}$ | **$5.5$** (HD) | kW | Heavy Duty, dòng $I_{inv} = 12.5\text{ A}$ | Siemens G120 / ABB ACS880 |
| 19 | **Điện trở hãm xả** | $R_h$ | **$75\,\Omega\ -\ 2.0\text{ kW}$** | - | $R_{min} = 63.3\,\Omega \le R_h \le 107\,\Omega$ | ABB Technical Guide No.8 |
| 20 | **Ngưỡng điện áp mở Chopper** | $U_{dc\_br}$ | **$760$** | V | Ngưỡng xả an toàn tụ DC-bus | Schneider ATV / Siemens |
| 21 | **Tiêu chuẩn an toàn điện máy**| Tiêu chuẩn | **IEC 60204-1** | - | Stop Cat. 0 (STO) & Stop Cat. 1 | IEC 60204-1:2018 |
| 22 | **Tiêu chuẩn an toàn nâng** | Tiêu chuẩn | **TCVN 4244:2005** | - | Quy phạm an toàn thiết bị nâng | TCVN 4244:2005 |

---

## 3. Bảng Công Thức Tham Số Tổng Quát Cho Đề Bài ($x = 0 \div 9$)

Để dự án mẫu có giá trị tham khảo tối đa cho các sinh viên có đề khác ($x = 0, 1, 3, \dots, 9$), dưới đây là bộ công thức chuẩn hóa:

1. **Tổng khối lượng chuyển động tịnh tiến:**
   $$M_{tong}(x) = Q(x) + m_{nh}(x) = (10,000 + 1,111 \cdot x) + (200 + 11 \cdot x) \quad (\text{kg})$$
   *(Ví dụ: $x=2 \implies M_{tong} = 12,222 + 222 = 12,444\text{ kg}$; $x=5 \implies M_{tong} = 15,555 + 255 = 15,810\text{ kg}$).*
2. **Lực cản di chuyển tĩnh:**
   $$W_t(x) = M_{tong}(x) \cdot g \cdot w_0 = M_{tong}(x) \cdot 9.81 \cdot 0.0095 \quad (\text{N})$$
3. **Lực quán tính tăng tốc lớn nhất:**
   $$F_j(x) = \beta \cdot M_{tong}(x) \cdot a_{\max} = 1.15 \cdot M_{tong}(x) \cdot 0.4 \quad (\text{N})$$
4. **Công suất động đỉnh khi mở máy:**
   $$P_{đỉnh}(x) = \frac{[W_t(x) + F_j(x)] \cdot v_{\max}}{1000 \cdot \eta_{cc}} \quad (\text{kW})$$
5. **Công suất quy đổi chế độ S3-40%:**
   $$P_{qd}(x) = P_{đỉnh}(x) \cdot \sqrt{\frac{ED_{tt}}{40\%}} \cdot k_{dt} \approx P_{đỉnh}(x) \cdot 2.5 \quad (\text{kW})$$
6. **Mô men quán tính quy đổi về trục động cơ:**
   $$J_{qd}(x) = M_{tong}(x) \cdot \left(\frac{D_{bx} / 2}{i}\right)^2 = M_{tong}(x) \cdot \left(\frac{0.15}{187}\right)^2 \quad (\text{kg}\cdot\text{m}^2)$$
   $$J_{tong}(x) = J_{dc} + J_{qd}(x)$$
7. **Hệ số tỷ lệ bộ điều khiển tốc độ PI (SO):**
   $$K_{p\omega}(x) = \frac{J_{tong}(x)}{a \cdot k_t \cdot T_{ei}} = \frac{J_{tong}(x)}{2.0 \cdot 2.616 \cdot 0.0006}$$

---

## 4. Danh Sách Các File Trong Bộ Dự Án Mẫu (`Du_an_mau/`)

Toàn bộ tài liệu được đóng gói tại thư mục: `D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\Du_an_mau\`

1. **`KE_HOACH.md`**: Bản kế hoạch triển khai đã khóa (Master Plan & Assumptions Frozen).
2. **`TOM_TAT_TAI_LIEU.md`**: Tóm tắt đối chiếu hồ sơ trong máy, RACI nhóm 6 người, các cổng SE.
3. **`TRA_CUU_BROWSER.md`**: Bảng dữ liệu tra cứu tiêu chuẩn công nghiệp (FEM, ISO, IEC, motor catalog).
4. **`00_Tong_quan.md`**: Bản đồ toàn dự án, ma trận RACI, luồng làm việc SE, bảng giả định.
5. **`01_Nguyen_ly_va_yeu_cau.md`**: Nguyên lý xe con, 4 góc phần tư, ma trận ICE, Boundary Diagram, P-Diagram, 18 Shall SRS.
6. **`02_Tinh_chon_thiet_bi.md`**: Động lực học, S3-40%, chọn Động cơ 4kW, Hộp số $i=187$, Biến tần 5.5kW, $R_h = 75\,\Omega$, BOM.
7. **`03_Dieu_khien_FOC_PI.md`**: 14 tham số FOC, cấu trúc RFOC, PI dòng (MO), PI tốc độ (SO) + Pre-filter, S-curve 7 đoạn.
8. **`04_Logic_va_an_toan.md`**: FSM 6 trạng thái, logic tuần tự phanh cơ (trễ 0.2s/0.3s), dừng khẩn Stop Cat. 0/1, limit switch 2 cấp.
9. **`05_Mo_phong.md`**: Sơ đồ Simulink, Script Python standalone mô phỏng 3 kịch bản ép tải, phiếu kiểm chứng CTQ (PASS).
10. **`06_Ho_so_SE.md`**: WBS 5 cấp, SOW, PRD v3.0, Ma trận RTM 1-1, Phiếu nghiệm thu DVP&R L0 (PASS 100%).
11. **`07_Khung_thuyet_minh_va_slide.md`**: Dàn ý Thuyết minh Word chuẩn 5 chương và Kịch bản 18 slide báo cáo phân chia cho 6 bạn.
12. **`08_Hoi_dap_on_tap.md`**: Bộ 25 câu hỏi vấn đáp kinh điển bảo vệ đồ án kèm câu trả lời chuẩn xác bản chất kỹ thuật.

---

## 5. Thứ Tự & Lộ Trình Các Bước Nhỏ Thực Hiện Tiếp Theo

Khi được lệnh bắt đầu thực thi chính thức hoặc khi nhóm bắt tay vào hoàn thiện đồ án nộp, các bước sẽ được tiến hành tuần tự theo từng lượt khép kín:

* **Bước 1 (Hoàn tất phần cứng & sơ đồ nguyên lý):** Xuất bản vẽ CAD mạch lực 380V và tủ điện điều khiển 24VDC chi tiết theo Bảng BOM tại `02_Tinh_chon_thiet_bi.md`.
* **Bước 2 (Hoàn tất thuật toán & code nhúng):** Cấu hình chi tiết các khối Simulink và xuất file thông số `.m` (script khởi tạo workspace) cho FOC và S-curve.
* **Bước 3 (Thực hiện mô phỏng ép tải):** Chạy và lưu trữ các ảnh đồ thị dạng vector độ phân giải cao (.png / .pdf) cho 3 kịch bản kiểm thử phục vụ dán vào Thuyết minh và Slide.
* **Bước 4 (Biên soạn Thuyết minh Word):** Điền các công thức tính toán và số liệu theo khung 5 chương tại `07_Khung_thuyet_minh_va_slide.md`.
* **Bước 5 (Thiết kế Slide PowerPoint):** Dàn trang 18 slide thuyết trình theo đúng kịch bản phân vai 6 thành viên.
* **Bước 6 (Tập dượt phản biện):** Tổ chức ôn luyện 25 câu hỏi vấn đáp tại `08_Hoi_dap_on_tap.md` để tự tin bảo vệ trước hội đồng.

---

> [!NOTE]
> **TRẠNG THÁI HIỆN TẠI:** Bản kế hoạch `KE_HOACH.md` đã được đóng băng (Frozen). Hệ thống **DỪNG LẠI TẠI ĐÂY**, sẵn sàng chờ chỉ thị tiếp theo từ người dùng trước khi thực hiện bất kỳ bước tiếp theo nào.
