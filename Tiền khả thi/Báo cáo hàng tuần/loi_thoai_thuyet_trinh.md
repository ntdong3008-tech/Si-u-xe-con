# 🎤 Lời Thoại Thuyết Trình — Nhóm 8.5-EMG
**Đề tài:** Thiết Kế Hệ Truyền Động Cơ Cấu Xe Con Cầu Trục  
**Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh  
**Tổng số slide:** 24 | **Thời lượng ước tính:** 20–25 phút

> [!TIP] Cách dùng tài liệu này
> Mỗi **[SLIDE X]** là một cue chuyển slide. Phần lời thoại trong ngoặc kép là nội dung đề xuất nói — bạn có thể nói theo ý của mình, miễn giữ đúng **ý nghĩa kỹ thuật** và **mạch logic**.

---

## PHẦN MỞ ĐẦU

### [SLIDE 1 — TRANG BÌA]
> *~30 giây — thở đều, nói chậm rõ*

"Kính chào thầy và các bạn. Chúng em là **Nhóm 8.5-EMG**, gồm 6 thành viên: Nguyễn Bá Hưng, Đặng Nguyên Bình, Trần Đỗ Khải, Phạm Văn Hưng, Nguyễn Hải Trung và Nghiêm Trọng Đông.

Hôm nay chúng em xin trình bày báo cáo tiến độ với chủ đề: **Thiết kế hệ truyền động điện cho cơ cấu di chuyển xe con cầu trục**, dưới sự hướng dẫn của thầy TS. Nguyễn Duy Đỉnh."

---

### [SLIDE 2 — NỘI DUNG CHÍNH]
> *~45 giây — đây là bản đồ toàn bài, nói rõ để người nghe định hướng*

"Báo cáo hôm nay được cấu trúc theo **4 phần** với sợi dây logic chạy xuyên suốt:

- **Phần 1 — PRD:** Xác định bài toán và các yêu cầu kỹ thuật.
- **Phần 2 — Case Study:** Học từ các thiết kế thực tế để trả lời những điều PRD chưa có đáp án.
- **Phần 3 — Nguyên lý công nghệ:** Phân tích bản chất vật lý và quy đổi thành yêu cầu cho hệ truyền động điện.
- **Phần 4 — SOW:** Kế hoạch triển khai chi tiết.

Chúng em bắt đầu với Phần 1."

---

## PHẦN 1 — TÀI LIỆU YÊU CẦU SẢN PHẨM (PRD)

### [SLIDE 3 — Tổng quan cầu trục]
> *~1 phút*

"Trước khi vào yêu cầu cụ thể, nhóm dành một slide để đặt bối cảnh.

**Cầu trục** là thiết bị nâng hạ phổ biến trong nhà xưởng và kho bãi. Nguyên lý hoạt động gồm hai chiều: Cơ cấu nâng hạ tải theo phương đứng qua palang, còn **xe con** — bộ phận trọng tâm nhóm thiết kế — di chuyển ngang trên ray gắn trên dầm chính để đặt tải đúng vị trí.

Hình 1 bên phải là minh họa hai loại: dầm đơn ở trên và dầm đôi ở dưới. Đề bài của nhóm thuộc loại dầm đôi chịu tải nặng."

---

### [SLIDE 4 — Cấu tạo xe con]
> *~45 giây*

"Đây là cấu tạo chi tiết bên trong một cụm xe con điển hình, gồm 5 thành phần chính:
- **Khung xe con** chịu lực kết cấu,
- **Động cơ nâng hạ**,
- **Hộp giảm tốc và phanh điện từ** hãm an toàn khi dừng,
- **Bánh xe di chuyển** lăn trên ray,
- và **Trục truyền động** nối hộp giảm tốc với bánh xe.

Cụm xe con này chính là đối tượng thiết kế hệ truyền động điện của nhóm."

---

### [SLIDE 5 — Các loại xe con]
> *~30 giây*

"Trên thị trường có hai dạng phổ biến:
- **Xe con một móc** — dùng trong sản xuất thông thường,
- **Xe con hai móc** — khi tải cần phân phối đều hoặc có hình dạng đặc biệt như cuộn thép.

Với đề bài tải nặng 12 tấn của nhóm, xe con một móc là phù hợp."

---

### [SLIDE 6 — Thực trạng & Mục tiêu]
> *~1.5 phút — đây là slide giải thích "tại sao bài toán này quan trọng"*

"Vì sao bài toán này cần thiết?

**Thực trạng:** Nhiều cầu trục công nghiệp hiện tại dùng hệ điều khiển cũ, khiến hàng hóa dao động lắc lư khi xe con tăng hoặc giảm tốc đột ngột. Điều này không chỉ giảm năng suất mà còn gây nguy cơ tai nạn.

Hình 5 bên phải là dữ liệu thống kê số ca tử vong do tai nạn cầu trục hàng năm tại Mỹ — con số vẫn ở mức đáng lo ngại, cho thấy đây không phải vấn đề học thuật đơn thuần.

**Mục tiêu:** Thiết kế hệ truyền động điện hiện đại — xe con chuyển động mượt mà, kiểm soát được lắc tải, và an toàn tuyệt đối cho người vận hành."

---

### [SLIDE 7 — Kịch bản vận hành & An toàn]
> *~1.5 phút*

"Từ mục tiêu đó, nhóm xác định **hai nhóm yêu cầu chức năng**:

**Nhóm 1 — Kịch bản vận hành** theo 3 giai đoạn:
- Khởi động & Tăng tốc mượt mà, không giật cục,
- Chạy ổn định duy trì tốc độ định mức khi đầy tải,
- Giảm tốc & Dừng có kiểm soát, đúng vị trí.

**Nhóm 2 — Tính năng an toàn** theo 3 lớp:
- Phát hiện tự động quá dòng và quá tải,
- Giới hạn hành trình bằng cảm biến,
- Nút E-Stop kích hoạt trạng thái an toàn ngay lập tức.

Các kịch bản và tính năng này sẽ trở thành **tiêu chí nghiệm thu** ở Phần 4."

---

### [SLIDE 8 — Hình ảnh minh họa]
> *~20 giây — slide ảnh, nói ngắn*

"Đây là hình ảnh thực tế một hệ thống xe con cầu trục đang hoạt động trong nhà máy. Bạn có thể thấy rõ cụm bánh xe trên ray và bộ phận nâng hạ bên dưới."

---

### [SLIDE 9 — Thông số kỹ thuật PRD]
> *~2 phút — slide quan trọng nhất trong PRD, nói chậm và rõ từng con số*

"Đây là phần trọng tâm nhất của PRD — **sáu thông số kỹ thuật** ràng buộc toàn bộ thiết kế:

| Thông số | Giá trị |
|---|---|
| Tải trọng định mức | M = **12.222 kg** — hơn 12 tấn |
| Bộ phận mang tải | m = **222 kg** |
| Chiều cao nâng | h = **12 m** |
| Vận tốc di chuyển | v = **0,12 m/s** |
| Gia tốc cực đại | a ≤ **0,5 m/s²** |
| Độ giật cực đại (Jerk) | ρ ≤ **2 m/s³** |

Về **nghiệm thu**: Động cơ và biến tần không được quá tải trong suốt chu kỳ, và dạng sóng Simulink phải bám sát cấu hình tốc độ đặt.

Và ngay tại đây, ba câu hỏi chưa có lời giải từ PRD xuất hiện: *Cấu hình thực tế dùng động cơ gì? Tại sao phải giới hạn gia tốc và Jerk? Tải động ảnh hưởng thế nào đến việc chọn thiết bị?* Chính ba câu hỏi này dẫn nhóm đến **Phần 2 — Case Study**."

---

## PHẦN 2 — PHÂN TÍCH CASE STUDY

### [SLIDE 10 — Phương pháp luận & 3 CQ]
> *~2 phút — slide quan trọng nhất trong phần Case Study*

"Phần 2 bắt đầu bằng một điều quan trọng về **phương pháp**.

Nhóm không dùng Case Study để sao chép thông số. Nhóm dùng Case Study như một công cụ nghiên cứu thực chứng — học từ cách người khác giải bài toán tương tự, rồi rút ra bài học để đưa ra quyết định thiết kế của chính mình.

Từ 6 thông số PRD, nhóm đặt ra **3 câu hỏi nghiên cứu**:

- **CQ1 — Cấu hình:** Với xe con 10–15 tấn, thực tế người ta bố trí chuỗi truyền động thế nào?
- **CQ2 — Động học:** Tăng giảm tốc ảnh hưởng thế nào đến lắc tải? Có phương pháp tạo quỹ đạo nào đã được nghiên cứu?
- **CQ3 — Tải làm việc:** Tải động và điều kiện làm việc được đưa vào bài toán chọn truyền động như thế nào?

Mỗi case study sẽ trả lời một câu hỏi cụ thể."

---

### [SLIDE 11 — Case 1: Nhật Bản 1979]
> *~1.5 phút*

"**Case Study 1 giải đáp CQ2** — câu hỏi về động học và lắc tải.

Đây là bài báo của Mita & Kanai, Đại học Chiba, Nhật Bản, năm 1979.

Bài toán: Làm thế nào để xe con di chuyển hàng hóa nhanh nhất có thể, nhưng khi đến đích, tải không còn dao động.

Tác giả mô hình hóa xe con và tải như một hệ **con lắc đơn**, sau đó dùng **nguyên lý cực tiểu Pontryagin** để tìm nghiệm tối ưu — là quy luật gia tốc dạng **Bang-Bang**: luôn tăng tốc hoặc giảm tốc ở mức tối đa, không có vùng trung gian."

---

### [SLIDE 12 — Case 1: Kết quả & Bài học]
> *~1.5 phút — nhấn mạnh: "phát hiện vấn đề" chứ không phải "chứng minh S-curve"*

"Kết quả thực nghiệm: Góc lắc tải khi dừng nhỏ hơn **±0,2°** — gần như triệt tiêu hoàn toàn.

Nhưng **bài học quan trọng nhất** nằm ở **giới hạn** của Bang-Bang: Gia tốc thay đổi đột ngột — Jerk vô hạn — gây va đập cơ khí, hệ truyền động thực tế khó đáp ứng lý tưởng.

Vì vậy, Case 1 không chứng minh nhóm nên dùng S-curve. Đúng hơn, nó **phát hiện ra vấn đề** và đặt ra câu hỏi: *Liệu có biên dạng chuyển động mượt hơn, giới hạn Jerk, vừa chống lắc tải vừa bảo vệ cơ khí?*

S-curve là câu trả lời cho câu hỏi đó — nhưng Case 1 là nguồn gốc của câu hỏi."

---

### [SLIDE 13 — Case 2: Indonesia 2025 — Hình ảnh bánh răng]
> *~1 phút*

"**Case Study 2 giải đáp CQ1** — câu hỏi về cấu hình thực tế.

Đây là bài báo của Feto và cộng sự từ ITNY, Indonesia, năm 2025 — một **Design Case**, tức bài tính toán thiết kế từng chi tiết cơ khí cho xe con cầu trục 10 tấn, nhịp 20 mét.

Hình 8 là bản vẽ kiểm nghiệm hệ bánh răng 3 cấp trong hộp giảm tốc của họ."

---

### [SLIDE 14 — Case 2: Cấu hình & Bài học]
> *~2 phút — nhấn mạnh nguyên tắc "không sao chép"*

"Cấu hình thiết kế của họ: Động cơ 30 kW, 970 rpm → Khớp nối → Hộp giảm tốc 3 cấp → Trục → Bánh xe, ra tốc độ 9,55 rpm. Tỷ số truyền tổng ~101,6 chia 3 cấp.

**Bài học nhóm rút ra:**
- ✅ *Tiếp thu:* Khung phương pháp tính — từ tải trọng → áp lực bánh xe → tỷ số truyền → công suất trục động cơ.
- ✅ *Tham khảo:* Cấu hình hộp giảm tốc 3 cấp là giải pháp điển hình để đạt tỷ số truyền lớn.
- ❌ *Không sao chép:* Con số 30 kW — vì vận tốc đề bài nhóm (0,12 m/s) chậm hơn case này (0,25 m/s) hơn gấp đôi. Nhóm phải tính toán độc lập."

---

## PHẦN 3 — MÔ TẢ NGUYÊN LÝ CÔNG NGHỆ

### [SLIDE 15 — Cấu tạo & Chu kỳ làm việc]
> *~2 phút — slide chuyển tiếp từ "học từ case" sang "phân tích bài toán của mình"*

"Phần 3 là bước chuyển hóa — từ bài học Case Study sang yêu cầu cụ thể cho hệ truyền động điện. Theo hướng dẫn của thầy: *mục đích của phần này là phân tích yêu cầu công nghệ để đặt ra yêu cầu cho hệ truyền động*.

**Chuỗi động học:** Động cơ → Khớp nối kèm phanh → Hộp giảm tốc → Trục → Bánh xe lăn trên ray.

**Điểm đặc thù quan trọng nhất — nhìn Hình 3.1 bên phải:** Bên dưới xe con là tải 12.444 kg treo bằng cáp dài tới 12 mét — cả hệ tạo thành một **con lắc vật lý biến thiên chiều dài**. Đây là lý do Jerk phải được kiểm soát chặt chẽ.

**Chu kỳ công nghệ** hoạt động ở chế độ S3/S4 ngắn hạn lặp lại: tăng tốc có tải → chạy ổn định → hãm dừng chính xác → hạ tải → chạy không tải quay về → lặp lại."

---

### [SLIDE 16 — Các đại lượng cần điều khiển]
> *~2 phút*

"Từ cấu tạo và chu kỳ đó, nhóm xác định **4 đại lượng công nghệ** mà hệ truyền động phải điều khiển:

**1 — Tốc độ v:** 0,12 m/s định mức; dải xuống tới ~1–2 cm/s để định vị chính xác khi đặt hàng.

**2 — Gia tốc a và Jerk ρ:** Ràng buộc cứng từ PRD, xác nhận bởi Case 1. Nhìn Hình 3.2 — đồ thị S-curve 7 pha: Vận tốc v(t) chữ S mượt mà, Gia tốc a(t) tăng giảm dần từ từ, Jerk ρ(t) khống chế trong biên độ. Đây là biên dạng nhóm sẽ lập trình cho biến tần.

**3 — Vị trí s:** Dừng đúng tọa độ công nghệ, tích hợp công tắc hành trình an toàn.

**4 — Lực kéo và mô-men:** Thắng lực cản tĩnh và mô-men quán tính gia tốc của hệ 16 tấn."

---

### [SLIDE 17 — Yêu cầu cho hệ truyền động điện]
> *~2 phút — slide kết luận công nghệ*

"Từ 4 đại lượng đó, nhóm quy đổi thành yêu cầu kỹ thuật cụ thể.

**Bản chất phụ tải:** Ma sát phản kháng — mô-men cản không đổi dấu khi đảo chiều, kết hợp mô-men quán tính rất lớn khi gia tốc 16 tấn. Chế độ S3/S4, hệ số tiếp điện 25–40%.

**Điểm kỹ thuật quan trọng nhất — nhìn Hình 3.3:** Hệ phải làm việc ở **cả 4 góc phần tư**:
- Góc I & III: chế độ động cơ khi tăng tốc tiến và lùi,
- Góc II & IV: chế độ **hãm máy phát** khi giảm tốc mang tải lớn — động cơ biến thành máy phát, trả năng lượng về DC Bus.

Nếu không có **Braking Chopper và Điện trở xả**, DC Bus sẽ quá áp và hỏng thiết bị.

**Cấu hình đề xuất:** Động cơ KĐB 3 pha rotor lồng sóc chuyên dụng máy trục + Biến tần VFD điều khiển vector bám quỹ đạo S-curve."

---

## PHẦN 4 — PHẠM VI CÔNG VIỆC TRIỂN KHAI (SOW)

### [SLIDE 18 — Mục tiêu & Ranh giới]
> *~1.5 phút*

"Phần 4 là bản cam kết của nhóm.

**Mục tiêu:** Thiết kế hệ truyền động điện biến tần — động cơ xoay chiều đáp ứng đầy đủ yêu cầu từ PRD.

**Trong phạm vi:** Tính chọn động cơ, biến tần, hộp giảm tốc, thiết bị đóng cắt, điện trở hãm; thiết kế cấu trúc FOC với hai mạch vòng PI; tính chọn Encoder và cảm biến dòng.

**Ngoài phạm vi:** Cơ cấu nâng hạ, cơ cấu di chuyển cầu, kết cấu cơ khí dầm cầu — những mảng chuyên biệt khác."

---

### [SLIDE 19 — Khối lượng công việc chi tiết]
> *~1.5 phút*

"Công việc chia thành **4 giai đoạn** tuần tự:

1. **Phân tích Động lực học:** Tính lực cản, quy đổi về trục động cơ, lập đồ thị phụ tải — nền tảng số liệu cho mọi bước sau.
2. **Tính chọn Thiết bị Phần lực:** Động cơ, biến tần, thiết bị đóng cắt, kiểm nghiệm quá tải.
3. **Thiết kế Cấu trúc Điều khiển:** Cấu trúc FOC, cảm biến phản hồi, logic liên khóa an toàn.
4. **Mô phỏng Kiểm nghiệm:** Xác định tham số mô hình, mô phỏng trên MATLAB/Simulink."

---

### [SLIDE 20 — Sản phẩm bàn giao]
> *~1 phút*

"Kết thúc dự án, nhóm bàn giao **4 sản phẩm**:
1. Bản thuyết minh tính toán,
2. File tính toán kiểm nghiệm,
3. Hồ sơ Bản vẽ Kỹ thuật,
4. Danh mục Thiết bị & Vật tư đầy đủ mã hiệu và thông số."

---

### [SLIDE 21 — Giới hạn & Loại trừ]
> *~45 giây*

"Nhóm cam kết rõ ràng những gì nằm ngoài phạm vi:
- Không tính toán chi tiết cơ khí bánh xe, dầm cầu, cáp thép,
- Không tính toán cơ cấu nâng hạ hoặc di chuyển cầu,
- Không lập trình mã PLC/HMI thực tế,
- Không lập biểu mẫu dự toán chi phí thương mại.

Việc xác định rõ ranh giới giúp nhóm tập trung nguồn lực đúng chỗ."

---

### [SLIDE 22 — Tiêu chí nghiệm thu]
> *~1 phút*

"Cuối cùng, **4 tiêu chí nghiệm thu** rõ ràng:

1. ✅ Thỏa mãn công suất & mô-men trong suốt chu kỳ.
2. ✅ Biến tần không quá tải, cụm hãm hoạt động đúng.
3. ✅ Simulink xác nhận gia tốc và Jerk không vượt giới hạn PRD.
4. ✅ Hồ sơ bàn giao đầy đủ và rõ ràng."

---

## KẾT THÚC

### [SLIDE 23 — Tài liệu tham khảo]
> *~30 giây*

"Danh mục tài liệu tham khảo. Ba bài báo khoa học chính cho Case Study: Mita & Kanai (1979), Feto et al. (2025), Doğan (2023). Ngoài ra còn có giáo trình và bài giảng của thầy làm nền tảng lý thuyết."

---

### [SLIDE 24 — THANK YOU]
> *~15 giây*

"Đó là toàn bộ nội dung báo cáo của Nhóm 8.5-EMG. Chúng em xin trân trọng cảm ơn thầy và sẵn sàng trả lời bất kỳ câu hỏi nào."

---

## 📊 Bảng phân bổ thời gian ước tính

| Phần | Slide | Thời lượng |
|------|-------|------------|
| Mở đầu | 1–2 | ~1.5 phút |
| Phần 1 — PRD | 3–9 | ~7.5 phút |
| Phần 2 — Case Study | 10–14 | ~8 phút |
| Phần 3 — Nguyên lý CN | 15–17 | ~6 phút |
| Phần 4 — SOW | 18–22 | ~5 phút |
| Kết thúc | 23–24 | ~1 phút |
| **Tổng** | **24 slides** | **~20–25 phút** |

> [!NOTE] Mẹo khi bị hỏi sâu
> Nếu thầy hỏi về một con số cụ thể trong PRD, luôn trả lời theo cấu trúc:  
> **"Con số này đến từ... / Ý nghĩa của nó là... / Nó ảnh hưởng đến thiết kế vì..."**

> [!IMPORTANT] Ba điểm thầy hay hỏi nhất
> 1. *Tại sao giới hạn Jerk ρ ≤ 2 m/s³?* → Trả lời từ Case 1: Jerk vô hạn của Bang-Bang gây va đập cơ khí và kích thích dao động con lắc.
> 2. *Tại sao không dùng con số 30 kW từ case Indonesia?* → Vận tốc khác nhau, bài toán khác nhau — phải tính độc lập.
> 3. *Tại sao cần Braking Chopper?* → Khi hãm 16 tấn, động cơ làm việc ở góc II/IV sinh điện năng về DC Bus — nếu không xả sẽ quá áp.
