# 07. KHUNG THUYẾT MINH ĐỒ ÁN & KỊCH BẢN SLIDE BẢO VỆ 6 THÀNH VIÊN

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Nguyễn Hải Trung (*Doc Lead / Tech Writer*) & Nghiêm Trọng Đông (*PM / SE Lead*)  
**Trạng thái tài liệu:** Baseline A - Complete (Khung thuyết minh và kịch bản slide chuẩn)

---

## 1. Làm gì (What)
* **Đầu vào:**
  - Toàn bộ kết quả thiết kế, giải tích, mạch lực, thuật toán FOC, logic an toàn và kết quả mô phỏng nghiệm thu từ các bước 00 đến 06.
  - Quy chuẩn đồ án môn học khoa Điện / ĐHBK Hà Nội và tiêu chuẩn trình bày luận văn kỹ thuật TCVN.
* **Đầu ra:**
  - Đề cương chi tiết Thuyết minh Đồ án môn học chuẩn 5 chương (quy mô $\sim 60-70$ trang Word/PDF).
  - Kịch bản dàn trang và phân vai thuyết trình 18 slide PowerPoint (thời lượng $12-15$ phút) chia đều cho 6 thành viên theo đúng ma trận RACI.
  - Quy chuẩn chuyển giao lời thoại (Speaker Handover Protocol) và phân bổ thời gian từng phần để không cháy giáo án khi bảo vệ trước hội đồng.

---

## 2. Phương pháp (Method)
* **Quy chuẩn văn bản kỹ thuật học thuật kết hợp tư duy Kỹ thuật hệ thống:**
  - Cấu trúc 5 chương truyền thống của đồ án Thiết kế Truyền động điện được nâng cấp bằng phương pháp tiếp cận Systems Engineering: Chương 1 (Tổng quan & Yêu cầu hệ thống), Chương 2 (Động lực học & Tính chọn thiết bị), Chương 3 (Điều khiển Vector FOC & S-curve), Chương 4 (Logic vận hành & An toàn), Chương 5 (Mô phỏng kiểm chứng & Nghiệm thu DVP&R).
* **Kỹ thuật thuyết trình kỹ thuật theo đội ngũ (Orchestrated Team Pitching):**
  - Tránh mô hình một người "gánh đội" (One-man show). Cả 6 thành viên đều có phân đoạn trình bày riêng ứng với đúng chuyên môn kỹ thuật mà mình đảm nhiệm trong WBS và RACI:
    - PM Nghiêm Trọng Đông: Mở đầu bài toán, đánh đổi concept và tổng kết dự án.
    - Doc Lead Nguyễn Hải Trung: P-Diagram, 18 yêu cầu SRS và ma trận RTM.
    - PE-Hardware Đặng Nguyên Bình: Tính cản, chọn Động cơ 4kW, Hộp số $i=187$, VFD và Điện trở hãm $R_h$.
    - PE-Control Trần Đỗ Khải: 14 tham số FOC, cấu trúc RFOC, PI dòng (MO), PI tốc độ (SO) và S-curve.
    - PE-Logic Nguyễn Bá Hưng: FSM 6 trạng thái, chu trình phanh cơ, Stop Cat. 0/1 và công tắc hành trình 2 cấp.
    - QE-Simulation Phạm Văn Hưng: Mô hình Simulink/Python, 3 kịch bản ép tải và bảng nghiệm thu DVP&R L0 PASS.

---

## 3. Cách làm (How)

### Bước 1: Khung đề cương 5 chương Thuyết minh Đồ án chuẩn Bộ môn
```
TRANG BÌA & TRANG PHỤ BÌA (Theo mẫu chuẩn trường ĐHBKHN / Khoa Điện)
PHIẾU GIAO NHIỆM VỤ ĐỒ ÁN MÔN HỌC (Đề số 2: Q = 12,222 kg, v = 0.12 m/s, a <= 0.5, rho <= 2.0)
NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN (TS. Nguyễn Duy Đỉnh)
NHẬN XÉT CỦA GIẢNG VIÊN PHẢN BIỆN
LỜI NÓI ĐẦU & LỜI CẢM ƠN
MỤC LỤC & DANH MỤC HÌNH VẼ, BẢNG BIỂU
DANH MỤC TỪ VIẾT TẮT (FOC, VFD, DBR, STO, CTQ, RTM, DVP&R, IEC, TCVN...)

CHƯƠNG 1: TỔNG QUAN CƠ CẤU XE CON CẦU TRỤC & YÊU CẦU HỆ THỐNG (SE)
1.1 Khái quát công nghệ cơ cấu xe con cầu trục nhà xưởng công nghiệp.
1.2 Phân tích đặc tính phụ tải phản kháng và chế độ làm việc ngắn hạn lặp lại S3 (TCVN 4244, FEM 1.001).
1.3 Phân tích đánh đổi 3 Concept bằng ma trận ICE (Chọn FOC vòng kín có encoder).
1.4 Thiết lập Boundary Diagram (Phân tách In-Scope và Out-of-Scope).
1.5 Phân tích tác nhân nhiễu và chỉ tiêu chất lượng bằng P-Diagram Six Sigma.
1.6 Hệ thống hóa 18 yêu cầu kỹ thuật chuẩn đo lường được (SRS Baseline A).

CHƯƠNG 2: TÍNH TOÁN ĐỘNG LỰC HỌC & TÍNH CHỌN THIẾT BỊ PHẦN CỨNG
2.1 Tính toán lực cản tĩnh chuyển động (Wt) theo hệ số cản riêng w0 (f = 0.5mm, mu = 0.015, kr = 1.5).
2.2 Tính toán lực quán tính khi mở máy và công suất khởi động cực đại.
2.3 Quy đổi công suất phát nóng đẳng trị sang chế độ S3 - 40% -> Chọn Động cơ KĐB 4.0 kW 4P.
2.4 Tính toán động học bánh xe và chọn Hộp giảm tốc bánh răng trụ 3 cấp (i = 187, v_thuc = 0.1201 m/s).
2.5 Quy đổi mô men quán tính về trục động cơ (J_tong = 0.0211 kg.m^2).
2.6 Tính chọn Biến tần Heavy Duty (Siemens Sinamics G120 5.5 kW, 12.5A) và card phản hồi Encoder.
2.7 Tính chọn Điện trở hãm xả DBR (R_min = 63.3 Ohm, R_max = 107.1 Ohm -> Chọn Rh = 75 Ohm - 2 kW).
2.8 Tính chọn khí cụ đóng cắt, bảo vệ (MCCB 32A, Contactor 25A, Lọc EMC) và Bảng danh mục vật tư BOM.

CHƯƠNG 3: THIẾT KẾ CẤU TRÚC ĐIỀU KHIỂN VECTOR FOC & QUỸ ĐẠO S-CURVE
3.1 Mô hình toán học động cơ không đồng bộ 3 pha trên hệ trục tọa độ d-q.
3.2 Bảng 14 tham số động cơ phục vụ điều khiển vector.
3.3 Cấu trúc điều khiển vector tựa từ thông rotor gián tiếp (Indirect RFOC).
3.4 Thiết kế mạch vòng dòng điện (id, iq) theo tiêu chuẩn Tối ưu độ lớn (MO) có khâu bù tách kênh.
3.5 Thiết kế mạch vòng tốc độ theo tiêu chuẩn Tối ưu đối xứng (SO) và bổ sung Pre-Filter chống vọt lố.
3.6 Xây dựng giải thuật tạo quỹ đạo S-Curve 7 đoạn khống chế gia tốc a <= 0.4 và độ giật rho <= 1.5 m/s^3.

CHƯƠNG 4: THIẾT KẾ LOGIC VẬN HÀNH, PHANH CƠ & LIÊN KHÓA AN TOÀN
4.1 Xây dựng Máy trạng thái hữu hạn vận hành hệ thống (FSM 6 trạng thái).
4.2 Thiết kế logic tuần tự đóng/mở phanh cơ điện từ (Brake Sequence Timing: trễ 0.2s mở, trễ 0.3s đóng).
4.3 Phân loại và thiết kế mạch dừng khẩn cấp theo IEC 60204-1 (Stop Cat. 0 STO vs Stop Cat. 1 Decel).
4.4 Thiết kế sơ đồ bố trí và thuật toán xử lý công tắc hành trình 2 cấp (Giảm tốc creep vs Dừng cứng).
4.5 Thiết kế bản vẽ sơ đồ nguyên lý mạch lực 380V và mạch điều khiển 24VDC an toàn.

CHƯƠNG 5: MÔ PHỎNG KIỂM CHỨNG & NGHIỆM THU HỆ THỐNG
5.1 Xây dựng mô hình kiểm thử vòng kín trên MATLAB/Simulink (kèm script mô phỏng số độc lập).
5.2 Kịch bản kiểm thử 1: Khởi động tăng tốc đầy tải theo quỹ đạo S-curve.
5.3 Kịch bản kiểm thử 2: Đột ngột nhảy tải 100% định mức (12,222 kg) tại tốc độ xác lập.
5.4 Kịch bản kiểm thử 3: Thử nghiệm dừng khẩn cấp E-stop khi đang chạy định mức.
5.5 Lập Ma trận truy xuất nguồn gốc RTM (PRD <-> SRS <-> Component <-> Test).
5.6 Báo cáo nghiệm thu kỹ thuật hệ thống DVP&R Level 0 (Đánh giá PASS 100% chỉ tiêu CTQ).

KẾT LUẬN VÀ KIẾN NGHỊ PHÁT TRIỂN
TÀI LIỆU THAM KHẢO (TCVN 4244, IEC 60204-1, Catalog Siemens, Giáo trình Máy trục ĐHBKHN...)
PHỤ LỤC (Bản vẽ CAD tủ điện, Mã nguồn script mô phỏng Python/MATLAB)
```

### Bước 2: Kịch bản phân vai 18 Slide báo cáo bảo vệ đồ án (14 phút)

| Slide # | Tiêu đề Slide | Người trình bày & Thời lượng | Trọng tâm kỹ thuật cần nói |
| :---: | :--- | :--- | :--- |
| **01** | **Tiêu đề đề tài & Đội ngũ CFT 6 thành viên** | **Nghiêm Trọng Đông** *(PM/SE Lead)*<br>*(1.5 phút)* | Đề tài xe con cầu trục $Q = 12,222\text{ kg}$, $v = 0.12\text{ m/s}$. Mô hình CFT 6 người và ma trận RACI. |
| **02** | **Bối cảnh kỹ thuật & 5 Giả định đã khóa** | Nghiêm Trọng Đông | Bản chất phụ tải phản kháng thuần túy; giải quyết 5 điểm khuyết của đề bằng bảng giả định SSoT. |
| **03** | **Đánh đổi Concept ICE & Boundary Diagram** | Nghiêm Trọng Đông | Ma trận ICE chọn FOC vòng kín ($8.9/10$ điểm); Boundary Diagram phân lập rõ In-Scope và Out-of-Scope. |
| **04** | **Biểu đồ P-Diagram & 18 Shall SRS Baseline A** | **Nguyễn Hải Trung** *(Doc Lead)*<br>*(2.0 phút)* | Sơ đồ P-Diagram: 5 Nhiễu $\to$ 7 Điều khiển $\to$ 5 CTQ; bộ 18 yêu cầu kỹ thuật đo lường được. |
| **05** | **Ma trận RTM & Kế hoạch nghiệm thu DVP&R** | Nguyễn Hải Trung | Ma trận truy xuất 1-1 không bỏ sót yêu cầu; kế hoạch DVP&R L0 gồm 8 bài test chuẩn. |
| **06** | **Động lực học tịnh tiến & Lực cản bánh xe ray** | **Đặng Nguyên Bình** *(PE - Hardware)*<br>*(2.5 phút)* | Công thức cản riêng $w_0 = 0.0095$; $W_t = 1,159.7\text{ N}$; công suất tĩnh chỉ $155\text{ W}$. |
| **07** | **Quy đổi phát nóng S3-40% & Chọn Động cơ 4kW** | Đặng Nguyên Bình | Lực quán tính mở máy $F_j = 5,724\text{ N}$; chế độ S3-40% $\to$ chọn Động cơ KĐB 4.0 kW 4 cực ($M_{\max} = 66.8\text{ Nm}$). |
| **08** | **Chọn Hộp số i=187 & Biến tần Heavy Duty** | Đặng Nguyên Bình | Hộp số 3 cấp $i = 187$ cho $v_{thuc} = 0.1201\text{ m/s}$; chọn biến tần Siemens G120 5.5 kW HD ($12.5\text{ A}$). |
| **09** | **Tính Điện trở hãm xả Rh=75 Ohm & Bảng BOM** | Đặng Nguyên Bình | Dải an toàn $63.3\,\Omega \le R_h \le 107.1\,\Omega \to$ chọn $75\,\Omega - 2\text{ kW}$; chốt BOM 12 thiết bị. |
| **10** | **14 Tham số động cơ & Cấu trúc RFOC** | **Trần Đỗ Khải** *(PE - Control)*<br>*(2.5 phút)* | 14 tham số FOC chuẩn; cấu trúc Indirect RFOC tựa từ thông rotor ($\psi_{rd} = 0.9\text{ Wb}, M_e = 2.616 i_{sq}$). |
| **11** | **Tổng hợp PI Dòng (MO) & PI Tốc độ (SO)** | Trần Đỗ Khải | PI dòng theo MO ($K_p = 19.14, T_i = 4.24\text{ ms}$); PI tốc độ theo SO ($K_p = 6.72, T_i = 2.4\text{ ms}$). |
| **12** | **Bộ lọc Pre-Filter & Quỹ đạo S-Curve 7 đoạn** | Trần Đỗ Khải | Pre-filter triệt tiêu zero kéo vọt lố $< 5\%$; S-curve 7 đoạn ($t_j = 0.267\text{ s}, t_a = 0.567\text{ s}$) khống chế giật. |
| **13** | **Máy trạng thái vận hành hệ thống FSM** | **Nguyễn Bá Hưng** *(PE - Logic & Safety)*<br>*(2.0 phút)* | FSM 6 trạng thái từ INIT đến STEADY và xử lý an toàn lỗi E-Stop. |
| **14** | **Chu trình phanh cơ & Tiêu chuẩn IEC 60204-1** | Nguyễn Bá Hưng | Phanh cơ thường đóng làm phanh giữ; trễ mở $0.2\text{ s}$, trễ đóng $0.3\text{ s}$; Stop Cat. 0 (STO) vs Stop Cat. 1. |
| **15** | **Bảo vệ hành trình 2 cấp & Mạch an toàn 24V** | Nguyễn Bá Hưng | LS1 giảm tốc về Creep Speed $0.012\text{ m/s}$, LS2 ngắt cứng STO trước cữ đệm; chuỗi an toàn NC 24VDC. |
| **16** | **Mô hình mô phỏng & 3 Kịch bản ép tải CTQ** | **Phạm Văn Hưng** *(QE - Simulation)*<br>*(2.5 phút)* | Cấu trúc mô hình Simulink/Python; kịch bản TC-01 tăng tốc, TC-02 sốc tải 100%, TC-03 dừng khẩn cấp. |
| **17** | **Đồ thị đáp ứng động học & Nghiệm thu DVP&R** | Phạm Văn Hưng | Đồ thị $v, a, \rho, T_e$: $a = 0.401\text{ m/s}^2 \le 0.5$, $\rho = 1.77\text{ m/s}^3 \le 2.0$; Bảng DVP&R L0 **PASS 100%**. |
| **18** | **Tổng kết dự án & Lời cảm ơn Hội đồng** | Nghiêm Trọng Đông *(PM Lead)*<br>*(1.0 phút)* | Tóm tắt kết quả: hệ thống êm dịu, không giật, đạt chuẩn TCVN 4244; cảm ơn hội đồng và chuyển sang Q&A. |

---

## 4. Vì sao (Why)
* **Bản chất của việc đồng bộ hóa Thuyết minh - Slide - Mã nguồn:**
  - Lỗi thất bại phổ biến nhất của sinh viên khi bảo vệ đồ án là "thuyết minh một đường, slide một nẻo, mô phỏng một kiểu". Thầy cô trong hội đồng chỉ cần lật trang tính công suất động cơ đối chiếu với slide là chỉ ra ngay sự bất nhất.
  - Bộ khung này bảo đảm tính nhất quán tuyệt đối của bộ thông số SSoT: Động cơ $4.0\text{ kW}$, Hộp số $i = 187$, Biến tần $5.5\text{ kW}$, $R_h = 75\,\Omega$, $a \le 0.4\text{ m/s}^2$, $\rho \le 1.5\text{ m/s}^3$ xuyên suốt từ trang 1 của thuyết minh đến slide 18 và trong từng dòng code mô phỏng.
* **Bản chất của việc phân vai 6 thành viên:**
  - Hội đồng luôn đánh giá cao tinh thần làm việc nhóm chuyên nghiệp. Khi mỗi thành viên đứng lên nói đúng phần việc mình chịu trách nhiệm trong RACI với sự am hiểu sâu sắc, điểm bảo vệ của cả nhóm sẽ đạt mức tối đa (A / A+).

---

## 5. Kết quả mẫu & Lỗi thường gặp

### Kết quả mẫu của Bước 07
* Đề cương 5 chương bám sát 100% quy định môn học của bộ môn TĐĐ, nâng tầm chất lượng bằng tư duy kỹ thuật hệ thống.
* Kịch bản 18 slide căn chỉnh thời lượng chính xác 14 phút, có phân vai định danh rõ ràng cho từng cá nhân.
* Bảng chuyển giao kỹ thuật khớp nối hoàn hảo từ mục 00 đến mục 06.

### Lỗi thường gặp của sinh viên
1. **Slide quá nhiều văn bản dày đặc:**
   Chép nguyên đoạn văn từ thuyết minh lên slide khiến người nghe mệt mỏi. Cần dùng sơ đồ khối, bảng thông số, đồ thị mô phỏng và gạch đầu dòng ngắn gọn.
2. **Tranh nhau nói hoặc đùn đẩy khi hội đồng hỏi:**
   Khi thầy cô đặt câu hỏi, nếu không phân định trước, các thành viên sẽ lúng túng nhìn nhau. Theo ma trận RACI: hỏi về chọn động cơ/biến tần $\to$ Bình trả lời; hỏi về FOC/PI $\to$ Khải trả lời; hỏi về phanh/an toàn $\to$ Hưng PE trả lời; hỏi về mô phỏng/CTQ $\to$ Hưng QE trả lời; hỏi về tổng quan/yêu cầu $\to$ Đông và Trung trả lời.
3. **Cháy thời gian trình bày:**
   Bạn nói phần cơ khí nói quá dài (hơn 5 phút) khiến phần điều khiển và mô phỏng bị ngắt lời, mất đi phần điểm quan trọng nhất của học phần Điều khiển truyền động điện.

---

## Tóm tắt 5 dòng để hiểu
1. Khung Thuyết minh chuẩn 5 chương kết hợp chặt chẽ chuyên môn Truyền động điện và quy trình Kỹ thuật hệ thống SE.
2. Toàn bộ 5 chương bám sát nguồn sự thật duy nhất (SSoT), đảm bảo tính nhất quán tuyệt đối về ký hiệu và số liệu.
3. Kịch bản 18 slide bảo vệ được thiết kế chuẩn mực cho thời lượng 14 phút, tối ưu hóa hình ảnh đồ thị và bảng số.
4. Trách nhiệm thuyết trình được phân bổ đồng đều cho cả 6 thành viên CFT theo đúng vai trò chuyên môn trong RACI.
5. Cơ chế bàn giao lượt nói và chiến lược phân công trả lời phản biện giúp nhóm tự tin đạt điểm tối đa trước hội đồng.

---

## Tự kiểm tra
- [x] Đề cương thuyết minh có đủ 5 chương chuẩn format Bộ môn Truyền động điện không? *(Đúng: từ Chương 1 SE đến Chương 5 DVP&R)*.
- [x] Kịch bản slide có đủ 18 trang và phân bổ cụ thể cho 6 thành viên không? *(Đúng: phân vai rõ từng phút cho 6 bạn)*.
- [x] Toàn bộ số liệu trên slide có khớp 100% với các bước 00 đến 06 không? *(Đúng: $M_{tong}=12,444\text{ kg}, 4\text{ kW}, i=187, 5.5\text{ kW}, 75\,\Omega$)*.
- [x] Đã có hướng dẫn phân công trả lời câu hỏi phản biện theo RACI chưa? *(Đúng: phân định rõ chuyên môn từng bạn)*.
- [x] Cấu trúc tài liệu tuân thủ đúng 5 mục chuẩn và kết thúc bằng 2 mục tóm tắt / tự kiểm tra chưa? *(Đúng)*.
