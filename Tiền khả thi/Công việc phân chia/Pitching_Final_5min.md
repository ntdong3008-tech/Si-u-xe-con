# 🎤 KỊCH BẢN PITCHING 5 PHÚT (BẢN FINAL CHUẨN HOÁ)
**Đề tài:** Thiết Kế Hệ Truyền Động Cơ Cấu Xe Con Cầu Trục  
**Nhóm thực hiện:** Nhóm 8.5-EMG  
**Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh  
**Thời lượng:** 5 phút (6 Slide)  
**Quy chuẩn:** Hoàn toàn loại bỏ thuật ngữ "S-curve", sử dụng định nghĩa kỹ thuật chính xác: *"Quỹ đạo chuyển động có khống chế gia tốc và độ giật"*.

---

## 🧭 BẢN ĐỒ TƯ DUY 6 SLIDE (STORYLINE)

```text
Slide 1: Bài toán nhóm cần giải & Tính khả thi thực tế
   │     (PRD: 12.2 tấn, 0.12 m/s, a ≤ 0.5, ρ ≤ 2. Đối chiếu thực tế: Demag, ABUS)
   ▼
Slide 2: Vì sao hệ thống cần Motor, Hộp số, Hãm và Cảm biến?
   │     (Cầu nối vật lý: Nguồn → VFD → Motor → Hộp số → Bánh xe → Xe con)
   ▼
Slide 3: Case study giúp nhóm chọn cách đáp ứng tiêu chí như thế nào?
   │     (PRD đặt ra "đích đến", Case study cho thấy "công cụ kỹ thuật để đạt đích")
   ▼
Slide 4: Từ tiêu chí đến các phương án kiến trúc
   │     (Cố định phần cứng chung. Khác nhau duy nhất: Thuật toán điều khiển của biến tần)
   ▼
Slide 5: So sánh 3 Concept kỹ thuật & Ma trận đánh giá ICE
   │     (A: V/f | B: Vector Sensorless | C: FOC + Encoder)
   ▼
Slide 6: Quyết định chọn Concept C & Kế hoạch triển khai (SOW)
         (Sơ đồ cấu trúc điều khiển hoàn chỉnh & 4 bước thiết kế tiếp theo)
```

---

# 📑 CHI TIẾT NỘI DUNG VÀ LỜI THOẠI 6 SLIDE

---

### SLIDE 1: BÀI TOÁN & TÍNH KHẢ THI THỰC TẾ
*(Thời lượng dự kiến: ~45 giây)*

#### 🖥️ Nội dung hiển thị trên Slide
*   **Thiết kế hệ truyền động cơ cấu xe con cầu trục**
    *   Tải trọng định mức: **$12{,}222\text{ kg}$** (di chuyển ngang trên dầm)
    *   Tốc độ di chuyển tối đa: **$v = 0.12\text{ m/s}$** ($= 7.2\text{ m/phút}$)
    *   Gia tốc cực đại: **$a \le 0.5\text{ m/s}^2$**
    *   Độ giật cực đại: **$\rho \le 2\text{ m/s}^3$** (khống chế tốc độ biến thiên của gia tốc)
    *   *Ranh giới thiết kế:* Tập trung toàn bộ vào hệ truyền động xe con; không thiết kế kết cấu dầm cầu và cơ cấu nâng hạ.
*   **Đối chiếu dữ liệu công nghiệp thực tế:**
    *   Trolley 10 tấn của **Demag (Đức)**: Dải tốc độ tiêu chuẩn 2 cấp là $5\text{ m/phút}$ và $20\text{ m/phút}$.
    *   Trolley công nghiệp của **ABUS (Đức)**: Tốc độ làm việc phổ biến $5/20\text{ m/phút}$ và $10/40\text{ m/phút}$.
    *   $\to$ Tốc độ đề bài $7.2\text{ m/phút}$ nằm hoàn toàn trong vùng làm việc thực tế của ngành thiết bị nâng hạ.

*(Nguồn chân slide: Đề bài; Demag DBR Rope Hoist; ABUS Electric Drives).*

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Kính thưa thầy, nhóm 8.5-EMG nhận nhiệm vụ thiết kế hệ truyền động điện cho cơ cấu xe con cầu trục mang tải 12,222 tấn. Xe con chạy khá chậm, chỉ 0,12 mét trên giây — tương đương 7,2 mét trên phút. Thách thức kỹ thuật trọng tâm của bài toán là: **hệ thống phải khởi động và hãm dừng cực kỳ êm ái**, khống chế gia tốc $a \le 0.5\text{ m/s}^2$ và độ giật $\rho \le 2\text{ m/s}^3$ để không kích thích dao động con lắc của tải treo, bảo đảm an toàn tuyệt đối.
> 
> Nhóm cũng đã đối chiếu thực tế: các hãng cẩu trục hàng đầu thế giới như Demag hay ABUS đều chế tạo xe con phân khúc 10 tấn với dải tốc độ 5 mét hoặc 10 mét trên phút. Như vậy, con số 7,2 mét trên phút của đề bài là một điểm làm việc hoàn toàn thực tế trong công nghiệp."*

---

### SLIDE 2: VÌ SAO HỆ CẦN MOTOR, HỘP SỐ, HÃM VÀ CẢM BIẾN?
*(Thời lượng dự kiến: ~50 giây — Cầu nối số 1: Giải thích chuỗi chức năng vật lý)*

#### 🖥️ Nội dung hiển thị trên Slide
*   **Chuỗi chức năng vật lý của xe con:**
    | Chức năng vận hành | Khối kỹ thuật thực hiện |
    | :--- | :--- |
    | Tạo lực kéo chuyển động | **Motor (Động cơ điện)** |
    | Biến quay nhanh thành bánh xe quay chậm, mô-men lớn | **Hộp giảm tốc (Gearbox)** |
    | Chuyển mô-men quay thành chuyển động tịnh tiến | **Cụm bánh xe và đường ray** |
    | Điều chỉnh tốc độ mượt mà từ 0 đến định mức | **Biến tần (VFD)** |
    | Hãm dừng an toàn, tiêu tán năng lượng quán tính | **Điện trở xả hãm, Phanh cơ khí** |
    | Giới hạn hành trình và ngắt sự cố khẩn cấp | **Limit switch, Nút bấm E-stop** |
    | Giám sát và bám tốc độ chính xác | **Cảm biến (Encoder, Cảm biến dòng)** |
*   **Sơ đồ truyền lực & điều khiển khép kín:**
    $$\text{Nguồn điện 3 pha} \to \text{Biến tần} \to \text{Motor} \to \text{Hộp số} \to \text{Bánh xe} \to \text{Xe con}$$
    $$\uparrow \text{Mạch vòng điều khiển, Cảm biến phản hồi, Cơ cấu hãm, Liên khóa an toàn}$$

*(Nguồn chân slide: Giáo trình Cơ sở TĐĐ - Bùi Quốc Khánh; Tài liệu kỹ thuật Demag Crane Components).*

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Trước khi bàn về giải thuật điều khiển, nhóm phải làm rõ một câu hỏi nền tảng: **Để di chuyển khối tải hơn 12 tấn trên ray, hệ thống cần những khối kỹ thuật nào?**
> 
> Motor điện tạo ra mô-men quay. Tuy nhiên, motor công nghiệp quay rất nhanh (khoảng 1000 đến 1500 vòng/phút), trong khi bánh xe chỉ được phép quay chậm khoảng 8 đến 10 vòng/phút để đạt tốc độ 7,2 mét/phút. Vì vậy, bắt buộc phải có **Hộp giảm tốc** để vừa giảm tốc độ quay, vừa nhân mô-men lực kéo lên hàng chục lần. Bánh xe sẽ nhận mô-men này để đẩy xe con lăn trên ray.
> 
> Để tốc độ tăng giảm mượt theo ý muốn, nguồn điện cố định không thể cấp thẳng vào motor mà phải qua **Biến tần**. Khi phanh khối tải nặng, motor biến thành máy phát điện, nên bắt buộc phải có **Điện trở xả hãm và phanh cơ khí**. Cuối cùng, để xe dừng chuẩn xác từng centimet, hệ cần **Encoder phản hồi** cùng các cơ cấu bảo vệ như công tắc hành trình và nút dừng khẩn cấp. Đây là chuỗi chức năng vật lý hoàn chỉnh, không thể bỏ sót khối nào."*

---

### SLIDE 3: CASE STUDY GIÚP NHÓM CHỌN CÁCH ĐÁP ỨNG TIÊU CHÍ NHƯ THẾ NÀO?
*(Thời lượng dự kiến: ~50 giây — Rút tỉa bài học từ thực tế)*

#### 🖥️ Nội dung hiển thị trên Slide
*   **PRD & SOW xác định:** *Hệ thống bắt buộc phải đạt được những chỉ tiêu gì?*
*   **Case study thực tế chỉ ra:** *Công cụ kỹ thuật nào giúp đạt được những chỉ tiêu đó một cách tối ưu?*

| Ràng buộc từ PRD / SOW | Bài học rút ra từ Case Study & Tài liệu thực tế | Chuyển thành giải pháp kỹ thuật của nhóm |
| :--- | :--- | :--- |
| **Gia tốc $a \le 0.5\text{ m/s}^2$, Độ giật $\rho \le 2\text{ m/s}^3$** | • Case Nhật Bản (1979): Dập lắc bằng gia tốc nhảy bước (Bang-Bang) gây độ giật Jerk vô hạn $\to$ sốc cơ khí dữ dội. | Cần **bộ tạo quỹ đạo chuyển động có khống chế độ giật và gia tốc mượt mà**. |
| **Bánh xe quay chậm, kéo tải 12 tấn** | • Case Indonesia (2025): Kéo tải 10 tấn dùng hộp số bánh răng trụ 3 cấp ($i \approx 100$) + khớp nối mềm có phanh. | Chọn **hộp giảm tốc đa cấp**, không dùng motor quay trực tiếp bánh xe. |
| **Hãm an toàn quán tính lớn** | • Đồ án Kiev (KPI 2024): Động cơ phát điện ngược về DC Bus khi hãm. | Biến tần bắt buộc tích hợp **Braking Chopper + Điện trở xả hãm**. |
| **Phù hợp phạm vi môn học** | • Đồ án Kiev (KPI 2024): Ứng dụng thành công Vector FOC + 2 PI dòng, 1 PI tốc độ + Simulink. | Thuật toán điều khiển phải **thiết kế được bằng PI và mô phỏng được**. |
| **Hạn chế cảm biến phức tạp** | • Case IEEE (2024) & SM2693: Dùng Camera/Logic mờ chống lắc rất tốt nhưng quá đắt và dễ bám bụi. | Giữ giải pháp Camera/Fuzzy làm **hướng phát triển mở rộng**, không đưa vào baseline. |

*(Nguồn chân slide: Tsutomu Mita (1979); Petrus Feto (2025); Yana Shevchenko KPI (2024); IEEE DAS (2024)).*

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Sau khi tham khảo các nghiên cứu và đồ án kỹ thuật thực tế, nhóm không sao chép nguyên văn một thiết kế nào. Case study giúp nhóm tìm ra **công cụ kỹ thuật để giải quyết các yêu cầu của PRD**:
> 
> Thứ nhất, nghiên cứu của Nhật Bản tìm cách chống lắc bằng thuật toán gia tốc cực đại Bang-Bang, nhưng nó bộc lộ nhược điểm là gia tốc thay đổi quá đột ngột, tức là độ giật Jerk vô hạn gây sốc cơ khí. Vì vậy, để vừa chống lắc, vừa thỏa mãn giới hạn độ giật $\rho \le 2\text{ m/s}^3$ trong PRD, giải pháp bắt buộc là phải tích hợp **bộ tạo quỹ đạo chuyển động làm mềm gia tốc và giới hạn độ giật**.
> 
> Thứ hai, các đồ án của Indonesia và Ukraine khẳng định motor luôn phải đi kèm hộp số đa cấp và cụm điện trở xả hãm để xử lý năng lượng hãm máy phát.
> 
> Cuối cùng, đồ án của ĐH Bách Khoa Kiev chứng minh cấu trúc điều khiển Vector FOC với các mạch vòng PI là hoàn toàn khả thi để tính toán và mô phỏng kiểm chứng; còn các giải pháp dùng Camera hay Logic mờ từ các bài báo IEEE tuy rất hay nhưng quá phức tạp, nhóm giữ làm hướng phát triển sau này."*

---

### SLIDE 4: TỪ TIÊU CHÍ ĐẾN CÁC PHƯƠNG ÁN KIẾN TRÚC
*(Thời lượng dự kiến: ~45 giây — Cầu nối số 2: Định hình shortlist so sánh)*

#### 🖥️ Nội dung hiển thị trên Slide
*   **Nền tảng kỹ thuật chung cho mọi phương án:**
    $$\boxed{\text{Bộ tạo quỹ đạo (giới hạn } a, \rho\text{)}} \to \boxed{\text{Biến tần VFD}} \to \boxed{\text{Motor KĐB}} \to \boxed{\text{Hộp số 3 cấp}} \to \boxed{\text{Bánh xe}} + \text{Phanh, Limit Switch, E-Stop}$$
*   **Câu hỏi kỹ thuật còn mở:**
    > *"Biến tần sẽ điều khiển động cơ không đồng bộ theo phương pháp nào để tối ưu giữa chất lượng điều khiển và độ phức tạp?"*
*   **Sàng lọc từ bài giảng môn học:**
    *   *Điều khiển V/f (Scalar Control):* Cấu hình đơn giản nhất.
    *   *Điều khiển Vector tựa từ thông (FOC):* Điều khiển độc lập mô-men và từ thông, phù hợp cấu trúc mạch vòng PI kinh điển.
    *   *Điều khiển trực tiếp mô-men (DTC):* Tần số đóng cắt van bán dẫn thay đổi, gây đập mạch mô-men ở tốc độ thấp, khó áp dụng thiết kế PI chuẩn của môn học $\to$ Nhóm tạm không đưa vào shortlist.
*   $\to$ **3 Concept kiến trúc được đưa vào so sánh:**
    *   **Concept A:** KĐB + Biến tần V/f (Điều khiển vô hướng vòng hở)
    *   **Concept B:** KĐB + Vector Sensorless (Điều khiển vector không cảm biến)
    *   **Concept C:** KĐB + FOC + Encoder (Điều khiển vector vòng kín có phản hồi tốc độ)

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Sau khi đã cố định nền tảng phần cứng chung gồm Motor, Hộp số, Phanh, Bộ tạo quỹ đạo mượt mà và các liên khóa an toàn, câu hỏi kỹ thuật duy nhất còn lại là: **Biến tần sẽ điều khiển động cơ theo phương pháp nào?**
> 
> Trong bài giảng, thầy có giới thiệu 3 phương pháp chính: V/f, FOC và DTC. Nhóm tiến hành sàng lọc: DTC là một phương pháp rất tốt nhưng nhược điểm của nó là đập mạch mô-men ở vùng tốc độ thấp do tần số đóng cắt không cố định, khó áp dụng cấu trúc PI chuẩn của môn học.
> 
> Do đó, nhóm rút gọn thành **3 Concept kiến trúc** để đặt lên bàn cân so sánh:
> * Concept A: Dùng luật V/f đơn giản.
> * Concept B: Dùng Vector Sensorless — ước lượng tốc độ không cần cảm biến.
> * Concept C: Dùng Vector FOC vòng kín kết hợp Encoder đo tốc độ trực tiếp."*

---

### SLIDE 5: SO SÁNH BA CONCEPT VÀ MA TRẬN ĐÁNH GIÁ ICE
*(Thời lượng dự kiến: ~55 giây — Đánh giá định lượng & đối chiếu)*

#### 🖥️ Nội dung hiển thị trên Slide
*   **Bảng so sánh kỹ thuật & Chấm điểm ICE cải tiến:**
    *   *I (Impact - Hiệu quả):* Khả năng chuyển động êm, kiểm soát mô-men ở tốc độ thấp ($0.12\text{ m/s}$), đạt chỉ tiêu PRD.
    *   *C (Confidence - Độ khả thi):* Mức độ làm chủ lý thuyết, thiết kế tường minh bằng PI, mô phỏng được trên Simulink.
    *   *E (Economy - Tính kinh tế):* Chi phí thiết bị, độ bền công nghiệp, tính sẵn có linh kiện.

| Tiêu chí | Concept A: Biến tần V/f | Concept B: Vector Sensorless | Concept C: FOC + Encoder |
| :--- | :---: | :---: | :---: |
| **Phương thức điều khiển** | Điều khiển vô hướng $V/f$ | Vector ước lượng từ thông | Vector tựa từ thông rotor (FOC) |
| **Phản hồi tốc độ** | Không đo trực tiếp | Ước lượng qua mô hình toán | **Đo trực tiếp bằng Encoder** |
| **Kiểm soát mô-men ở $0.12\text{ m/s}$** | Hạn chế (dễ trượt/ì lúc khởi động) | Khá (nhạy cảm khi motor nóng) | **Rất tốt (mô-men khỏe ngay từ 0 Hz)** |
| **Phù hợp thiết kế PI trong môn học** | Thấp | Trung bình | **Rất cao (chuẩn 2 PI dòng, 1 PI tốc độ)** |
| **Khả năng mô phỏng Simulink** | Đơn giản | Phức tạp khâu quan sát | **Tường minh, có case kiểm chứng** |
| **Chi phí phần cứng** | Thấp nhất | Trung bình | Cao hơn (thêm Encoder & cáp bọc kim) |
| **Điểm Impact (I)** | **4.0 / 10** | **7.5 / 10** | **9.0 / 10** |
| **Điểm Confidence (C)** | **7.0 / 10** | **6.5 / 10** | **9.0 / 10** |
| **Điểm Economy (E)** | **9.5 / 10** | **8.5 / 10** | **7.5 / 10** |
| **TỔNG ĐIỂM ICE ($I \times C \times E$)** | **266 điểm (Hạng 3)** | **414 điểm (Hạng 2)** | 🏆 **607.5 ĐIỂM (HẠNG 1 - CHỌN)** |

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Nhóm đặt 3 concept lên ma trận đánh giá ICE:
> 
> * **Concept A (V/f):** Điểm kinh tế cao nhất vì giá rẻ. Tuy nhiên, nhược điểm lớn nhất là ở tốc độ rất chậm ($0.12\text{ m/s}$), từ thông bị suy giảm khiến lực kéo rất yếu, xe dễ bị ì hoặc giật cục khi bắt đầu kéo tải 12 tấn, không đảm bảo yêu cầu của PRD (Impact chỉ đạt 4.0).
> * **Concept B (Vector Sensorless):** Khắc phục được lực kéo và không tốn tiền mua Encoder. Nhưng vì là 'ước lượng tốc độ qua dòng và áp', khi động cơ làm việc liên tục bị nóng lên làm điện trở thay đổi, thuật toán ước lượng sẽ bị sai lệch ở tốc độ thấp. Hơn nữa, khâu quan sát trạng thái rất phức tạp để nhóm tự tin mô phỏng chuẩn xác (Confidence đạt 6.5).
> * **Concept C (FOC + Encoder):** Dù chi phí phần cứng cao hơn một chút vì có thêm Encoder (Economy đạt 7.5), nhưng đổi lại đạt điểm gần như tuyệt đối ở Hiệu năng kỹ thuật (Impact 9.0) và Tính khả thi (Confidence 9.0). Encoder đo chính xác từng góc quay; FOC giúp giữ mô-men ổn định $100\%$ ngay từ 0 Hz. Quan trọng nhất, Concept C hoàn toàn khớp với mục tiêu đào tạo của môn học: cho phép nhóm tính toán tường minh 2 mạch vòng PI dòng điện, 1 mạch vòng PI tốc độ và mô phỏng kiểm chứng dạng sóng trên Simulink."*

---

### SLIDE 6: QUYẾT ĐỊNH KIẾN TRÚC & KẾ HOẠCH TRIỂN KHAI (SOW)
*(Thời lượng dự kiến: ~50 giây — Chốt phương án & Cam kết hành động)*

#### 🖥️ Nội dung hiển thị trên Slide
*   🏆 **QUYẾT ĐỊNH CHỌN: CONCEPT C (KĐB + BIẾN TẦN FOC + ENCODER)**
    *   *Căn cứ:* Đạt điểm ICE cao nhất ($607.5$ điểm), đáp ứng toàn diện yêu cầu chuyển động êm ái, bám sát cấu trúc đào tạo môn học và khả thi kiểm chứng bằng mô phỏng.
*   **Sơ đồ cấu trúc điều khiển hoàn chỉnh của hệ thống:**
    $$\boxed{\text{Bộ tạo quỹ đạo } (a, \rho)} \xrightarrow{\omega^*} \boxed{\text{PI Tốc độ}} \xrightarrow{i_q^*} \boxed{\text{PI Dòng } i_q} \xrightarrow{u_q} \boxed{\text{Park/Clarke & PWM}} \to \boxed{\text{Biến tần VFD}} \to \boxed{\text{Motor KĐB}} \to \boxed{\text{Hộp số}} \to \boxed{\text{Bánh xe}}$$
    $$\uparrow \text{Encoder phản hồi } \omega \qquad \uparrow \text{Cảm biến dòng phản hồi } i_a, i_b$$
*   **Kế hoạch triển khai kỹ thuật tiếp theo (SOW chi tiết 4 giai đoạn):**
    1.  *Giai đoạn 1:* Tính toán lực cản chuyển động, quy đổi mô-men quán tính toàn hệ thống về trục motor và lập biểu đồ phụ tải theo chu kỳ S3.
    2.  *Giai đoạn 2:* Tính chọn công suất Motor, Biến tần, Hộp số, Cụm điện trở xả hãm và Encoder.
    3.  *Giai đoạn 3:* Thiết kế tham số các bộ điều khiển PI dòng điện và PI tốc độ theo tiêu chuẩn Tối ưu Module và Tối ưu Đối xứng; thiết kế mạch logic liên khóa an toàn (Limit switch, E-stop).
    4.  *Giai đoạn 4:* Xây dựng mô hình toán trên MATLAB/Simulink, chạy mô phỏng kiểm chứng bám tốc độ, dòng điện, mô-men, gia tốc ($a \le 0.5\text{ m/s}^2$) và độ giật ($\rho \le 2\text{ m/s}^3$).

#### 🗣️ Lời trình bày (Speaker Notes)
> *"Dựa trên ma trận đánh giá ICE, nhóm chính thức **lựa chọn Concept C: Động cơ không đồng bộ ba pha, Biến tần điều khiển Vector FOC và Encoder phản hồi tốc độ**.
> 
> Nhóm không chọn FOC theo cảm tính, mà vì nó là phương án tối ưu nhất giải quyết trọn vẹn bài toán: vừa đảm bảo xe con mang tải 12 tấn chuyển động êm ái không rung giật, vừa có cơ sở toán học tường minh để nhóm thiết kế các bộ điều khiển PI và mô phỏng trên Simulink.
> 
> Sau buổi Pitching hôm nay, khi kiến trúc đã được chốt, nhóm sẽ bước ngay vào kế hoạch triển khai kỹ thuật chi tiết: Tính lực cản và quán tính để chọn công suất motor và biến tần; tính thông số các bộ điều khiển PI; và cuối cùng là chạy mô phỏng trên Simulink để nghiệm thu các chỉ tiêu $a \le 0.5\text{ m/s}^2$ và $\rho \le 2\text{ m/s}^3$.
> 
> Trên đây là toàn bộ báo cáo ý tưởng thiết kế của nhóm 8.5-EMG. Chúng em xin trân trọng cảm ơn thầy và sẵn sàng lắng nghe ý kiến đóng góp ạ!"*

---

# 🛡️ PHẦN 3: CẨM NANG BẢO VỆ PHẢN BIỆN (Q&A DEFENSE)

### ❓ Câu 1: "Bài báo Nhật có dùng S-curve đâu mà các em lại đề xuất làm mềm gia tốc?"
*   👉 **Trả lời:** *"Thưa thầy, bài báo của GS. Mita năm 1979 sử dụng thuật toán Bang-Bang để dập dao động tải trong thời gian ngắn nhất. Tuy nhiên, chính nghiên cứu của họ đã làm bộc lộ nhược điểm thực tế: gia tốc đổi dấu đột ngột khiến độ giật Jerk tiến tới vô hạn, gây va đập cơ khí rất mạnh. Do đó, để vừa đạt được mục tiêu chống lắc của bài báo Nhật, vừa thỏa mãn giới hạn độ giật $\rho \le 2\text{ m/s}^3$ trong PRD của thầy, nhóm bắt buộc phải sử dụng bộ tạo quỹ đạo chuyển động có khống chế độ giật và gia tốc mượt mà."*

### ❓ Câu 2: "Ghép phương án tốt của bài A với phương án tốt của bài B chắc gì đã thành một hệ thống tốt?"
*   👉 **Trả lời:** *"Thưa thầy, câu hỏi của thầy rất xác đáng. Nhóm không ghép cơ học các khối rời rạc, mà tích hợp theo **nguyên lý phân tầng tần số đáp ứng (Frequency Separation)**:
    1. Bộ tạo quỹ đạo chuyển động làm việc ở tầng ngoài cùng với tần số thấp ($\sim 0.5 - 1\text{ Hz}$) để phát lệnh mượt mà.
    2. Bộ điều khiển FOC làm việc ở tầng trong: Mạch vòng dòng điện phản ứng cực nhanh ($\sim 100\text{ Hz}$), mạch vòng tốc độ phản ứng ở tần số trung bình ($\sim 10\text{ Hz}$) để bám sát lệnh mà không bị quá tải.
    3. Chuỗi tích hợp: `Quỹ đạo khống chế gia tốc $\to$ FOC (2 PI dòng, 1 PI tốc độ) $\to$ Biến tần $\to$ Hộp số 3 cấp` đã được chứng minh và mô phỏng thành công trong **Đồ án tốt nghiệp của ĐH Bách Khoa Kiev (Shevchenko 2024)**, khẳng định hệ thống hoàn toàn tương thích và ổn định tuyệt đối."*

### ❓ Câu 3: "Tại sao vận tốc 0.12 m/s lại là thực tế trong công nghiệp?"
*   👉 **Trả lời:** *"Thưa thầy, theo tài liệu của Demag và ABUS, xe con phân khúc 10 tấn có dải tốc độ làm việc tiêu chuẩn từ 5 đến 20 mét/phút (tương đương 0.08 đến 0.33 m/s). Vận tốc 0.12 m/s của đề bài tương đương 7.2 mét/phút, nằm ngay trong dải vận hành của cấp tốc độ chậm của thiết bị nâng hạ công nghiệp."*

### ❓ Câu 4: "Tại sao đã có Biến tần chỉnh được tốc độ rồi mà vẫn cần Hộp giảm tốc?"
*   👉 **Trả lời:** *"Thưa thầy, biến tần chỉ có thể điều chỉnh tần số để motor quay chậm lại, nhưng **không thể tự nhân mô-men lực kéo lên hàng chục lần** như hộp số. Để kéo tải 12 tấn ở tốc độ 8 vòng/phút nếu nối trục trực tiếp (Direct-drive), ta sẽ cần một động cơ khổng lồ nặng hàng tấn và chi phí cực đắt. Hộp giảm tốc 3 cấp (tỷ số truyền $\sim 100$) cho phép sử dụng động cơ công nghiệp tiêu chuẩn nhỏ gọn, quay ở vùng làm việc tối ưu 1000 vòng/phút mà bánh xe vẫn sinh ra lực kéo hàng chục kilonewton."*
