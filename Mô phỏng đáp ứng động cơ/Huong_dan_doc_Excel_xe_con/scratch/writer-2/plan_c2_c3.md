# Kế hoạch chi tiết Chương C2 & Chương C3 (writer-2)

> Lưu ý: Mã `F-..` chính thức và khóa nguồn `\nguon{..}{..}{..}{..}` sẽ đồng bộ theo `data/formula_catalog.md`, `data/sources_1.md`, `data/sources_2.md`, và macro trong `tex/preamble.tex` ngay khi `extractor`, `source-hunter`, `builder` hoàn tất.

---

## CHƯƠNG 2 (`tex/chapters/c2.tex`): Phụ tải động và chu trình làm việc
**Phạm vi Excel:** Sheet `Phu_tai`, Mục C, D, E, F, G và bảng đồ thị cột `I:M` (dòng 2..231).

### Mở đầu chương
- **Chương này trả lời câu hỏi gì?**
  1. Làm thế nào để xe con tăng tốc và giảm tốc êm ái, không làm cáp cẩu 12 m bị lắc mạnh? (Quỹ đạo S-curve 7 đoạn).
  2. Ngoài lực cản ma sát lăn khi chạy đều, động cơ cần thêm bao nhiêu mô-men để thắng quán tính khi tăng tốc và phải hãm bao nhiêu khi giảm tốc?
  3. Xe con không chạy liên tục 100% thời gian mà chạy ngắt quãng S3-40% (1 hành trình đầy tải, 1 hành trình không tải, rồi nghỉ): làm sao quy đổi cả chu trình phức tạp ấy về **3 con số yêu cầu duy nhất** ($P_{N,yc}$, $M_{N,yc}$, $M_{K,yc}$) để đi tra catalogue chọn động cơ?
- **Sơ đồ luồng nhỏ đầu chương (TikZ `c2_flow.tikz`):**
  - $(a^*, \rho^*, v_{\max})$ $\rightarrow$ Mục C: Thông số S-curve ($T_j, v_{\lim}, T_a, t_{\text{acc}}, s_{\text{acc}}, f_2, \theta_0$)
  - $(M_c, M_{c,0}, J_{\text{tải}}, J_B, a^*, k, \eta)$ $\rightarrow$ Mục D: Mô-men động ($M_{\text{đg}}, M_{\text{đg},0}$) & mô-men từng pha ($M_{\max}, M_h, M_{\max,0}, M_{h,0}$)
  - $(CD, T_{\text{ck}}, n_{\text{ht}})$ $\rightarrow$ Mục E & G: Chu trình S3-40% ($\Sigma t_{\text{lv}}, \Sigma t_0, t_{\text{ht}}, t_{\text{đều}}, L_{\text{ht}}$) $\rightarrow$ $\Sigma M^2 t, \Sigma M^2 t_0 \rightarrow M_{\text{đt}}, P_{\text{đt}}$
  - $(k_{\text{dt},\min}, k_{\lambda,\min})$ $\rightarrow$ Mục F: 3 giá trị yêu cầu ($P_{N,yc}, M_{N,yc}, M_{K,yc}$) $\rightarrow$ chuyển sang Chương 3 (`Chon_DC`).

### Cấu trúc các mục trong C2
1. **Mục 2.1. Quỹ đạo S-curve 7 đoạn với lượng đặt $a^*, \rho^*$ (`Phu_tai` Mục C)**
   - Trực giác: Khởi động bậc thang (nhảy vọt gia tốc $0 \to a^*$) gây giật cơ khí, va đập khe hở hộp số và kích thích dao động con lắc của cáp treo dài $h = 12\text{ m}$ ($T_p \approx 6{,}95\text{ s}$). Giới hạn độ giật $\rho = da/dt$ biến đồ thị vận tốc thành chữ S mượt mà.
   - Giải thích 7 đoạn của **một hành trình** (3 đoạn tăng tốc + 1 đoạn chạy đều + 3 đoạn giảm tốc đối xứng).
   - Công thức 5 bước cho:
     - $T_j = a^*/\rho^* = 0{,}25\text{ s}$ (`Phu_tai!D24`)
     - $v_{\lim} = (a^*)^2/\rho^* = 0{,}025\text{ m/s}$ (`Phu_tai!D25`) — chứng minh ý nghĩa hình học diện tích tam giác gia tốc ở hai đầu và điều kiện tồn tại đủ 7 đoạn $v_{\lim} < v_{\max}$ (liên hệ `KT-01`).
     - $T_a = v_{\max}/a^* - T_j = 0{,}95\text{ s}$ (`Phu_tai!D26`)
     - $t_{\text{acc}} = 2T_j + T_a = 1{,}45\text{ s}$ (`Phu_tai!D27`)
     - $s_{\text{acc}} = v_{\max} t_{\text{acc}}/2 = 0{,}087\text{ m}$ (`Phu_tai!D28`) — giải thích trực quan diện tích hình thang vận tốc / tính đối xứng của $a(t)$.
     - $f_2 = (2T_j/3 + T_a)/t_{\text{acc}} \approx 0{,}7701$ (`Phu_tai!D29`) — **chứng minh tích phân tường minh** trên 3 đoạn $[0, T_j]$, $[T_j, T_j+T_a]$, $[T_j+T_a, t_{\text{acc}}]$ để người đọc tự tính tay được!
     - $\theta_0 = \arctan(a^*/g) \approx 0{,}584^\circ$ (`Phu_tai!D30`) — góc nghiêng tĩnh của cáp treo khi xe con gia tốc $a^*$.
   - Hình vẽ TikZ/pgfplots (`c2_scurve_7seg`): 4 đồ thị xếp dọc theo thời gian $t$: độ giật $\rho(t)$, gia tốc $a(t)$, vận tốc $v(t)$, và mô-men $M(t)$ trên cùng trục thời gian, đánh dấu rõ 7 đoạn (1..7) và các mốc $T_j, T_a, t_{\text{acc}}$.

2. **Mục 2.2. Mô-men động và mô-men từng pha (`Phu_tai` Mục D)**
   - Trực giác: Để xe tăng tốc, ngoài lực thắng ma sát ($M_c$), động cơ phải "đẩy" hai khối quán tính: (1) xe con + hàng đi qua hộp số nên chịu tổn thất hiệu suất $\eta$; (2) rotor động cơ + đĩa phanh gắn ngay trên trục động cơ nên không qua hộp số.
   - Công thức 5 bước cho:
     - $M_{\text{đg}} = \dfrac{\delta M_\Sigma a^* k}{\eta} + \dfrac{J_B a^*}{k} = 1{,}7902\text{ N}\cdot\text{m}$ (`Phu_tai!D32`) — phân tích từng số hạng ($1{,}4646 + 0{,}3256$). Lưu ý vòng lặp thiết kế với `Catalogue!$H$15` ($J_B = 0{,}00262\text{ kg}\cdot\text{m}^2$).
     - $M_{\text{đg},0} = \dfrac{\delta m_0 a^* k}{\eta} + \dfrac{J_B a^*}{k} = 0{,}5335\text{ N}\cdot\text{m}$ (`Phu_tai!D33`) — lưu ý quán tính rotor $J_B$ chiếm tới $0{,}3256 / 0{,}5335 \approx 61\%$ mô-men động khi không tải!
     - $M_{\max} = M_c + M_{\text{đg}} = 3{,}6642\text{ N}\cdot\text{m}$ (`Phu_tai!D34`)
     - $M_h = M_c - M_{\text{đg}} = +0{,}0839\text{ N}\cdot\text{m} > 0$ (`Phu_tai!D35`) — ý nghĩa vật lý: đầy tải lực cản lăn lớn hơn lực quán tính giảm tốc nên động cơ vẫn kéo nhẹ (góc phần tư I), không phát sinh hãm tái sinh.
     - $M_{\max,0} = M_{c,0} + M_{\text{đg},0} = 0{,}7995\text{ N}\cdot\text{m}$ (`Phu_tai!D36`)
     - $M_{h,0} = M_{c,0} - M_{\text{đg},0} = -0{,}2675\text{ N}\cdot\text{m} < 0$ (`Phu_tai!D37`) — ý nghĩa vật lý: khi không tải giảm tốc, tuy tải xe con tự cản đủ ($M_{c,0} = 0{,}266 > 0{,}208$), nhưng chính quán tính rotor + phanh $J_B$ đòi hỏi $0{,}326\text{ N}\cdot\text{m}$ để hãm lại, làm mô-men trục động cơ âm nhẹ (góc phần tư IV khi lùi / II khi tiến), sinh dòng hãm tái sinh nhỏ qua điện trở xả $R_h$.
   - Hộp `canxemlai` (nếu có điểm cần lưu ý): giải thích rõ quy ước dùng $\eta$ ở mẫu số trong `M_đg` khi giảm tốc (`M_h`, `M_h,0`) — tại sao với trường hợp $x=2$ cả hai trường hợp đều có công suất truyền từ trục động cơ sang hộp số dương (nên chia $\eta$ vẫn hợp lý), nhưng nếu tăng $a^*$ lên lớn hơn dẫn tới hãm tái sinh từ phía tải thì công thức tổng quát phải đổi $\eta$ lên tử số! Đồng thời nhắc lại sự khác biệt giữa $J_{\text{tải}} = \delta M_\Sigma k^2$ (ô `D21` không chia $\eta$) và số hạng $\delta M_\Sigma a^* k / \eta$ (ô `D32` có chia $\eta$).

3. **Mục 2.3. Chu trình làm việc S3-40%, mô-men và công suất đẳng trị (`Phu_tai` Mục E & G)**
   - Trực giác về phát nhiệt & phương pháp đẳng trị: Tại sao bình phương mô-men ($I^2 R$ tỉ lệ $M^2$)? Tại sao chia cho $\Sigma t_{\text{lv}}$ chứ không chia $T_{\text{ck}}$ (vì động cơ chuẩn S3-40% trong catalogue vốn đã giả định nghỉ 60% thời gian)?
   - Công thức 5 bước cho thời gian chu trình:
     - $\Sigma t_{\text{lv}} = CD \cdot T_{\text{ck}} = 240\text{ s}$ (`Phu_tai!D39`)
     - $\Sigma t_0 = T_{\text{ck}} - \Sigma t_{\text{lv}} = 360\text{ s}$ (`Phu_tai!D40`)
     - $t_{\text{ht}} = \Sigma t_{\text{lv}} / n_{\text{ht}} = 120\text{ s}$ (`Phu_tai!D41`)
     - $t_{\text{đều}} = t_{\text{ht}} - 2 t_{\text{acc}} = 117{,}1\text{ s}$ (`Phu_tai!D42`)
     - $L_{\text{ht}} = v_{\max}(t_{\text{đều}} + t_{\text{acc}}) = 14{,}226\text{ m}$ (`Phu_tai!D43`)
   - Bảng 7 bước chu trình S3-40% (`Phu_tai!A63:F71`) kèm giải thích công thức gán góc phần tư (`IF(D35<0,"II","I")`, `IF(D37<0,"IV","III")`) và kiểm tra tổng thời gian $600\text{ s}$.
   - Hình TikZ (`c2_s3_cycle`): Biểu đồ chu trình S3-40% trên toàn chu kỳ $600\text{ s}$ (vận tốc $v(t)$ dương khi Tiến, âm khi Lùi, bằng 0 khi nghỉ; mô-men $M(t)$ tương ứng 4 góc phần tư).
   - Công thức 5 bước cho tích phân bình phương mô-men, mô-men đẳng trị, công suất đẳng trị:
     - $\Sigma M^2 t = M_c^2 t_{\text{ht}} + 2 t_{\text{acc}} M_{\text{đg}}^2 f_2 = 428{,}5956\text{ N}^2\cdot\text{m}^2\cdot\text{s}$ (`Phu_tai!D44`) — chứng minh rõ vì sao số hạng chéo $+2 M_c M_{\text{đg}} \int \frac{a}{a^*} dt$ khi tăng tốc và $-2 M_c M_{\text{đg}} \int \frac{a}{a^*} dt$ khi giảm tốc triệt tiêu nhau hoàn toàn!
     - $\Sigma M^2 t_0 = M_{c,0}^2 t_{\text{ht}} + 2 t_{\text{acc}} M_{\text{đg},0}^2 f_2 = 9{,}1281\text{ N}^2\cdot\text{m}^2\cdot\text{s}$ (`Phu_tai!D45`)
     - $M_{\text{đt}} = \sqrt{\dfrac{\Sigma M^2 t + \Sigma M^2 t_0}{\Sigma t_{\text{lv}}}} = 1{,}3505\text{ N}\cdot\text{m}$ (`Phu_tai!D46`)
     - $P_{\text{đt}} = M_{\text{đt}} \cdot \omega_m = 201{,}395\text{ W}$ (`Phu_tai!D47`) — giải thích vì sao nhân với $\omega_m$ (chưa phụ thuộc động cơ cụ thể).

4. **Mục 2.4. Ba giá trị yêu cầu để chọn động cơ (`Phu_tai` Mục F)**
   - Công thức 5 bước cho:
     - $P_{N,\text{yc}} = k_{\text{dt},\min} \cdot P_{\text{đt}} / 1000 = 0{,}2417\text{ kW}$ (`Phu_tai!D49`) — dự trữ nhiệt $\ge 1{,}2$.
     - $M_{N,\text{yc}} = M_c = 1{,}8740\text{ N}\cdot\text{m}$ (`Phu_tai!D50`) — chạy đều $117{,}1\text{ s}$ không quá tải.
     - $M_{K,\text{yc}} = k_{\lambda,\min} \cdot M_{\max} = 4{,}3970\text{ N}\cdot\text{m}$ (`Phu_tai!D51`) — dự trữ quá tải ở lưới $-10\%$.
     - Tham khảo tỷ số truyền $i = i_{\text{thực}} = 155{,}34$ (`Phu_tai!D52`).

5. **Mục 2.5. Giải thích bảng số liệu vẽ đồ thị phụ tải (`Phu_tai` cột `I:M`, dòng 2..231)**
   - Không chép 230 dòng! Giải thích **1 dòng tiêu biểu** (dòng `k`) và cách kéo xuống 230 bước ($\Delta t = 0{,}02\text{ s}$, nén đoạn chạy đều còn $T_{\text{hiển thị}} = 1\text{ s}$, tổng thời gian đồ thị $t \in [0; 4{,}58]\text{ s}$):
     - Cột I (`t`): $t_k = (k-2)\Delta t$.
     - Cột J (`a`): hàm `IF` lồng ghép 2 lần biểu diễn pha tăng tốc ($t \in [0, t_{\text{acc}})$) và pha giảm tốc ($t_s = t - t_{\text{acc}} - T_{\text{hiển thị}} \in [0, t_{\text{acc}})$).
     - Cột K (`v`): tích phân hình thang `=MAX(0, K_prev + (J_curr+J_prev)/2 * Δt)`.
     - Cột L, M (`M đầy tải`, `M không tải`): `=IF(AND(K<0.0001, J=0, I>0), 0, M_c + M_dg * a / a*)` — giải thích logic kẹp phanh cơ ở cuối hành trình (khi $v \approx 0, a = 0, t > 0$ thì $M = 0$, nhưng tại $t = 0$ thì giữ $M = M_c$ vì phanh vừa nhả!).
   - Vẽ lại chính xác đồ thị từ dữ liệu Excel (`c2_load_graph.tikz` hoặc `pgfplots` đọc điểm mẫu).

6. **Mục 2.6. Tóm tắt chương & Bảng các đại lượng tính ra**

---

## CHƯƠNG 3 (`tex/chapters/c3.tex`): Catalogue và chọn động cơ
**Phạm vi Excel:** Sheet `Catalogue` (bảng 4 động cơ ứng viên + ô chọn `sel_mot`, ghi chú `J_B`), Sheet `Chon_DC` Mục A & Mục B.

### Mở đầu chương
- **Chương này trả lời câu hỏi gì?**
  1. Từ ba giá trị yêu cầu ($P_{N,\text{yc}}, M_{N,\text{yc}}, M_{K,\text{yc}}$) ở Chương 2, ta lấy dữ liệu nào từ catalogue động cơ SEW DRN và tổ chức thành bảng tra ra sao?
  2. Trong 4 ứng viên (`DRN71MS4`, `DRN71M4`, `DRN80MK4`, `DRN80M4`), vì sao loại `DRN71MS4` dù đủ công suất phát nhiệt ($0{,}25 > 0{,}242\text{ kW}$), và vì sao chọn `DRN71M4` ($0{,}37\text{ kW}$)?
  3. Hệ số dự trữ nhiệt, dự trữ quá tải, tỷ số tải chạy đều và tỷ số truyền yêu cầu nói lên điều gì về độ "dư dả" hay "vừa khít" của động cơ đã chọn?
  4. Tại sao nhóm lại đặt gia tốc $a^* = 0{,}10\text{ m/s}^2$ thay vì dùng tối đa $0{,}45\text{ m/s}^2$ theo giới hạn đề bài ($a_{\max} = 0{,}5\text{ m/s}^2$)? Gia tốc đặt $a^*$ ảnh hưởng thế nào đến cỡ động cơ?
- **Sơ đồ luồng nhỏ đầu chương (`c3_flow.tikz`):**
  - `Catalogue` (4 ứng viên + `sel_mot`) + `Phu_tai` Mục F ($P_{N,\text{yc}}, M_{N,\text{yc}}, M_{K,\text{yc}}$) $\rightarrow$ `Chon_DC` Mục A: Tính $M_K(-10\%)$ $\rightarrow$ Kiểm tra 3 điều kiện $\rightarrow$ Kết luận (`ĐẠT` nhỏ nhất = `DRN71M4`) $\rightarrow$ Hệ số dự trữ ($k_{\text{dt}}, k_\lambda, M_c/M_N, i_{\text{yc}}$) $\rightarrow$ Mục B: Phân tích độ nhạy theo $a^*$.

### Cấu trúc các mục trong C3
1. **Mục 3.1. Bảng catalogue động cơ và cơ chế chọn động cơ (`Catalogue` dòng 1–15)**
   - Giải thích ý nghĩa 9 thông số động cơ KĐB 4 cực 400 V / 50 Hz (SEW DRN71MS4, DRN71M4, DRN80MK4, DRN80M4) — đặc biệt cách dùng hàm `INDEX(..., Catalogue!$D$3)` để toàn bộ các sheet phía sau tự động kéo thông số của ứng viên đang chọn (`sel_mot = 2`).
   - Lưu ý kỹ về $J_{BMot} = 0{,}00262\text{ kg}\cdot\text{m}^2$ (`Catalogue!D15:G15`): giải thích rõ đây là giá trị của `DRN80M4` được lấy làm cận trên bảo thủ cho cả `DRN71` (trong hộp `canxemlai` hoặc lưu ý kỹ thuật khớp với `Catalogue!J15`: ước tính ảnh hưởng $< 0{,}33\text{ N}\cdot\text{m}$ tại $a^* = 0{,}1\text{ m/s}^2$).
   - Giới thiệu nhanh cấu trúc phần còn lại của sheet `Catalogue` (biến tần, phanh, hộp số, điện trở hãm — sẽ dùng chi tiết ở Chương 5).

2. **Mục 3.2. Ba điều kiện chọn động cơ và so sánh 4 ứng viên (`Chon_DC` Mục A, dòng 3–11)**
   - Điều kiện 1 — Phát nhiệt: $P_N \ge P_{N,\text{yc}}$ (`Chon_DC!D4:H4`, `E7:H7`).
   - Điều kiện 2 — Chạy đều không quá tải: $M_N \ge M_{N,\text{yc}} = M_c$ (`Chon_DC!D5:H5`, `E8:H8`). Giải thích nghịch lý thú vị của `DRN71MS4`: đạt ĐK1 ($0{,}25 \ge 0{,}2417\text{ kW}$) nhưng trượt ĐK2 ($1{,}70 < 1{,}874\text{ N}\cdot\text{m}$) vì chu trình có 1 lượt không tải kéo $M_{\text{đt}}$ xuống thấp!
   - Điều kiện 3 — Quá tải mô-men khi lưới sụt áp $-10\%$:
     $$M_K(-10\%) = \lambda_K \left(\frac{U_{\min}}{U_N}\right)^2 M_N = \lambda_K \left(\frac{U_{\text{lưới}}(1 - \Delta U)}{U_N}\right)^2 M_N \ge M_{K,\text{yc}}$$
     (`Chon_DC!E6:H6`). Giải thích tỉ mỉ vì sao $M_K \propto U^2$ (từ thông $\Phi \propto U$, mô-men tỷ lệ $\Phi^2$) và vì sao hệ số sụt áp ở đây là $(342/400)^2 = 0{,}7310$ (lưới VN 380 V tụt $-10\%$ còn 342 V so với nhãn máy 400 V!).
   - Logic `IF` và `AND` quyết định `ĐẠT` / `KHÔNG ĐẠT` (`E10:H10`) và nguyên tắc chọn ứng viên `ĐẠT` có công suất nhỏ nhất (`DRN71M4`, $0{,}37\text{ kW}$).
   - Hình vẽ (`c3_candidates_bar`): Biểu đồ cột so sánh 4 ứng viên theo 3 tiêu chí chuẩn hóa (tỷ số Giá trị / Yêu cầu), đường ngưỡng $1{,}0$ để thấy ngay `DRN71MS4` hụt ở cột 2 và 3, còn `DRN71M4` vượt chuẩn ở cả 3 cột.

3. **Mục 3.3. Các hệ số dự trữ và kiểm tra tỷ số truyền (`Chon_DC` dòng 13–17)**
   - Công thức 5 bước cho:
     - $k_{\text{dt}} = P_N \cdot 1000 / P_{\text{đt}}$ (`E14:H14`): `DRN71M4` đạt $1{,}837 \ge 1{,}2$.
     - $k_\lambda = M_K(-10\%) / M_{\max}$ (`E15:H15`): `DRN71M4` đạt $1{,}397 \ge 1{,}2$.
     - $r_c = M_c / M_N$ (`E16:H16`): `DRN71M4` đạt $0{,}750 \le 1$ (động cơ chạy non tải nhẹ $75\%$ khi đi đầy tải đều, tốt cho độ bền).
     - $i_{\text{yc}} = \omega_N / \omega_{\text{bx}} = \frac{2\pi n_N / 60}{\omega_{\text{bx}}}$ (`E17:H17`): `DRN71M4` cho $i_{\text{yc}} = 154{,}35$, rất sát hộp số `SEW R87` có $i_{\text{thực}} = 155{,}34$ (sai lệch tốc độ $< 1\%$ — liên hệ `KT-06`).

4. **Mục 3.4. Ảnh hưởng của gia tốc đặt $a^*$ tới cỡ động cơ (`Chon_DC` Mục B, dòng 19–26)**
   - Giải thích 5 hàng quét $a^* \in \{0{,}45;\ 0{,}30;\ 0{,}20;\ 0{,}10;\ 0{,}06\}\text{ m/s}^2$ với tỷ lệ cố định $\rho^* = 4 a^*$ ($T_j = 0{,}25\text{ s}$).
   - Giải thích công thức `IF` tổng quát cho $t_{\text{acc}}$ và `MIN` cho gia tốc thực tế đạt được:
     - Khi $v_{\lim} = (a^*)^2/\rho^* < v_{\max}$ (đủ 7 đoạn): $t_{\text{acc}} = v_{\max}/a^* + a^*/\rho^*$, gia tốc đỉnh $= a^*$.
     - Khi $v_{\lim} \ge v_{\max}$ (suy biến thành S-curve 5 đoạn tam giác, không kịp chạm $a^*$): $t_{\text{acc}} = 2\sqrt{v_{\max}/\rho^*}$, gia tốc đỉnh chỉ đạt $\sqrt{v_{\max}\rho^*}$.
   - Giải thích công thức $M_{\max}(a^*)$ và `IF` lồng nhau chọn động cơ nhỏ nhất đạt 3 điều kiện.
   - Hộp `canxemlai` nhỏ: Trong `Chon_DC!E21:E25`, tác giả gõ cứng `0.00262` thay vì tham chiếu `Catalogue!$H$15`; và cố định $P_{N,\text{yc}}, M_{N,\text{yc}}$ theo $a^*=0{,}10$ (hợp lý vì pha tăng tốc chỉ chiếm $\sim 1\%$ thời gian đóng điện).
   - Hình vẽ (`c3_accel_sensitivity`): Đồ thị $M_{\max}$ và $M_{K,\text{yc}}$ theo $a^*$, kèm các đường ngang là mức $M_K(-10\%)$ của 4 động cơ ứng viên! Hình này giải thích trực quan ngay vì sao tại $a^* = 0{,}10\text{ m/s}^2$ ta chọn được `DRN71M4` ($0{,}37\text{ kW}$) mà vẫn tăng tốc chỉ mất $1{,}45\text{ s}$ (so với $0{,}52\text{ s}$ ở $a^*=0{,}45$ đòi hỏi động cơ gấp đôi công suất `DRN80M4` $0{,}75\text{ kW}$).

5. **Mục 3.5. Tóm tắt chương & Bảng các đại lượng tính ra**
