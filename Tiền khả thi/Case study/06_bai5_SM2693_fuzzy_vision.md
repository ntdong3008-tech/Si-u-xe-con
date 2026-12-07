# 📙 BÀI BÁO 5: ĐIỀU KHIỂN BÁM QUỸ ĐẠO VÀ CHỐNG LẮC CẦU TRỤC DỰA TRÊN THỊ GIÁC MÁY TÍNH VÀ PID MỜ BIẾN THIÊN VŨ TRỤ (VUFAPID) (Sensors & Materials, 2021)

> **Tên gốc tiếng Anh:** *"Vision-based Fuzzy Proportional–Integral–Derivative Tracking Control Scheme for Gantry Crane System"*  
> **Tác giả:** Feijie Zheng, Chi-Hsin Yang, Gao Hao, Kun-Chieh Wang, Hai-Lian Hong.  
> **Đơn vị:** Khoa Cơ khí và Kỹ thuật Điện tử, Đại học Tam Minh (Sanming University), Phúc Kiến, Trung Quốc.  
> **Tạp chí công bố:** *Sensors and Materials*, Vol. 33, No. 9 (2021), trang 3333–3344. Xuất bản bởi **MYU Tokyo**, Nhật Bản (ISSN: 0914-4935, Scopus Q3/Q2).  
> **File tài liệu trong folder:** `SM2693.pdf`

---

## 🎯 1. Bối Cảnh & Vấn Đề Kỹ Thuật Bài Báo Giải Quyết

### Tình huống thực tế: Hệ cầu trục 2 bậc tự do (2-DOF Gantry Crane)
Trong thực tế vận hành cầu trục, cơ cấu làm việc không phải chỉ có một chuyển động đơn lẻ:
1. **Xe con di chuyển ngang trên ray:** Tọa độ vị trí $q_1(t)$.
2. **Cơ cấu nâng hạ cuốn/nhả dây cáp đồng thời:** Chiều dài cáp $q_2(t) = l(t)$.

Khi xe con vừa chạy vừa nâng hoặc hạ hàng, **chiều dài dây cáp $l(t)$ thay đổi liên tục theo thời gian**. Điều này làm tần số dao động riêng của con lắc:

$$\omega_0(t) = \sqrt{\frac{g}{l(t)}}$$

cũng **liên tục thay đổi theo**!

### Vấn đề của các phương pháp đo lường và điều khiển truyền thống:
* **Khó khăn về cảm biến:** Nếu dùng cảm biến cơ khí chạm vào dây cáp hoặc cảm biến góc gắn trên puly thì dây cáp rất dễ bị vặn xoắn, bám dầu mỡ nhà xưởng, rung lắc mạnh làm cảm biến mau hỏng hoặc đo sai lệch.
* **Hạn chế của bộ điều khiển PID cổ điển:** Bộ điều khiển PID với bộ thông số cố định ($K_P, K_I, K_D = \text{const}$) chỉ hoạt động tốt ở một chiều dài dây cáp nhất định. Khi dây cáp thay đổi từ $12\text{ m}$ xuống $2\text{ m}$, tần số dao động thay đổi hoàn toàn, làm hệ PID bị **vọt lố (overshoot)**, xe bị giật và tải lắc dữ dội.
* **Câu hỏi nghiên cứu của bài báo:** *Làm thế nào để đo lường vị trí và góc lắc không tiếp xúc (bằng Camera) và thiết kế bộ điều khiển có khả năng tự co giãn thông số theo thời gian thực để xe bám quỹ đạo chính xác tuyệt đối mà không có vọt lố?*

---

## ⚙️ 2. Mô Hình Toán Học & Cấu Hình Đo Lường Thị Giác (Vision System)

### 1. Hệ thống đo lường không tiếp xúc bằng Camera (Vision System):
* Một Camera công nghiệp tốc độ cao được đặt phía trước hệ thống cầu trục.
* Thuật toán xử lý ảnh sử dụng phương pháp **phát hiện biên cạnh (Edge Detection)** dựa trên 3 thông số: Độ tương phản (Contrast), Độ rộng bộ lọc (Filter width), và Độ dốc (Steepness).
* Camera theo dõi đồng thời:
  1. Vị trí xe con $q_1(t)$ trên đường ray.
  2. Chiều dài dây cáp $q_2(t) = l(t)$.
  3. Góc lắc con lắc của tải $\eta(t)$.
* **Ưu điểm vượt trội:** Hoàn toàn **không tiếp xúc**, không cần gắn dây nhợ hay cảm biến cơ khí cồng kềnh lên xe con và móc cẩu.

### 2. Mô hình động lực học hệ 2-DOF:
Bằng phương pháp Lagrange loại 2, phương trình chuyển động của hệ xe con và tải treo cáp được thiết lập:

$$\begin{cases}
(M_t + m)\ddot{q}_1 + m\ddot{q}_2 \sin\eta + 2m\dot{q}_2\dot{\eta}\cos\eta + mq_2\ddot{\eta}\cos\eta - mq_2\dot{\eta}^2\sin\eta + f_1 = F_1 \\
m\ddot{q}_1 \sin\eta + m\ddot{q}_2 - mq_2\dot{\eta}^2 - mg\cos\eta + f_2 = F_2 \\
mq_2^2\ddot{\eta} + 2mq_2\dot{q}_2\dot{\eta} + mq_2\ddot{q}_1\cos\eta + mgq_2\sin\eta + f_3 = 0
\end{cases}$$

Trong đó:
* $M_t, m$: Khối lượng xe con và khối lượng hàng hóa.
* $F_1, F_2$: Lực kéo cơ cấu xe con và lực kéo cơ cấu nâng hạ cáp.
* $f_1, f_2, f_3$: Lực cản ma sát tương ứng.

---

## 🧠 3. Giải Pháp Kỹ Thuật: Thuật Toán VUFAPID (Variable Universe Fuzzy Adaptive PID)

Để giải quyết bài toán tham số biến thiên, tác giả phát triển thuật toán **PID mờ thích nghi với miền xác định co giãn linh hoạt**:

```
[Camera & Cảm biến] ──> [Sai số e, Tốc độ sai số ec] ──> [Hệ số co giãn α(e), β(e)] 
                                                                    │
                                                                    ▼
                                                 [Bộ mờ FAPID (Tự chỉnh Kp, Ki, Kd)]
                                                                    │
                                                                    ▼
                                                 [Tín hiệu điều khiển u(t)] ──> [Động cơ & Biến tần]
```

### Cơ chế "Vũ trụ biến thiên" (Variable Universe) hoạt động thế nào?
* **Khi xe con còn ở xa đích (Sai số $e$ lớn):** Miền xác định của các biến mờ tự động **dãn rộng ra (Expansion)** $\to$ Tăng lực kéo để xe con bám theo quỹ đạo nhanh nhất có thể.
* **Khi xe con gần đến vị trí dừng (Sai số $e \to 0$):** Miền xác định tự động **co thắt lại (Contraction)** $\to$ Làm các tập mờ trở nên cực kỳ mịn màng và nhạy bén ở vùng lân cận $0 \to$ Giúp triệt tiêu hoàn toàn sai số xác lập và dập tắt dao động lắc nhỏ cuối hành trình.

Các hệ số co giãn được tính toán phi tuyến theo công thức hàm mũ:
$$\alpha(e) = 1 - 0.6 \cdot \exp\left(-0.5 \cdot e^2\right)$$

---

## 📊 4. Kết Quả Thực Nghiệm & So Sánh Định Lượng

Tác giả tiến hành thử nghiệm thực tế trên mô hình cầu trục với kịch bản: Xe con di chuyển từ $0\text{ m} \to 1.0\text{ m}$, đồng thời dây cáp được nâng rút ngắn từ $1.0\text{ m} \to 0.5\text{ m}$.

Kết quả so sánh giữa 4 phương pháp điều khiển:

| Phương pháp điều khiển | Vọt lố vị trí xe con (Overshoot) | Thời gian xác lập (Settling Time) | Góc lắc tải cực đại ($\eta_{max}$) | Dao động dư sau khi dừng |
| :--- | :---: | :---: | :---: | :---: |
| **1. PID truyền thống** | **Bị vọt lố đáng kể** ($> 8\%$) | Chậm ($> 4.5\text{ s}$) | Lớn ($\approx 7.5^\circ$) | Còn đung đưa kéo dài |
| **2. Fuzzy truyền thống** | Có vọt lố nhẹ | Trung bình ($4.0\text{ s}$) | Trung bình ($\approx 6.0^\circ$) | Giảm chậm |
| **3. Fuzzy Adaptive PID (FAPID)** | Không vọt lố | Khá nhanh ($3.5\text{ s}$) | Nhỏ ($\approx 4.8^\circ$) | Dập tắt sau vài chu kỳ |
| **4. VUFAPID (Đề xuất của bài báo)** | **HOÀN TOÀN KHÔNG VỌT LỐ (0%)** | **Nhanh nhất** ($< 2.8\text{ s}$) | **Bé nhất** ($< 3.5^\circ$) | **Dập tắt triệt để ngay khi chạm đích** |

---

## 🎓 5. Bài Học Chuyển Giao Cho Đề Bài Nhóm 8.5-EMG

Đề bài của nhóm: Xe con cầu trục $M = 12{,}222\text{ kg}$, chiều cao nâng $h = 12\text{ m}$, $v = 0.12\text{ m/s}$.

### ✅ Chuyển giao trực tiếp (Direct Transfer):
1. **Lý giải bản chất hệ 2 bậc tự do (2-DOF):** Trong đồ án của nhóm, chiều cao nâng cáp lên tới $12\text{ m}$. Bài báo này cung cấp luận cứ khoa học để nhóm phân tích tại sao khi chiều dài cáp biến thiên từ $0 \to 12\text{ m}$, chu kỳ dao động con lắc bị thay đổi, đòi hỏi hệ truyền động phải có tính thích nghi cao.
2. **Khẳng định nhược điểm của PID cổ điển:** Bằng chứng thực nghiệm của bài báo chỉ ra rằng bộ điều khiển PID thông thường luôn bị vọt lố và lắc tải nếu không có cơ chế thích nghi hoặc không có bộ tạo quỹ đạo mượt mà (S-curve).

### 💡 Tham khảo định hướng (Reference & Benchmark):
1. **Ý tưởng ứng dụng công nghệ 4.0 trong Slide Pitching (Phương án 3):** Khi trình bày về xu hướng phát triển hiện đại của cầu trục thông minh (Smart Crane), nhóm có thể tự tin trích dẫn bài báo này: *Xu hướng tương lai là tích hợp Camera thị giác công nghiệp để giám sát không tiếp xúc, kết hợp bộ điều khiển thích nghi để triệt tiêu vọt lố và góc lắc hoàn toàn.*
2. **Kế thừa cấu trúc khối mô phỏng 2-DOF trong Simulink:** Mô hình toán Lagrange 3 phương trình của bài báo có thể dùng để xây dựng khối phụ tải thực tế trong Simulink.

### ❌ Không chuyển giao trực tiếp (Non-transferable):
* **Không triển khai phần cứng Camera và VUFAPID vào phạm vi SOW:** Việc xử lý ảnh thời gian thực và lập trình thuật toán mờ co giãn đòi hỏi phần cứng nhúng cao cấp và chuyên môn sâu về thị giác máy tính, vượt quá yêu cầu phạm vi của một đồ án môn học Thiết kế Truyền động điện thông thường.
