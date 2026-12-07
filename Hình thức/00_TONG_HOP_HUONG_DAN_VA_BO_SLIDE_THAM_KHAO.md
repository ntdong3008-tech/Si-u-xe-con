# CẨM NANG TỔNG HỢP NGUỒN TÀI LIỆU HƯỚNG DẪN TRÌNH BÀY (IMRaD, ASSERTION-EVIDENCE) & BỘ SLIDE THAM KHẢO TÍNH TOÁN - MÔ PHỎNG

**Dự án ứng dụng:** Thiết kế Hệ thống Truyền động điện – Cơ cấu Xe con Cầu trục dầm đôi ($x = 2$)  
**Đơn vị:** Bộ môn Tự động hóa & Truyền động điện – Trường Điện - Điện tử, ĐHBK Hà Nội  
**Vị trí lưu trữ:** `D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\Hình thức\`  
**Ngày hoàn thiện:** Tháng 10/2026  

---

## MỤC LỤC
1. [Tổng quan thư mục tài nguyên lưu trữ](#1-tong-quan-thu-muc-tai-nguyen-luu-tru)
2. [Nguyên lý cấu trúc IMRaD mở rộng cho Kỹ thuật (Engineering IMRaD)](#2-nguyen-ly-cau-truc-imrad-mo-rong-cho-ky-thuat)
3. [Phương pháp Assertion-Evidence (GS. Michael Alley – Penn State & MIT)](#3-phuong-phap-assertion-evidence)
4. [Phân tích các bộ Slide mẫu công bố thực tế (Case Studies)](#4-phan-tich-cac-bo-slide-mau-cong-bo-thuc-te)
5. [Khung sườn 16 Slide bảo vệ đồ án chuẩn ĐHBKHN (Áp dụng IMRaD + A-E)](#5-khung-suon-16-slide-bao-ve-do-an-chuan-dhbkhn)
6. [Danh mục đường dẫn file gốc & URL trực tuyến](#6-danh-muc-duong-dan-file-goc--url-truc-tuyen)

---

<a name="1-tong-quan-thu-muc-tai-nguyen-luu-tru"></a>
## 1. TỔNG QUAN THƯ MỤC TÀI NGUYÊN LƯU TRỮ

Toàn bộ các tài liệu và slide mẫu đã được tự động tải về và sắp xếp theo 2 nhóm chức năng chính trong thư mục `Hình thức`:

```
D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\Hình thức\
│
├── 00_TONG_HOP_HUONG_DAN_VA_BO_SLIDE_THAM_KHAO.md   <-- Cẩm nang phân tích toàn diện (File này)
│
├── 01_Huong_Dan_Trinh_Bay_IMRaD_AE\                 <-- Hướng dẫn chuẩn IMRaD, Assertion-Evidence, Template
│   ├── 01_PennState_Assertion_Evidence_Template_16x9_Michael_Alley.pptx  (596 KB - Template chuẩn 16:9)
│   ├── 02_PennState_Assertion_Evidence_Template_4x3_Michael_Alley.pptx   (1.04 MB - Template chuẩn 4:3)
│   ├── 03_MIT_CommLab_Technical_Presentation_Annotated_Example_1.pdf     (13.7 MB - Slide hệ thống MIT kèm chú giải)
│   ├── 04_MIT_CommLab_Technical_Presentation_Annotated_Example_2.pdf     (1.27 MB - Slide bảo vệ kỹ thuật MIT)
│   ├── 05_Purdue_OWL_Writing_Engineering_Reports_Presentation.ppt        (115 KB - Slide Purdue hướng dẫn báo cáo kỹ thuật)
│   ├── 06_IEEE_Official_Technical_Presentation_Guidelines.pdf            (201 KB - Quy chuẩn thuyết trình IEEE)
│   └── 07_Iowa_State_Univ_ECE_Final_Presentation_Design_Specs_Validation.pdf (322 KB - Chuẩn Capstone ECE)
│
└── 02_Slide_Mau_Tinh_Toan_Mo_Phong\                 <-- Slide mẫu công bố: Specs -> Tính toán -> Mô phỏng
    ├── 01_HUST_Slide_Mau_Nhom2_Truyen_Dong_Xe_Con_Cau_Truc.pptx  (3.95 MB - Slide PPTX mẫu Nhóm 2 ĐHBKHN về xe con cầu trục)
    ├── 02_HUST_BTL_Mau_Nhom4_Thiet_Ke_Truyen_Dong_Dien.pdf       (3.64 MB - Báo cáo BTL mẫu Nhóm 4 ĐHBKHN)
    ├── 04_Analytical_Modeling_Parameters_Simulation_FEA_Comparison.pdf   (1.02 MB - Thông số MEC -> Giải tích -> Mô phỏng FEA)
    ├── 06_MSOE_Senior_Design_Specs_Calculations_Simulink_Results.pdf     (3.54 MB - Slide Capstone MSOE đầy đủ 4 bước)
    ├── 08_NXP_Hands_On_Workshop_Motor_Control_FOC_Simulink_Tuning.pdf    (9.31 MB - Workshop FOC, Simulink Coder & Chỉnh định)
    └── 10_MIT_OCW_Space_Systems_Engineering_Simulink_Modules_Presentation.pdf (1.09 MB - Slide MBSE & Mô phỏng Simulink MIT)
```

---

<a name="2-nguyen-ly-cau-truc-imrad-mo-rong-cho-ky-thuat"></a>
## 2. NGUYÊN LÝ CẤU TRÚC IMRaD MỞ RỘNG CHO KỸ THUẬT (ENGINEERING IMRaD)

### 2.1. Bản chất mô hình IMRaD truyền thống vs. IMRaD Kỹ thuật
* **IMRaD truyền thống (Khoa học cơ bản):**  
  $$\text{Introduction (Tại sao?)} \longrightarrow \text{Methods (Làm thế nào?)} \longrightarrow \text{Results (Thấy gì?)} \longrightarrow \text{Discussion (Ý nghĩa gì?)}$$
* **IMRaD mở rộng cho Kỹ thuật & Thiết kế Truyền động điện:**  
  Trong đồ án kỹ thuật, "Methods" không đơn thuần là quy trình thu thập dữ liệu, mà là **Chuỗi Tính toán Thiết kế Giải tích (Analytical Sizing)**; "Results" là **Kết quả Mô phỏng Số (Simulink/Simscape Simulation)**; và "Discussion" là **Ma trận Kiểm chứng Nghiệm thu (Verification Matrix / DVP&R)**:

```mermaid
flowchart LR
    subgraph I ["1. INTRODUCTION"]
        I1["Bối cảnh công nghệ"] --> I2["Đặc tính tải S3"]
        I2 --> I3["Thông số nhiệm vụ (Specs)"]
    end

    subgraph M ["2. METHODOLOGY & SIZING"]
        M1["14 CT ước lượng Rs, Rr, Ls..."] --> M2["Tính chọn Động cơ & Hộp số"]
        M2 --> M3["Tổng hợp PI (MO & SO)"]
    end

    subgraph R ["3. SIMULATION RESULTS"]
        R1["Mô hình Simulink FOC"] --> R2["Dạng sóng tốc độ n(t)"]
        R2 --> R3["Dòng Isq, Isd & Moment Te"]
    end

    subgraph D ["4. DISCUSSION & AUDIT"]
        D1["Đối chiếu Specs vs. Sim"] --> D2["Phân tích sai lệch"]
        D2 --> D3["Kết luận tính khả thi"]
    end

    I --> M --> R --> D
```

### 2.2. Chi tiết 4 chặng áp dụng vào Đề tài Xe con Cầu trục
1. **Introduction (Thông số & Ràng buộc bài toán):**
   * Tải trọng nâng móc móc cẩu $Q = 12{,}222\text{ kg}$, vận tốc di chuyển xe con $v = 0.12\text{ m/s}$.
   * Khối lượng bản thân xe con $G_0 = 3{,}500\text{ kg}$, gia tốc cực đại $a \le 0.5\text{ m/s}^2$, giật jerk $\rho \le 2.0\text{ m/s}^3$.
   * Chế độ làm việc ngắn hạn lặp lại $S3 - 40\%$.
2. **Methodology (Tính toán giải tích & Tổng hợp điều khiển):**
   * Tính lực cản tĩnh chuyển động $W_t = (Q + G_0) \cdot w_0$ với hệ số cản riêng $w_0$.
   * Quy đổi công suất phát nóng tương đương $P_{dt} \longrightarrow$ Chọn động cơ KĐB 4.0 kW 4 cực ($2p=4$).
   * Tỷ số truyền hộp giảm tốc bánh răng trụ 3 cấp $i = 187$.
   * 14 công thức giải tích ước lượng tham số mạch tương đương ($R_s, R_r, L_s, L_r, L_m, \sigma, T_r$) từ Nameplate của hãng ABB/Siemens.
   * Thiết kế bộ điều khiển PI dòng điện theo Tối ưu độ lớn ($MO: K_{pi}, T_{ii}$) và PI tốc độ theo Tối ưu đối xứng ($SO: K_{p\omega}, T_{i\omega}$).
3. **Results (Mô phỏng Simulink):**
   * Đóng gói mô hình hệ truyền động FOC trên MATLAB/Simulink: Khối nguồn biến tần PWM, Khối FOC tựa từ thông rotor (RFOC), Khối bù chéo kênh (Decoupling), Khối động cơ không đồng bộ.
   * Kết quả 3 kịch bản: (1) Khởi động không tải lên tốc độ định mức; (2) Đột ngột đóng tải $100\% M_{dm}$; (3) Hãm dừng đảo chiều theo quỹ đạo S-curve.
4. **Discussion (Đánh giá & Nghiệm thu):**
   * Lập bảng đối chiếu 3 cột: Chỉ tiêu đặt ra (Target Specs) | Kết quả tính giải tích (Analytical) | Kết quả mô phỏng (Simulink Scope).
   * Đánh giá độ vọt lố tốc độ ($\le 5\%$), thời gian phục hồi tốc độ khi đóng tải ($< 0.2\text{s}$), biên độ dao động dòng điện và điện áp DC-link.

---

<a name="3-phuong-phap-assertion-evidence"></a>
## 3. PHƯƠNG PHÁP ASSERTION-EVIDENCE (GS. MICHAEL ALLEY – PENN STATE & MIT)

### 3.1. Tại sao phải bỏ phong cách "Slideument" truyền thống?
* **Slideument (Slide dán văn bản Word):** Tiêu đề chỉ có 1–2 từ rời rạc (*"Giới thiệu"*, *"Tính toán"*, *"Mô phỏng"*) và thân slide là một danh sách gạch đầu dòng dài 8–10 dòng chữ nhỏ.  
  * *Hậu quả:* Người nghe lo đọc chữ, không nghe thuyết trình; người nói rơi vào thế đọc lại slide; hội đồng không nắm được thông điệp cốt lõi.
* **Mô hình Assertion-Evidence (Khẳng định – Bằng chứng trực quan):**
  1. **Assertion (Dòng tiêu đề hành động – Action Title):** Viết thành một câu khẳng định hoàn chỉnh (Chủ ngữ + Vị ngữ + Số liệu kết luận), dài tối đa 2 dòng, font 28–32pt đậm. Người đọc chỉ cần lướt qua tiêu đề là nắm trọn thông điệp chính.
  2. **Visual Evidence (Thân slide trực quan):** Chiếm trọn $80\%\text{--}90\%$ diện tích thân slide bằng: Sơ đồ khối (Block Diagram), Đồ thị đáp ứng (Curves), Bảng ma trận so sánh (Matrix), hoặc Sơ đồ mặt bằng công nghệ (CAD/Layout). **Tuyệt đối không dùng danh sách gạch đầu dòng văn xuôi**.

### 3.2. So sánh Trực quan Trước và Sau khi áp dụng A-E

| Tiêu chí | Slide truyền thống (Weak PowerPoint) | Slide Assertion-Evidence (A-E Penn State/MIT) |
| :--- | :--- | :--- |
| **Tiêu đề Slide** | *"Mô phỏng bộ điều khiển tốc độ"* (Chung chung) | *"Mạch vòng tốc độ tổng hợp theo Tối ưu đối xứng triệt tiêu sai số sau 0.18s"* |
| **Thân Slide** | 5 gạch đầu dòng mô tả các tham số $K_p, T_i$ bằng chữ | Sơ đồ khối vòng điều khiển + Đồ thị đáp ứng bước nhảy tốc độ có vạch ngưỡng |
| **Hiệu quả tiếp thu** | Người nghe mệt mỏi đọc chữ, phân tán chú ý | Người nghe nhìn thấy ngay minh chứng số liệu và đường cong |
| **Thời gian thuyết trình** | Dễ bị quá giờ do sa đà đọc chữ | Súc tích, kiểm soát chặt chẽ 1–1.5 phút/slide |

---

<a name="4-phan-tich-cac-bo-slide-mau-cong-bo-thuc-te"></a>
## 4. PHÂN TÍCH CÁC BỘ SLIDE MẪU CÔNG BỐ THỰC TẾ (CASE STUDIES)

### Case Study 1: MSOE Senior Design Final Presentation (`06_MSOE_Senior_Design_Specs_Calculations_Simulink_Results.pdf`)
* **Nguồn:** Milwaukee School of Engineering (MSOE) – Dự án Capstone Cơ điện tử.
* **Điểm học tập xuất sắc:**
  * *Slide 5–8 (Specs):* Bảng thông số ràng buộc nhiệm vụ (Design Target Table) với các cột đơn vị rõ ràng và phân màu độ ưu tiên (Must-have vs. Nice-to-have).
  * *Slide 14–22 (Simulink Modeling):* Cách chụp sơ đồ khối Simulink: Chia nhỏ các phân hệ (Subsystem) và phóng to từng khối quan trọng (Controller, Actuator, Load Dynamics) kèm chú thích tín hiệu vào/ra.
  * *Slide 23–35 (Results):* Mỗi slide kết quả chỉ có **1 đồ thị lớn** thể hiện đường đáp ứng thực tế đè lên đường đáp ứng lý thuyết, phía trên là câu kết luận khẳng định sai số nằm trong giới hạn cho phép.

### Case Study 2: NXP Hands-on Motor Control Workshop (`08_NXP_Hands_On_Workshop_Motor_Control_FOC_Simulink_Tuning.pdf`)
* **Nguồn:** NXP Semiconductors / Freescale Tech Forum.
* **Điểm học tập xuất sắc:**
  * Trình bày lý thuyết FOC bằng hình ảnh vector trực quan (Hệ tọa độ $abc \to \alpha\beta \to dq$).
  * Cách bố trí slide giải thích khâu giải tích: Đặt công thức toán học bên cạnh sơ đồ mạch tương đương, giúp người xem hiểu ngay bản chất vật lý của từng hệ số điện cảm $L_d, L_q$.
  * Quy trình chỉnh định tham số vòng dòng điện và tốc độ theo từng bước thực nghiệm rõ ràng.

### Case Study 3: MIT MechE CommLab Annotated Presentation (`03_MIT_CommLab_Technical_Presentation_Annotated_Example_1.pdf`)
* **Nguồn:** Viện Công nghệ Massachusetts (MIT) – Khoa Kỹ thuật Cơ khí.
* **Điểm học tập xuất sắc:**
  * Có phần chú giải bên lề (Callout Annotations) của các chuyên gia giao tiếp khoa học MIT chỉ ra tại sao từng slide thành công.
  * Hướng dẫn cách tạo **Storyline mạch lạc**: Mở đầu bằng bài toán thực tế $\to$ Đưa ra tiêu chí thiết kế $\to$ Giải thích mô hình $\to$ Trình bày dữ liệu kiểm nghiệm.

---

<a name="5-khung-suon-16-slide-bao-ve-do-an-chuan-dhbkhn"></a>
## 5. KHUNG SƯỜN 16 SLIDE BẢO VỆ ĐỒ ÁN CHUẨN ĐHBKHN (ÁP DỤNG IMRaD + A-E)

Khung slide dưới đây được thiết kế riêng cho đồ án **"Thiết Kế Hệ Truyền Động Điện Xe Con Cầu Trục Dầm Đôi"**, kế thừa 100% Template ĐHBKHN 16:9 (`Mô tả nguyên lý công nghệ.pptx`):

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ [Thanh Header Xanh Navy #0E2841 - Logo HUST]                                          │
│ ────────────────────────────────────────────────────────────────────────────────────── │
│ [ACTION TITLE / ASSERTION - CÂU KHẲNG ĐỊNH ĐẦY ĐỦ 2 DÒNG - CỠ CHỮ 28PT ĐẬM]           │
│                                                                                        │
│                           VÙNG TRỰC QUAN EVIDENCE (85% DIỆN TÍCH)                      │
│                                                                                        │
│    ┌───────────────────────────────────┐    ┌───────────────────────────────────┐     │
│    │     SƠ ĐỒ KHỐI / SƠ ĐỒ NGUYÊN LÝ  │    │     ĐỒ THỊ ĐÁP ỨNG / BẢNG SO SÁNH │     │
│    │     (Simulink Model / Circuit)    │    │     (Waveform / Target vs Actual) │     │
│    └───────────────────────────────────┘    └───────────────────────────────────┘     │
│                                                                                        │
│ ────────────────────────────────────────────────────────────────────────────────────── │
│ [Footer: Logo ĐHBKHN | Đồ án Thiết kế Truyền động điện | Nhóm 8.5-EMG | Slide X/16]     │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### Bảng Kịch bản Chi tiết 16 Slide Bảo vệ:

| Slide | Nhóm IMRaD | Tiêu đề Assertion chuẩn A-E (Action Title) | Nội dung Visual Evidence (Thân slide) | Lời thoại thuyết trình (Speaker Notes) |
| :---: | :---: | :--- | :--- | :--- |
| **01** | **Bìa** | **THIẾT KẾ HỆ TRUYỀN ĐỘNG CƠ CẤU XE CON CẦU TRỤC DẦM ĐÔI ($x = 2$)** | Logo ĐHBKHN, Nhóm 8.5-EMG, Danh sách 6 thành viên, GVHD: TS. Nguyễn Duy Đỉnh. | Kính chào Hội đồng, hôm nay Nhóm 8.5 xin báo cáo thiết kế hệ truyền động xe con cầu trục dầm đôi tải trọng 12 tấn. |
| **02** | **I** | **Cơ cấu xe con vận chuyển tải trọng 12.2 tấn đòi hỏi độ chính xác dừng và chống rung lắc cao** | Sơ đồ mặt bằng nhà xưởng, sơ đồ kết cấu cầu trục dầm đôi, bảng thông số tải trọng $Q = 12{,}222\text{ kg}$, $v = 0.12\text{ m/s}$. | Xe con hoạt động trong chế độ S3-40%, đòi hỏi khởi động êm và hãm dừng chính xác để triệt tiêu hiện tượng đu đưa tải. |
| **03** | **I** | **Hệ thống 18 yêu cầu kỹ thuật SRS xác lập các ngưỡng giới hạn cơ - điện đo lường được** | Sơ đồ P-Diagram Six Sigma (Tín hiệu vào, tác nhân nhiễu, tín hiệu ra) + Bảng tóm tắt chỉ tiêu CTQ ($a \le 0.5\text{ m/s}^2, \rho \le 2.0\text{ m/s}^3$). | Nhóm đã chuyển hóa nhu cầu công nghệ thành 18 yêu cầu kỹ thuật đo lường được làm căn cứ nghiệm thu toàn dự án. |
| **04** | **I** | **Cấu trúc FOC vòng kín có Encoder được lựa chọn vượt trội qua ma trận đánh đổi ICE** | Bảng ma trận so sánh 3 phương án: V/f hở, DTC và FOC có encoder; sơ đồ phân vùng Boundary Diagram (In-Scope vs. Out-of-Scope). | FOC vòng kín được lựa chọn nhờ khả năng làm chủ mô-men tại tốc độ thấp và triệt tiêu độ giật khi mang tải nặng. |
| **05** | **M** | **Động cơ KĐB 4.0 kW 4 cực thỏa mãn phát nóng đẳng trị và điều kiện mở máy quá tải** | Đồ thị chu kỳ phụ tải $M(t), P(t)$ chế độ S3; công thức tính công suất đẳng trị $P_{dt} = 3.65\text{ kW}$; bảng thông số nhãn động cơ ABB 4kW. | Dựa trên biểu đồ phụ tải S3-40%, nhóm chọn động cơ 4.0kW 1435 vòng/phút, đảm bảo dự phòng nhiệt và mô-men khởi động. |
| **06** | **M** | **Hộp giảm tốc bánh răng trụ 3 cấp ($i = 187$) chuẩn hóa vận tốc di chuyển thực tế đạt 0.1201 m/s** | Sơ đồ động học bánh xe con ($D_{bx} = 250\text{ mm}$); bảng thông số hộp số; giá trị mô men quán tính quy đổi về trục động cơ $J_{\Sigma} = 0.0211\text{ kg}\cdot\text{m}^2$. | Hộp số 3 cấp $i=187$ giúp vận tốc thực tế đạt 0.1201 m/s, sai lệch vận tốc nhỏ hơn 0.1% so với đề bài. |
| **07** | **M** | **14 công thức giải tích giải mã toàn bộ tham số mạch tương đương từ Nameplate vỏ động cơ** | Bảng đối chiếu 2 cột: 6 thông số nhãn máy ban đầu $\to$ 7 tham số mạch tương đương ($R_s = 1.82\Omega, R_r = 1.54\Omega, L_s = 0.21\text{H}, L_r = 0.21\text{H}, L_m = 0.198\text{H}, \sigma = 0.095, T_r = 0.136\text{s}$). | Không cần thử nghiệm không tải và ngắn mạch phức tạp, 14 công thức giải tích cho phép trích xuất chính xác tham số FOC. |
| **08** | **M** | **Mạch vòng dòng điện đạt băng thông tối ưu theo chuẩn Tối ưu độ lớn (Module Optimum)** | Sơ đồ hàm truyền mạch vòng dòng $i_{sd}, i_{sq}$; công thức tính $K_{pi}, T_{ii}$; biểu đồ Bode biên - pha của vòng dòng điện. | Áp dụng chuẩn MO, bộ điều khiển PI dòng điện triệt tiêu hằng số thời gian stator, đảm bảo đáp ứng nhanh trong 2.5 ms. |
| **09** | **M** | **Mạch vòng tốc độ được bù xen kênh và khử tác động nhiễu tải theo chuẩn Tối ưu đối xứng** | Sơ đồ cấu trúc FOC tích hợp khối Decoupling; công thức tính $K_{p\omega}, T_{i\omega}$; bộ lọc đặt trước (Pre-filter) triệt tiêu điểm zero. | Chuẩn SO kết hợp tiền lọc giúp hệ thống không bị vọt lố tốc độ khi tăng tốc và nhanh chóng phục hồi khi tải biến động. |
| **10** | **R** | **Mô hình mô phỏng Simulink tích hợp toàn diện mạch lực Simscape và giải thuật FOC số** | Ảnh chụp trực quan tổng thể sơ đồ Simulink: Subsystem Mạch lực, Subsystem FOC, Khối phát quỹ đạo S-curve, Khối Cơ cấu xe con. | Mô hình Simulink được chuẩn hóa theo kiến trúc Model-Based Design, phân tách mạch lực thực tế và phần mềm điều khiển. |
| **11** | **R** | **Quá trình khởi động êm ái theo quỹ đạo S-curve triệt tiêu hoàn toàn hiện tượng rung lắc tải** | Đồ thị so sánh đáp ứng tốc độ $v(t)$, gia tốc $a(t)$ và độ giật $\rho(t)$ giữa phương pháp Trapezoidal truyền thống và S-curve. | Quỹ đạo S-curve khống chế độ giật dưới $1.8\text{ m/s}^3$, loại bỏ hoàn toàn sốc động học cho kết cấu cơ khí cầu trục. |
| **12** | **R** | **Hệ thống phục hồi tốc độ trong 0.16s khi đóng đột ngột 100% tải định mức** | Đồ thị dạng sóng tốc độ $n(t)$, mô men điện từ $T_e(t)$ và dòng điện trục $q$ ($i_{sq}$) tại thời điểm đóng tải định mức $t = 2.0\text{s}$. | Độ sụt tốc độ tức thời chỉ $2.8\%$, dòng điện $i_{sq}$ tăng tương ứng đáp ứng chính xác mô men cản mà không gây bão hòa. |
| **13** | **R** | **Chu trình phanh cơ điện tử kết hợp hãm tái sinh đưa xe con dừng chính xác tại tọa độ đặt** | Đồ thị quá trình giảm tốc, dòng điện hãm qua điện trở $R_h$, tín hiệu đóng mở phanh cơ Electro-Mechanical Brake. | Phanh tái sinh hấp thụ $90\%$ động năng trước khi phanh cơ kích hoạt, đảm bảo an toàn và kéo dài tuổi thọ má phanh. |
| **14** | **D** | **Toàn bộ 18 chỉ tiêu kỹ thuật nghiệm thu DVP&R đều đạt trạng thái PASS mức L0** | Bảng ma trận đối chiếu 4 cột: Yêu cầu SRS | Ngưỡng thiết kế | Kết quả đo Simulink | Trạng thái nghiệm thu (PASS 100%). | Bảng DVP&R xác nhận toàn bộ chỉ tiêu về gia tốc, dòng đỉnh, độ ổn định và thời gian quá độ đều thỏa mãn tuyệt đối. |
| **15** | **D** | **Phân tích rủi ro kỹ thuật và giải pháp sẵn sàng cho giai đoạn thử nghiệm phần cứng (HIL)** | Sơ đồ cây phân tích độ nhạy nhiệt điện trở rotor ($R_r$) và giải pháp tích hợp thuật toán thích nghi MRAS. | Nhóm đã sẵn sàng giải pháp bù nhiệt độ điện trở rotor để chuẩn bị cho giai đoạn thử nghiệm trên chip DSP thực tế. |
| **16** | **Kết** | **Hệ truyền động FOC xe con cầu trục đạt tính khả thi cao và sẵn sàng triển khai thực nghiệm** | Slide Layout 4 (ĐHBKHN): Tóm tắt 3 kết quả đột phá, thông tin nhóm nghiên cứu, lời cảm ơn thầy hướng dẫn và hội đồng. | Xin trân trọng cảm ơn Thầy Đỉnh và Hội đồng đã lắng nghe. Nhóm 8.5 sẵn sàng đón nhận câu hỏi phản biện. |

---

<a name="6-danh-muc-duong-dan-file-goc--url-truc-tuyen"></a>
## 6. DANH MỤC ĐƯỜNG DẪN FILE GỐC & URL TRỰC TUYẾN

### 6.1. Nhóm Hướng dẫn Trình bày IMRaD & Assertion-Evidence
1. **Penn State 16:9 Slide Template:**  
   * Đường dẫn cục bộ: [`01_PennState_Assertion_Evidence_Template_16x9_Michael_Alley.pptx`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/01_PennState_Assertion_Evidence_Template_16x9_Michael_Alley.pptx)  
   * Nguồn: [Craft of Scientific Communication](https://www.craftscicom.org/uploads/5/6/1/4/56145985/ae_presentation_template_16_9_ratio.pptx)
2. **Penn State 4:3 Slide Template:**  
   * Đường dẫn cục bộ: [`02_PennState_Assertion_Evidence_Template_4x3_Michael_Alley.pptx`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/02_PennState_Assertion_Evidence_Template_4x3_Michael_Alley.pptx)  
   * Nguồn: [Craft of Scientific Communication](https://www.craftscicom.org/uploads/5/6/1/4/56145985/ae_presentation_template.pptx)
3. **MIT CommLab System Design Presentation (Annotated):**  
   * Đường dẫn cục bộ: [`03_MIT_CommLab_Technical_Presentation_Annotated_Example_1.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/03_MIT_CommLab_Technical_Presentation_Annotated_Example_1.pdf)  
   * Nguồn: [MIT Mechanical Engineering Communication Lab](https://mitcommlab.mit.edu/meche/commkit/technical-presentation/)
4. **MIT CommLab Technical Defense Presentation (Annotated):**  
   * Đường dẫn cục bộ: [`04_MIT_CommLab_Technical_Presentation_Annotated_Example_2.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/04_MIT_CommLab_Technical_Presentation_Annotated_Example_2.pdf)  
   * Nguồn: [MIT MechE CommKit](https://mitcommlab.mit.edu/meche/wp-content/uploads/sites/8/2018/03/CommKit_TechnicalPresentation_AAE2.pdf)
5. **Purdue OWL Engineering Reports Slide Deck:**  
   * Đường dẫn cục bộ: [`05_Purdue_OWL_Writing_Engineering_Reports_Presentation.ppt`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/05_Purdue_OWL_Writing_Engineering_Reports_Presentation.ppt)  
   * Nguồn: [Purdue University Online Writing Lab](https://owl.purdue.edu/)
6. **IEEE Technical Presentation Guidelines:**  
   * Đường dẫn cục bộ: [`06_IEEE_Official_Technical_Presentation_Guidelines.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/06_IEEE_Official_Technical_Presentation_Guidelines.pdf)  
   * Nguồn: [IEEE Standards Association](https://standards.ieee.org/)
7. **Iowa State University Capstone Presentation Guide:**  
   * Đường dẫn cục bộ: [`07_Iowa_State_Univ_ECE_Final_Presentation_Design_Specs_Validation.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/01_Huong_Dan_Trinh_Bay_IMRaD_AE/07_Iowa_State_Univ_ECE_Final_Presentation_Design_Specs_Validation.pdf)  
   * Nguồn: [Iowa State ECE](https://seniord.ece.iastate.edu/)

### 6.2. Nhóm Slide Mẫu Tính Toán & Mô Phỏng
1. **Slide PPTX Mẫu ĐHBKHN – Nhóm 2 Xe Con Cầu Trục:**  
   * Đường dẫn cục bộ: [`01_HUST_Slide_Mau_Nhom2_Truyen_Dong_Xe_Con_Cau_Truc.pptx`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/01_HUST_Slide_Mau_Nhom2_Truyen_Dong_Xe_Con_Cau_Truc.pptx)  
   * Phân loại: Slide bảo vệ đồ án truyền động điện thực tế môn học EE4332.
2. **Báo Cáo Kỹ Thuật BTL Mẫu ĐHBKHN – Nhóm 4:**  
   * Đường dẫn cục bộ: [`02_HUST_BTL_Mau_Nhom4_Thiet_Ke_Truyen_Dong_Dien.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/02_HUST_BTL_Mau_Nhom4_Thiet_Ke_Truyen_Dong_Dien.pdf)  
   * Phân loại: Thuyết minh tính toán chọn động cơ, tính cản và mô phỏng hoàn chỉnh.
3. **MSOE Capstone Final Presentation (Specs -> Sizing -> Simulink -> Results):**  
   * Đường dẫn cục bộ: [`06_MSOE_Senior_Design_Specs_Calculations_Simulink_Results.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/06_MSOE_Senior_Design_Specs_Calculations_Simulink_Results.pdf)  
   * Nguồn: [Milwaukee School of Engineering Capstone](https://www.nfpa.com/)
4. **NXP Motor Control Workshop (FOC, Math & Simulink Tuning):**  
   * Đường dẫn cục bộ: [`08_NXP_Hands_On_Workshop_Motor_Control_FOC_Simulink_Tuning.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/08_NXP_Hands_On_Workshop_Motor_Control_FOC_Simulink_Tuning.pdf)  
   * Nguồn: [NXP Community](https://community.nxp.com/)
5. **MIT OCW Space Systems Engineering (MBSE & Simulink Data Flow):**  
   * Đường dẫn cục bộ: [`10_MIT_OCW_Space_Systems_Engineering_Simulink_Modules_Presentation.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/10_MIT_OCW_Space_Systems_Engineering_Simulink_Modules_Presentation.pdf)  
   * Nguồn: [MIT OpenCourseWare](https://ocw.mit.edu/)
6. **NLR Analytical Modeling vs. FEA Simulation Verification:**  
   * Đường dẫn cục bộ: [`04_Analytical_Modeling_Parameters_Simulation_FEA_Comparison.pdf`](file:///d:/Tài%20liệu%20học%20tập/Kỳ%202026.1/Thiết%20Kế%20TĐĐ/Project/Hình%20thức/02_Slide_Mau_Tinh_Toan_Mo_Phong/04_Analytical_Modeling_Parameters_Simulation_FEA_Comparison.pdf)  
   * Nguồn: [NLR / OSTI Repository](https://docs.nlr.gov/)
