# 📐 BỘ TIÊU CHÍ ĐÁNH GIÁ PHƯƠNG ÁN TRUYỀN ĐỘNG THEO MA TRẬN ICE (THANG ĐIỂM 1 - 5)

> **Dự án:** Thiết Kế Hệ Truyền Động Cơ Cấu Xe Con Cầu Trục  
> **Nhóm thực hiện:** Nhóm 8.5-EMG | **GVHD:** TS. Nguyễn Duy Đỉnh  
> **Đối tượng đánh giá:** 3 Concept kiến trúc điều khiển biến tần - động cơ:
> * **Concept A:** Biến tần điều khiển vô hướng ($V/f$)
> * **Concept B:** Biến tần điều khiển Vector không cảm biến (Sensorless Vector Control - SVC)
> * **Concept C:** Biến tần điều khiển Vector tựa từ thông Rotor vòng kín có phản hồi Encoder (Closed-loop FOC)

---

## 1. TIÊU CHÍ IMPACT (HIỆU NĂNG KỸ THUẬT & ĐÁP ỨNG RÀNG BUỘC PRD)

### 🎯 Câu hỏi dẫn dắt cốt lõi:
> *Phương án này kiểm soát mô-men ở tốc độ thấp ($v = 0.12\text{ m/s}$), bám quỹ đạo chuyển động êm ái, khống chế gia tốc ($a \le 0.5\text{ m/s}^2$) và độ giật ($\rho \le 2\text{ m/s}^3$) để triệt tiêu dao động tải 12.222 tấn như thế nào?*

### 📊 Thang điểm định lượng (1 - 5 điểm):

* **5 điểm — Hoàn hảo / Vượt trội:**
  * Duy trì $100\% - 150\%$ mô-men định mức ngay từ $0\text{ Hz}$ (tốc độ bằng 0).
  * Bám sát quỹ đạo tốc độ mượt mà, triệt tiêu hoàn toàn hiện tượng sụt tốc và giật cục lúc khởi động/hãm dừng.
  * Thỏa mãn tuyệt đối các chỉ tiêu an toàn và động lực học của PRD: $a \le 0.5\text{ m/s}^2$ và $\rho \le 2\text{ m/s}^3$, loại bỏ nguy cơ kích thích dao động con lắc của khối tải 12 tấn.

* **4 điểm — Khá / Tốt:**
  * Kiểm soát mô-men khỏe và bám tốc độ tốt ở dải làm việc danh định.
  * Ở tốc độ rất thấp ($0.12\text{ m/s}$) hoặc lúc bắt đầu chuyển động, mô-men có thể bị dao động nhẹ do phụ thuộc vào biến thiên nhiệt độ làm thay đổi thông số động cơ.
  * Cơ bản đáp ứng yêu cầu PRD nhưng cần thời gian hiệu chỉnh thích nghi.

* **3 điểm — Trung bình / Chấp nhận được:**
  * Điều chỉnh được tốc độ trong dải yêu cầu, nhưng tốc độ thực tế bị trượt đáng kể theo tải trọng (khi mang tải nặng 12 tấn chạy chậm hơn rõ rệt so với lúc không tải).
  * Khi khởi động hoặc hãm dừng với tải nặng dễ xuất hiện dao động cơ khí và giật nhẹ, đòi hỏi người vận hành phải tự căn chỉnh bù trượt.

* **2 điểm — Kém / Hạn chế:**
  * Ở vùng tốc độ thấp ($0.12\text{ m/s}$, tần số điện $f \le 5\text{ Hz}$), từ thông bị suy giảm nghiêm trọng do sụt áp trên điện trở dây quấn Stator ($I \cdot R_s$).
  * Mô-men khởi động rất yếu, xe dễ bị ì hoặc giật cục khi nhấc/kéo tải nặng, vi phạm giới hạn độ giật $\rho \le 2\text{ m/s}^3$ và gây lắc tải nguy hiểm.

* **1 điểm — Không đạt / Bị loại:**
  * Hoàn toàn mất kiểm soát mô-men ở vùng tốc độ thấp; động cơ không thể khởi động mang tải hoặc bị trôi tải, rung giật dữ dội, mất an toàn nghiêm trọng theo TCVN 4244:2005.

---

## 2. TIÊU CHÍ CONFIDENCE (ĐỘ TIN CẬY KỸ THUẬT & KHẢ NĂNG LÀM CHỦ MÔN HỌC)

### 🎯 Câu hỏi dẫn dắt cốt lõi:
> *Nhóm có đủ cơ sở lý thuyết chuẩn mực của bộ môn, tài liệu đối chứng thực tế và khả năng tính toán tường minh các mạch vòng PI để tự tin mô phỏng kiểm chứng dạng sóng trên Simulink không?*

### 📊 Thang điểm định lượng (1 - 5 điểm):

* **5 điểm — Rất tự tin / Minh bạch tuyệt đối:**
  * Khớp $100\%$ khung chương trình môn học Thiết Kế TĐĐ (GS. Bùi Quốc Khánh, TS. Nguyễn Duy Đỉnh): sử dụng cấu trúc kinh điển gồm 2 mạch vòng PI dòng điện ($i_d, i_q$) và 1 mạch vòng PI tốc độ.
  * Phương pháp tính toán giải tích tường minh: tổng hợp tham số các bộ điều khiển PI chuẩn theo tiêu chuẩn Tối ưu độ lớn (Modulus Optimum) và Tối ưu đối xứng (Symmetrical Optimum).
  * Có tài liệu và đồ án kỹ thuật thực tế đối chứng trực tiếp (như case biến tần ABB ACS380 - ĐH Bách Khoa Kiev 2024); mô hình Simulink dễ dàng xây dựng và cho dạng sóng chuẩn xác.

* **4 điểm — Tự tin / Khả thi tốt:**
  * Cơ sở lý thuyết vững chắc, phương pháp đã được kiểm chứng rộng rãi trong ngành công nghiệp.
  * Mô hình toán tương đối rõ ràng; tuy nhiên khi mô phỏng trên Simulink cần phải giả định hoặc tra cứu gần đúng một số thông số nội tại của động cơ.

* **3 điểm — Trung bình / Thiếu tự tin:**
  * Lý thuyết phức tạp, đòi hỏi phải xây dựng các khâu quan sát trạng thái phi tuyến (Flux / Speed Observer, thuật toán MRAS).
  * Thuật toán ước lượng dễ gặp lỗi mất ổn định số học khi mô phỏng ở tần số thấp; nhóm chưa đủ kiến thức chuyên sâu để tự tin giải trình và làm chủ mô hình trước Hội đồng.

* **2 điểm — Không chắc chắn / Rủi ro cao:**
  * Mô hình toán phụ thuộc quá nhiều vào các thông số dễ biến động theo nhiệt độ ($R_s, R_r$), khâu ước lượng dễ bị trôi điểm làm việc khi tần số dưới $5\text{ Hz}$.
  * Dữ liệu mô hình hóa hạn chế, thiếu tài liệu đối chứng công nghiệp, mô phỏng trên Simulink khó hội tụ.

* **1 điểm — Mù mờ / Bất khả thi:**
  * Hoàn toàn không có mô hình toán tường minh hoặc thuật toán quá trừu tượng, không thể hiện thực hóa thành sơ đồ mô phỏng trên MATLAB/Simulink trong khuôn khổ môn học.

---

## 3. TIÊU CHÍ EASE (TÍNH KINH TẾ PHẦN CỨNG & KHẢ NĂNG HIỆN THỰC HÓA)

### 🎯 Câu hỏi dẫn dắt cốt lõi:
> *Chi phí phần cứng thiết bị (Biến tần, Cảm biến) có tiết kiệm và sẵn có trên thị trường không, đồng thời khối lượng xây dựng mô hình mô phỏng trên Simulink có phù hợp với thời hạn đồ án không?*

### 📊 Thang điểm định lượng (1 - 5 điểm):

* **5 điểm — Cực kỳ dễ / Rẻ nhất:**
  * Chi phí phần cứng thấp nhất: sử dụng dòng biến tần tiêu chuẩn phổ thông, không tốn chi phí mua cảm biến tốc độ Encoder và cáp truyền tín hiệu bọc kim.
  * Mô hình mô phỏng trên Simulink đơn giản nhất, thời gian hoàn thiện nhanh nhất, tốn ít công sức nhất.

* **4 điểm — Dễ / Tiết kiệm:**
  * Tiết kiệm chi phí đầu tư cảm biến phần cứng; các dòng biến tần công nghiệp tầm trung đều hỗ trợ sẵn chế độ điều khiển này.
  * Mô hình mô phỏng trên Simulink có độ phức tạp vừa phải, thời gian xây dựng và kiểm chứng hợp lý.

* **3 điểm — Khả thi / Chi phí tăng vừa phải:**
  * Chi phí phần cứng cao hơn khoảng $10\% - 15\%$ do phải đầu tư thêm Encoder công nghiệp chuyên dụng và card mở rộng nhận xung trên biến tần.
  * Khối lượng mô phỏng trên Simulink đòi hỏi dựng đủ 3 bộ điều khiển PI và khối biến đổi tọa độ Park/Clarke, nhưng các khối chuẩn trong thư viện Simulink hỗ trợ hoàn hảo nên hoàn toàn nằm trong tầm tay nhóm sinh viên.

* **2 điểm — Khó / Tốn kém:**
  * Yêu cầu phần cứng chuyên dụng đắt tiền, cấu hình tham số biến tần phức tạp, linh kiện khó tìm kiếm trên thị trường.
  * Mô hình mô phỏng đòi hỏi nhiều khối lập trình phức tạp (S-Function, MATLAB Function), tốn nhiều thời gian gỡ lỗi và có nguy cơ trễ tiến độ nộp bài.

* **1 điểm — Bất khả thi / Quá đắt đỏ:**
  * Chi phí phần cứng vượt quá ngân sách dự án công nghiệp thông thường; thuật toán vượt xa năng lực và thời lượng đồ án môn học.

---

## 4. QUY TẮC TỔNG HỢP ĐIỂM & RA QUYẾT ĐỊNH

| Phương pháp tính điểm | Công thức xác định | Thang điểm chuẩn | Ý nghĩa & Ứng dụng |
| :--- | :---: | :---: | :--- |
| **Cách 1: Điểm Tích số ICE** | $\text{ICE} = I \times C \times E$ | $\text{Max} = 5 \times 5 \times 5 = \mathbf{125}$ | **Ưu tiên chất lượng toàn diện:** Chỉ cần một tiêu chí bị điểm kém (như $I = 2.0$), tích số sẽ tụt dốc thảm hại, giúp loại bỏ dứt khoát các phương án không khả thi. |
| **Cách 2: Điểm Trung bình cộng** | $\text{Score} = \frac{I + C + E}{3}$ | $\text{Max} = \mathbf{5.00}$ | **Đối chiếu độ cân bằng:** Cung cấp góc nhìn tương quan tuyến tính giữa các phương án. |

### 🏆 Tiêu chí phân loại quyết định:
* **Hạng 1 (Lựa chọn chính thức):** Điểm tích số $\text{ICE} \ge 60/125$ và không có bất kỳ tiêu chí nào dưới $3.5$ điểm.
* **Hạng 2 (Phương án dự phòng):** Điểm tích số đạt từ $40 - 59/125$.
* **Hạng 3 (Loại bỏ):** Điểm tích số $< 40/125$ hoặc có tiêu chí $I \le 2.0$ điểm (vi phạm tiêu chuẩn kỹ thuật an toàn).
