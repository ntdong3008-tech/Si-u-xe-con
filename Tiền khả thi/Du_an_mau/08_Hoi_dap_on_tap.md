# 08. HỎI ĐÁP ÔN TẬP & BẢNG THUẬT NGỮ CHUYÊN NGÀNH BẢO VỆ ĐỒ ÁN

**Đề tài:** Thiết Kế Hệ Truyền Động Điện Cơ Cấu Xe Con Cầu Trục  
**Học phần:** Thiết kế Hệ thống Truyền động điện  
**Kỹ sư phụ trách:** Toàn đội CFT (Nhóm 8.5-EMG)  
**Trạng thái tài liệu:** Final Defense Preparation - Frozen

---

## PHẦN 1: BẢNG THUẬT NGỮ CHUYÊN NGÀNH (GLOSSARY)

Bảng tra cứu nhanh các thuật ngữ then chốt trong kỹ thuật truyền động điện và kỹ thuật hệ thống (SE) dùng trong đồ án:

| STT | Thuật ngữ | Tên tiếng Anh đầy đủ | Định nghĩa & Ý nghĩa kỹ thuật trong đồ án |
| :---: | :--- | :--- | :--- |
| 1 | **FOC** | **Field-Oriented Control**<br>*(Điều khiển tựa từ thông)* | Phương pháp điều khiển biến tần vector tách rời hai thành phần dòng điện stator trên hệ trục tọa độ quay đồng bộ $d-q$: trục $d$ điều khiển từ thông rotor ($\psi_r$) và trục $q$ điều khiển mô men điện từ ($M_e$). Biến động cơ KĐB xoay chiều thành động cơ DC kích từ độc lập, đáp ứng mô men cực nhanh và sinh $180-200\% M_n$ ngay tại $0\text{ rpm}$. |
| 2 | **S3** | **Intermittent Periodic Duty**<br>*(Chế độ ngắn hạn lặp lại)* | Chế độ làm việc theo chuẩn IEC 60034-1 của thiết bị nâng: bao gồm các chu kỳ làm việc mang tải ($t_{lv}$) xen kẽ thời gian nghỉ ngắt điện ($t_{nghi}$) với chu kỳ $T_{ck} \le 10\text{ phút}$. Động cơ chưa kịp đạt nhiệt độ ổn định khi chạy và chưa kịp nguội hẳn về môi trường khi nghỉ. |
| 3 | **ED%** | **Duty Factor / Cyclic Duration Factor**<br>*(Hệ số tiếp điện tương đối)* | Tỷ lệ phần trăm thời gian mang điện so với tổng thời gian chu kỳ: $ED\% = \frac{t_{lv}}{t_{lv} + t_{nghi}} \times 100\%$. Dải tiêu chuẩn gồm $15\%, 25\%, 40\%, 60\%$. Đồ án thiết kế chuẩn ở mức $ED_{dm} = 40\%$. |
| 4 | **Jerk**<br>*(Độ giật $\rho$)* | **Time Derivative of Acceleration**<br>*(Đạo hàm gia tốc theo thời gian)* | Đại lượng đo lường tốc độ biến thiên gia tốc: $\rho = \frac{da}{dt} = \frac{d^2v}{dt^2}$ (đơn vị $\text{m/s}^3$). Độ giật quyết định độ êm cơ khí và kích thích rung lắc con lắc tải treo cáp 12m. Đề bài khống chế $\rho \le 2.0\text{ m/s}^3$; thiết kế đạt $1.833\text{ m/s}^3$. |
| 5 | **RTM** | **Requirements Traceability Matrix**<br>*(Ma trận truy xuất nguồn gốc yêu cầu)* | Bảng quản trị kỹ thuật hệ thống (NASA/INCOSE) thiết lập liên kết hai chiều ($1-1$) từ yêu cầu vận hành (PRD) $\to$ yêu cầu kỹ thuật (SRS) $\to$ thành phần thiết kế phần cứng/thuật toán $\to$ bài kiểm thử nghiệm thu (DVP&R L0). Đảm bảo không bỏ sót yêu cầu và không làm thừa chức năng. |
| 6 | **DVP&R L0** | **Design Verification Plan & Report Level 0**<br>*(Kế hoạch & Báo cáo nghiệm thu cấp 0)* | Tài liệu kỹ thuật nghiệm thu thiết kế cấp hệ thống trước khi xuất xưởng/bảo vệ. Quy định rõ điều kiện kiểm thử, tiêu chí đạt định lượng, kết quả đo thực tế từ mô phỏng số và chữ ký chịu trách nhiệm của từng kỹ sư chuyên trách. |
| 7 | **STO** | **Safe Torque Off**<br>*(Ngắt mô men an toàn)* | Chức năng an toàn phần cứng tích hợp trên biến tần (theo IEC 61800-5-2, SIL 2 / PL d). Khi kích hoạt, cổng điều khiển van bán dẫn IGBT lập tức bị khóa, ngắt nguồn năng lượng quay của từ trường, động cơ không thể sinh mô men quay. STO không thay thế phanh cơ giữ tải. |
| 8 | **RFOC** | **Rotor Flux-Oriented Control**<br>*(FOC tựa từ thông Rotor)* | Cấu trúc FOC định hướng trục $d$ trùng với vector từ thông rotor ($\psi_{rd} = \psi_r, \psi_{rq} = 0$). Đồ án dùng RFOC gián tiếp (Indirect RFOC), tính góc từ thông $\theta_e$ bằng cách tích phân tổng tốc độ góc rotor và tần số trượt tính toán $\omega_{sl}$. |
| 9 | **MO** | **Modulus Optimum**<br>*(Tiêu chuẩn tối ưu độ lớn)* | Phương pháp tổng hợp bộ điều khiển (thường là PI) cho đối tượng quán tính không có khâu tích phân thuần túy. Chọn hằng số tích phân $T_{ii} = T_\sigma$ để triệt tiêu cực lớn của mạch stator, tạo đáp ứng biên độ dòng phẳng và nhanh nhất ($< 2\text{ ms}$) mà không vọt lố. |
| 10 | **SO** | **Symmetrical Optimum**<br>*(Tiêu chuẩn tối ưu đối xứng)* | Phương pháp tổng hợp bộ điều khiển PI cho đối tượng có sẵn khâu tích phân cơ học thuần túy ($J \frac{d\omega}{dt} = M$). Đặt tần số cắt vào tâm đối xứng hình học của đặc tính pha để cực đại hóa góc dự trữ pha ($\phi_m \approx 45^\circ$ với hệ số $a=2.4$), tối ưu khả năng dập tắt nhiễu tải. |
| 11 | **S-Curve** | **7-Segment S-Curve Trajectory**<br>*(Quỹ đạo vận tốc chữ S 7 đoạn)* | Bộ tạo tín hiệu đặt vận tốc phân đoạn liên tục giúp giới hạn đồng thời cả gia tốc $a_{\max} \le 0.4\text{ m/s}^2$ và độ giật $\rho_{\max} \le 1.5\text{ m/s}^3$, loại bỏ xung kích va đập cơ khí và tránh tần số cộng hưởng lắc của móc cẩu. |
| 12 | **Chopper & DBR**| **Braking Chopper & Dynamic Braking Resistor**<br>*(Bộ băm hãm & Điện trở xả hãm)* | Cụm mạch xả năng lượng tái sinh: Khi xe con giảm tốc, động cơ làm việc ở chế độ máy phát nạp điện về DC-bus. Khi điện áp vượt ngưỡng kích hoạt ($760\text{V}$), van IGBT Chopper mở xung dẫn dòng xả qua điện trở hãm $R_h = 75\,\Omega$ biến điện năng thành nhiệt năng, chống nổ tụ DC. |
| 13 | **SSoT** | **Single Source of Truth**<br>*(Nguồn sự thật duy nhất)* | Nguyên tắc quản trị dữ liệu kỹ thuật: Toàn bộ thành viên và các tài liệu thiết kế (00 đến 08) cùng dẫn xuất từ một bảng thông số đã khóa kỹ thuật duy nhất, triệt tiêu mâu thuẫn số liệu chéo. |
| 14 | **CTQ** | **Critical to Quality**<br>*(Chỉ tiêu chất lượng trọng yếu)* | Các thông số đầu ra kỹ thuật then chốt bắt buộc phải thỏa mãn: $a_{\max} \le 0.5\text{ m/s}^2, \rho_{\max} \le 2.0\text{ m/s}^3, e_{xl} \le 5\%, \sigma \le 10\%, t_{stop} \le 2.0\text{ s}$. |
| 15 | **FSM** | **Finite State Machine**<br>*(Máy trạng thái hữu hạn)* | Mô hình logic điều khiển vận hành phân chia chu trình làm việc của biến tần thành 6 trạng thái độc lập (INIT, READY, ACCEL, STEADY, DECEL, STOP_HOLD) cùng các nhánh an toàn (FAULT, ESTOP), ngăn ngừa xung đột lệnh. |
| 16 | **Pre-filter** | **Reference Pre-filter**<br>*(Bộ lọc quán tính đặt trước)* | Khâu quán tính bậc nhất $G_f(s) = \frac{1}{1 + T_{i\omega} s}$ đặt trước tín hiệu đặt tốc độ nhằm triệt tiêu điểm không zero do khâu tích phân của bộ PI (SO) tạo ra, kéo độ vọt lố từ $43\%$ về sát $0\%$. |

---

## PHẦN 2: 10 CÂU HỎI TRỌNG TÂM HỘI ĐỒNG THƯỜNG HỎI & GỢI Ý TRẢ LỜI NGẮN GỌN

---

### Câu 1: Tại sao công suất chạy đều của xe con chỉ 155 W mà nhóm lại chọn động cơ tới 4.0 kW? Có bị thừa công suất quá mức không?
* **Bản chất kỹ thuật:** Phụ tải xe con là phụ tải phản kháng ma sát lăn trên ray thép rất nhỏ ($w_0 = 0.0095$), nhưng khối lượng tịnh tiến quán tính rất lớn ($12,444\text{ kg}$).
* **Gợi ý trả lời ngắn (dưới 45s):**  
  > *"Thưa thầy cô, công suất tĩnh $155\text{ W}$ chỉ là công suất khi xe chạy đều bù ma sát lăn. Động cơ xe con **không chọn theo công suất chạy đều**, mà bắt buộc phải chọn theo **lực quán tính gia tốc mở máy ($F_j = 5,724\text{ N}$)** và **điều kiện phát nóng ở chế độ ngắn hạn lặp lại S3 - 40%** với tần suất khởi động/đảo chiều liên tục. Ngoài ra, việc chọn 4.0 kW đảm bảo mô men mở máy cực đại $66.8\text{ Nm}$ thừa sức thắng ma sát tĩnh khi ray dơ bẩn và đồng bộ chuẩn xác với thư viện Preset của MATLAB/Simulink."*

---

### Câu 2: Tỷ số truyền hộp giảm tốc lên tới $i = 187$. Tại sao lại lớn như vậy và nhóm chọn loại hộp giảm tốc nào?
* **Bản chất kỹ thuật:** Tốc độ di chuyển xe con rất chậm ($v = 0.12\text{ m/s}$), trong khi động cơ 4 cực quay ở tốc độ $1430\text{ rpm}$.
* **Gợi ý trả lời ngắn:**  
  > *"Vận tốc yêu cầu chỉ là $0.12\text{ m/s}$ ($7.2\text{ m/phút}$). Với bánh xe đường kính $300\text{ mm}$, tốc độ quay của bánh xe chỉ là $7.64\text{ rpm}$. Do đó tỷ số truyền bắt buộc là $i = 1430 / 7.64 \approx 187$. Nhóm chọn **hộp giảm tốc bánh răng trụ 3 cấp** (như SEW KH87 hoặc ZQ-350) có hiệu suất cao $\eta = 0.94$, bền bỉ hơn hẳn hộp trục vít (vốn có hiệu suất rất thấp và tỏa nhiệt lớn)."*

---

### Câu 3: Bản chất của điều khiển vector tựa từ thông Rotor (FOC) là gì và khác gì so với phương pháp điều khiển V/f truyền thống?
* **Bản chất kỹ thuật:** Chiếu vector không gian dòng điện lên hệ trục quay $d-q$ đồng bộ với từ thông rotor để tách rời kênh từ thông và mô men.
* **Gợi ý trả lời ngắn:**  
  > *"Điều khiển V/f giữ tỷ số điện áp/tần số không đổi, từ thông và mô men bị móc vòng phi tuyến chặt chẽ nên mô men sinh ra rất yếu ở tần số thấp ($0-3\text{ Hz}$), dễ gây tụt dốc hoặc trôi xe khi mở phanh. FOC chiếu dòng điện stator lên hệ tọa độ quay $d-q$: trục $d$ điều khiển từ thông qua $i_{sd}$, trục $q$ điều khiển mô men qua $i_{sq}$. Nhờ đó, động cơ sinh được $180-200\%$ mô men định mức ngay tại $0\text{ rpm}$, giúp quá trình nhả/đóng phanh cơ êm ái tuyệt đối mà không bị trôi xe."*

---

### Câu 4: Vì sao mạch vòng dòng điện dùng tiêu chuẩn Tối ưu độ lớn (MO) còn mạch vòng tốc độ lại bắt buộc dùng Tối ưu đối xứng (SO)?
* **Bản chất kỹ thuật:** Sự xuất hiện của khâu tích phân cơ học thuần túy ($1/s$) trong đối tượng tốc độ.
* **Gợi ý trả lời ngắn:**  
  > *"Mạch vòng dòng điện là khâu quán tính thuần túy, dùng tiêu chuẩn MO để triệt tiêu hằng số thời gian điện từ lớn nhất $T_\sigma = 4.24\text{ ms}$, cho đáp ứng dòng phẳng và nhanh nhất ($< 2\text{ ms}$) mà không vọt lố. Ngược lại, đối tượng tốc độ có sẵn khâu tích phân cơ học của chuyển động quay ($J \frac{d\omega}{dt} = M \to 1/s$). Nếu tiếp tục dùng MO sẽ tạo ra hai khâu tích phân nối tiếp gây trễ pha $-180^\circ$ dẫn đến mất ổn định. Bắt buộc phải dùng tiêu chuẩn SO để dời pha cực đại vào đúng tần số cắt, tạo biên dự trữ pha tối ưu ($\phi_m \approx 45^\circ$) giúp kháng nhiễu tải nhanh nhất."*

---

### Câu 5: Nếu dùng tiêu chuẩn Tối ưu đối xứng (SO) thì độ vọt lố lý thuyết lên tới $43\%$. Nhóm đã xử lý vấn đề này bằng cách nào?
* **Bản chất kỹ thuật:** Điểm không zero ($s = -1/T_{i\omega}$) ở tử số của hàm truyền vòng kín do khâu tích phân của bộ PI tạo ra.
* **Gợi ý trả lời ngắn:**  
  > *"Khâu tích phân trong bộ PI tạo ra một zero ở tử số hàm truyền kín gây vọt lố $43\%$. Nhóm đã mắc thêm một **bộ lọc quán tính bậc nhất đặt trước tín hiệu đặt (Reference Pre-filter)** với hằng số thời gian đúng bằng hằng số tích phân: $T_f = T_{i\omega} = 3.46\text{ ms}$. Khâu này triệt tiêu hoàn toàn điểm không zero của hệ kín, kéo độ vọt lố thực tế trên mô phỏng xuống chỉ còn **$0.009\%$** mà không làm suy giảm tốc độ kháng tải."*

---

### Câu 6: Độ giật (Jerk) là gì? Tại sao phải khống chế $\rho \le 2.0\text{ m/s}^3$ và chiều cao nâng $h = 12\text{ m}$ có liên hệ gì?
* **Bản chất kỹ thuật:** Độ giật là đạo hàm của gia tốc ($\rho = da/dt$), quyết định xung lực cơ khí và kích thích cộng hưởng con lắc móc cẩu.
* **Gợi ý trả lời ngắn:**  
  > *"Độ giật là tốc độ thay đổi gia tốc. Nếu gia tốc nhảy bậc đột ngột (độ giật vô cùng), bánh xe sẽ bị sốc tải và trượt vẹt trên ray. Đặc biệt, tải treo cáp dài $12\text{ m}$ tương đương một con lắc đơn có chu kỳ dao động riêng $T_0 = 2\pi \sqrt{L/g} \approx 6.95\text{ s}$. Bằng cách dùng quỹ đạo S-curve 7 đoạn khống chế độ giật $\rho = 1.833\text{ m/s}^3$ và thời gian tăng tốc ngắn $t_a = 0.57\text{ s} \ll T_0$, năng lượng kích thích nằm ngoài tần số cộng hưởng, giúp xe khởi động và dừng lại êm ái mà tải không bị lắc lư."*

---

### Câu 7: Cụm xả hãm gồm Chopper và điện trở $R_h = 75\,\Omega$ hoạt động khi nào? Tại sao phải chọn $R_h$ nằm giữa $R_{min}$ và $R_{max}$?
* **Bản chất kỹ thuật:** Bảo vệ quá dòng van IGBT Chopper ($R \ge R_{min}$) và đảm bảo xả hết công suất đỉnh hãm tái sinh ($R \le R_{max}$).
* **Gợi ý trả lời ngắn:**  
  > *"Khi xe con giảm tốc, động cơ làm việc như máy phát đẩy năng lượng về tụ DC-bus. Khi điện áp vượt ngưỡng $760\text{V}$, van Chopper mở xung xả điện qua $R_h$. Phải chọn $R_h \ge R_{min} = 63.3\,\Omega$ để dòng qua van không vượt quá dòng chịu đựng $12\text{ A}$ của IGBT; đồng thời phải chọn $R_h \le R_{max} = 107.1\,\Omega$ để công suất xả đủ lớn, tránh tụ DC bị quá áp $800\text{V}$ gây ngắt biến tần. Giá trị chuẩn **$75\,\Omega$** nằm gọn trong dải an toàn và đúng bằng model phụ kiện chính hãng của Siemens PM240-2."*

---

### Câu 8: Phân biệt sự khác nhau giữa Stop Category 0 và Stop Category 1 theo IEC 60204-1 trên xe con cầu trục?
* **Bản chất kỹ thuật:** Dừng không kiểm soát ngắt nguồn lập tức (Cat. 0) vs Dừng có kiểm soát giảm tốc bằng biến tần (Cat. 1).
* **Gợi ý trả lời ngắn:**  
  > *"Stop Category 0 là cắt tức thì nguồn động lực bằng mạch cứng STO và phanh cơ kẹp má ngay lập tức, dùng cho các lỗi nguy hiểm chết người hoặc khi chạm cữ cứng biên ray. Stop Category 1 là biến tần chủ động điều khiển hãm giảm tốc xe theo dốc khẩn cấp trong $1.2\text{ s}$, khi vận tốc về $0$ mới ngắt nguồn và kẹp phanh cơ. Với cầu trục chở tải $12.2\text{ tấn}$, khi ấn E-Stop bình thường bắt buộc ưu tiên dùng Stop Cat. 1 để tránh xung lực phanh cơ đột ngột làm đứt cáp treo hoặc quăng quật tải vào dầm cầu."*

---

### Câu 9: Trình bày quy trình điều khiển tuần tự phanh cơ điện từ (Brake Sequence)? Tại sao không cấp xung chạy và nhả phanh cùng một lúc?
* **Bản chất kỹ thuật:** Phanh cơ là loại thường đóng (Holding Brake) chỉ làm nhiệm vụ giữ vị trí tại $0\text{ rpm}$, không dùng để cọ xát hãm động năng.
* **Gợi ý trả lời ngắn:**  
  > *"Nếu nhả phanh trước khi động cơ có từ thông, xe con mang tải nặng sẽ bị trôi tự do; nếu cấp xung chạy khi phanh chưa nhả, má phanh sẽ bị cọ cháy. Biến tần thực hiện tuần tự: Khi có lệnh chạy, biến tần bơm dòng kích từ $i_{sd}$ trong $0.2\text{ s}$ để sinh đủ từ thông và mô men giữ, sau đó mới xuất lệnh mở phanh cơ. Khi dừng, biến tần hãm xe về tốc độ bò sát $0\text{ rpm}$, xuất lệnh đóng phanh, và tiếp tục giữ mô men điện từ thêm $0.3\text{ s}$ chờ má phanh kẹp chết trục cơ khí rồi mới khóa van IGBT."*

---

### Câu 10: Ma trận RTM và Phiếu DVP&R L0 trong hồ sơ SE mang lại giá trị gì cho dự án thiết kế này?
* **Bản chất kỹ thuật:** Tính khép kín, truy xuất nguồn gốc hai chiều giữa Yêu cầu $\leftrightarrow$ Thiết kế $\leftrightarrow$ Kiểm chứng thực nghiệm số.
* **Gợi ý trả lời ngắn:**  
  > *"RTM liên kết chặt chẽ từng yêu cầu của đề bài (SRS) với linh kiện trong BOM và giải thuật điều khiển, bảo đảm dự án không bỏ sót bất kỳ yêu cầu nào và không thiết kế dư thừa tính năng ngoài phạm vi. DVP&R L0 là phiếu nghiệm thu kỹ thuật xác nhận cả 8 bài kiểm thử CTQ (gia tốc, độ giật, vọt lố, sụt tốc, dừng khẩn, không trượt bánh) đều đạt **PASS 100%** trên mô hình mô phỏng số, cung cấp bằng chứng định lượng khách quan chứng minh hệ thống đã hoàn toàn sẵn sàng vận hành."*

---

## PHẦN 3: CHIẾN THUẬT PHẢN XẠ & BẢO VỆ DÀNH CHO SINH VIÊN

1. **Nguyên tắc "3 bước trả lời":**  
   * Bước 1: Nêu thẳng bản chất vật lý (1 câu ngắn gọn).
   * Bước 2: Nêu cơ sở kỹ thuật/công thức đã áp dụng.
   * Bước 3: Dẫn chứng số liệu thực tế đã kiểm chứng trong DVP&R L0 hoặc đồ án.
2. **Kỹ năng tương tác số liệu:**  
   * Luôn tự tin chỉ vào slide tương ứng khi nói về số liệu: Ví dụ khi nói về độ giật, chỉ vào đồ thị `dothi_mophong.png` với giá trị đỉnh $\rho = 1.833\text{ m/s}^3 \le 2.0\text{ m/s}^3$.
3. **Tuyệt đối tránh:**  
   * Không trả lời vòng vo toán học thuần túy khi thầy cô hỏi ý nghĩa thực tế.
   * Không nhầm lẫn giữa đơn vị gia tốc ($\text{m/s}^2$) và độ giật ($\text{m/s}^3$).
   * Không nhầm lẫn đặc tính phụ tải phản kháng ma sát lăn của xe con với phụ tải thế năng của cơ cấu nâng hạ hoặc phụ tải cánh dẫn của máy bơm nước.
