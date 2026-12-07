# Dàn ý chi tiết Chương C0 và Chương C1 (writer-1)

## Chương C0: Nền tảng cho người mới (Mục tiêu: 8–12 trang)
- **Mở đầu chương**: "Chương này trả lời câu hỏi gì?" + sơ đồ luồng nhỏ (bản đồ tư duy nối các khái niệm vật lý với các sheet trong file Excel).
- **C0.1. Xe con cầu trục dầm đôi là gì và chu trình làm việc**
  - Cầu trục dầm đơn vs dầm đôi; xe con di chuyển ngang trên hai ray dầm chính, mang cơ cấu nâng hạ ($Q = 12\,222\text{ kg}$, $m_{nh} = 222\text{ kg}$, $m_{xc} = 1\,800\text{ kg}$).
  - Bốn góc phần tư làm việc (I: kéo tiến, II: hãm tiến, III: kéo lùi, IV: hãm lùi) và một chu trình điển hình: đứng yên nhả phanh → tăng tốc êm (S-curve) → chạy đều → giảm tốc êm → phanh giữ.
  - Hình TikZ (`c0_xe_con.tex` hoặc nhúng trong `c0.tex`): sơ đồ xe con cầu trục dầm đôi trên 2 ray dầm chính + 4 góc phần tư.
- **C0.2. Lực, mô-men, công suất và tốc độ góc**
  - Chuyển động thẳng ($F, v, a, P = F \cdot v$) vs chuyển động quay ($M, \omega, \varepsilon, P = M \cdot \omega$).
  - Đổi đơn vị giữa vòng/phút ($n$, vg/ph) và rad/s ($\omega = 2\pi n/60$); ví dụ nhanh $1500\text{ vg/ph} \leftrightarrow 157{,}08\text{ rad/s}$.
- **C0.3. Quán tính và định luật Newton cho chuyển động quay**
  - $F = m a$ chuyển sang quay thành $M_{\text{đc}} - M_c = J \dfrac{d\omega}{dt}$.
  - Ý nghĩa mô-men quán tính $J$ ($\text{kg}\cdot\text{m}^2$): bánh đà nặng khó tăng/giảm tốc. Phân biệt $M_c$ (mô-men cản tĩnh, luôn chống lại chuyển động — tải phản kháng) và $M_{\text{đg}}$ (mô-men động chỉ xuất hiện khi đổi tốc).
- **C0.4. Hộp số và bánh xe: quy đổi về trục động cơ và hiệu suất $\eta$**
  - Tại sao cần hộp số ($n_N \approx 1415\text{ vg/ph}$ vs $n_{bx} \approx 9{,}17\text{ vg/ph} \Rightarrow i = 155{,}34$).
  - Hệ số quy đổi động học $k = D_{bx}/(2i)$ ($\text{m/rad}$): nối $\omega_m = v/k$.
  - Quy đổi lực về mô-men ($M_c = F_c k / \eta$ — tại sao chia $\eta$ khi động cơ kéo tải!) và quy đổi khối lượng tịnh tiến về quán tính ($J_{\text{tải}} = \delta M_\Sigma k^2$, và trong động lực học chia $\eta$).
  - Hình TikZ: chuỗi truyền lực Động cơ $\xrightarrow{\omega_m, M}$ Hộp giảm tốc ($i, \eta$) $\xrightarrow{\omega_{bx}}$ Bánh xe ($D_{bx}$) $\xrightarrow{v, F_c}$ Xe con ($M_\Sigma$).
- **C0.5. Động cơ không đồng bộ 3 pha (KĐB): nguyên lý, hệ số trượt, đặc tính cơ, mô-men tới hạn**
  - Từ trường quay stator $n_s = 60f/p$ ($1500\text{ vg/ph}$ với $f=50\text{ Hz}, p=2$).
  - Vì sao rotor lồng sóc phải quay chậm hơn $n_s$? Hệ số trượt $s = (n_s - n)/n_s$ (nếu $s=0$ thì không cắt đường sức, không có dòng cảm ứng, không có mô-men).
  - Đặc tính cơ $M(s)$ hoặc $M(\omega)$: vùng làm việc ổn định ($0 < s < s_K$), mô-men định mức $M_N$, mô-men tới hạn $M_K = \lambda_K M_N$ (và $M_K \propto U^2$ — lý do phải kiểm tra sụt áp lưới $-10\%$), mô-men khởi động $M_A$.
  - Hình pgfplots/TikZ: đường đặc tính cơ của động cơ KĐB 3 pha (nêu rõ $n_s, n_N, M_N, M_K, M_A$, vùng ổn định vs mất ổn định).
- **C0.6. Đọc nhãn máy (Nameplate) động cơ**
  - Minh họa nhãn máy SEW DRN71M4 ($0{,}37\text{ kW}$, $400\text{ V Y}$, $50\text{ Hz}$, $1{,}02\text{ A}$, $1415\text{ vg/ph}$, $\cos\varphi = 0{,}66$, $\eta = 77{,}3\%$, IE3, $M_N = 2{,}50\text{ N}\cdot\text{m}$, $\lambda_K = 2{,}8$, $J_B = 0{,}00262\text{ kg}\cdot\text{m}^2$).
  - Kiểm tra nhanh $P_N \approx M_N \omega_N$ và $P_{\text{điện}} = \sqrt{3} U_N I_N \cos\varphi_N$, $P_N = \eta_{\text{đc}} P_{\text{điện}}$.
- **C0.7. Chế độ làm việc S1, S3 và hệ số đóng điện ED% (CD)**
  - Nhiệt độ là kẻ thù số 1 của cách điện dây quấn ($\Delta T \propto I^2 \propto M^2$).
  - S1 (liên tục) vs S3 (ngắn hạn lặp lại, chu kỳ chuẩn $T_{ck} = 600\text{ s} = 10\text{ phút}$, $CD = 40\%$ nghĩa là chạy $240\text{ s}$, nghỉ $360\text{ s}$).
  - Ý tưởng trực quan của mô-men đẳng trị $M_{\text{đt}} = \sqrt{\sum M_i^2 t_i / \sum t_{lv}}$ (cùng nhiệt lượng tỏa ra trên đồng).
  - Hình TikZ: biểu đồ chu trình S3-40% ($240\text{ s}$ làm việc, $360\text{ s}$ nghỉ trong $T_{ck} = 600\text{ s}$).
- **C0.8. Biến tần, hãm tái sinh, điện trở hãm và phanh cơ**
  - Biến tần (chỉnh lưu $\rightarrow$ bus DC $\rightarrow$ nghịch lưu PWM): điều chỉnh tần số $f$ và điện áp $U$ để khởi động êm (S-curve), điều khiển mô-men/tốc độ (FOC).
  - Khi giảm tốc mà lực cản nhỏ (như xe con không tải $M_{h,0} < 0$), động cơ thành máy phát đẩy năng lượng về tụ bus DC làm $U_{dc}$ tăng vọt $\rightarrow$ chopper mở ở $U_{\text{chop}} = 700\text{ V}$ xả qua điện trở hãm $R_h = 210\,\Omega$.
  - Phanh cơ điện từ (SEW BE1, thường đóng bằng lò xo): nhả khi cấp điện trước khi chạy, kẹp giữ tải an toàn khi dừng ($v=0$) và khi mất điện.
  - Hình TikZ: sơ đồ khối mạch lực Lưới 3 pha $\rightarrow$ Cầu chì/Contactor $\rightarrow$ Biến tần + Chopper + $R_h$ $\rightarrow$ Động cơ + Phanh BE1 $\rightarrow$ Hộp số R87 $\rightarrow$ Bánh xe.
- **C0.9. Tổng quan luồng tính của file Excel (7 bước từ đề bài đến 19 kiểm tra)**
  - Bức tranh tổng thể 8 sheet (`Info` → `Params` → `Phu_tai` → `Catalogue` → `Chon_DC` → `Tham_so_DC` → `Thiet_bi` → `Kiem_tra`), giúp người đọc biết mình đang ở đâu trước khi bước vào Chương 1.
- **Tóm tắt chương C0 & Bảng thuật ngữ/ký hiệu cốt lõi**.

---

## Chương C1: Thông số đầu vào và phụ tải tĩnh (sheet `Info`, `Params`, `Phu_tai` mục A, A2, B)
- **Mở đầu chương**: "Chương này trả lời câu hỏi gì?" + sơ đồ luồng nhỏ của `Params` và `Phu_tai` (mục A, A2, B).
- **C1.1. Tổng quan sheet `Info` và cấu trúc phân loại dữ liệu `[A]`, `[B]`, `[C]` trong `Params`**
  - Giải thích ý nghĩa sheet `Info` (mục đích, quy tắc ký hiệu nguồn `[A]` đề bài, `[B]` tính từ `[A]`, `[C]` giả định nhóm, `[W-xx]`, `[Rxx]`).
  - Phân tích các nhóm thông số trong `Params` (Mục A: P-01..P-20 gồm $Q, m_{nh}, m_{xc}, M_\Sigma, m_0, h, g, \omega_p, T_p, v_{\max}, a_{\max}, \rho_{\max}, D_{bx}, w_0, \varphi, \eta, CD, T_{ck}, U_{\text{lưới}}, \Delta U, f, F_c$; Mục B: giả định thiết kế $a^*, \rho^*, \delta, k_{\text{dẫn}}, n_{ht}, k_{\text{bám,min}}, k_{\text{đt,min}}, k_{\lambda,\min}, U_N, p, \eta_{\text{inv}}, k_p, M_{\text{hold}}/M_N, k_{\text{thử}}, k_{\text{Fe}}, U_{\text{chop}}, i_{\text{thực}}$; Mục C: giả định kiểm tra bánh xe $k_{\text{lệch}}, p_{cp}, b_{hd}$).
  - Trình bày đầy đủ các công thức tính `[B]` trong `Params` (theo khung 5 bước!):
    - `F-PA-..`: $M_\Sigma = Q + m_{nh} + m_{xc}$ (`Params!D6`), $m_0 = m_{nh} + m_{xc}$ (`Params!D7`), $\omega_p = \sqrt{g/h}$ (`Params!D10`), $T_p = 2\pi/\omega_p$ (`Params!D11`), $F_c = M_\Sigma g w_0$ (`Params!D24`).
    - Giải thích các hằng số/giả định `[C]` hợp lý như thế nào (vd tại sao $m_{xc} \approx 15\%Q$, $w_0 = 0{,}015$, $\delta = 1{,}15$, $i_{\text{thực}} = 155{,}34$).
- **C1.2. Động học bánh xe và phụ tải tĩnh (Sheet `Phu_tai`, mục A)**
  - Các công thức theo đúng thứ tự hàng Excel (`Phu_tai!D3..D8`), mỗi công thức theo khung 5 bước:
    1. Tốc độ góc trục bánh xe $\omega_{bx} = 2 v_{\max} / D_{bx}$ (`Phu_tai!D3`).
    2. Tốc độ quay bánh xe $n_{bx} = 60\,\omega_{bx}/(2\pi)$ (`Phu_tai!D4`).
    3. Lực cản tĩnh đầy tải $F_c = M_\Sigma g w_0$ (`Phu_tai!D5`, liên kết `Params!D24`) — giải thích bản chất suất cản lăn tương đương $w_0$ (ma sát lăn bánh-ray + ma sát ổ trục + ma sát gờ bánh).
    4. Lực cản tĩnh không tải $F_{c,0} = m_0 g w_0$ (`Phu_tai!D6`).
    5. Công suất cản tĩnh đầy tải $P_{\text{tĩnh}} = F_c v_{\max} / \eta$ (`Phu_tai!D7`).
    6. Lực bám bánh dẫn đầy tải $F_{\text{bám}} = \varphi k_{\text{dẫn}} M_\Sigma g$ (`Phu_tai!D8`) — vì sao bánh thép không được trượt trên ray thép khi kéo.
  - Hình TikZ: sơ đồ phân tích lực tác dụng lên xe con và bánh xe (trọng lực $M_\Sigma g$, phản lực trên các bánh dẫn/bị dẫn, lực cản lăn $F_c$, lực bám giới hạn $F_{\text{bám}}$).
- **C1.3. Kiểm tra đường kính bánh xe (Sheet `Phu_tai`, mục A2)**
  - Theo thứ tự `Phu_tai!D10..D14`:
    1. Tải trọng bánh xe trung bình đầy tải $R_{\text{tb}} = M_\Sigma g / 4$ (`Phu_tai!D10`).
    2. Tải trọng bánh xe lớn nhất khi móc lệch tâm $R_{\max} = [k_{\text{lệch}}(Q + m_{nh}) + 0{,}5\, m_{xc}] g / 2$ (`Phu_tai!D11`).
    3. Tải trọng bánh xe cho phép theo áp lực đường tiếp xúc $R_{cp} = p_{cp} D_{bx} b_{hd}$ (với $D_{bx}$ đổi ra $\text{mm}$) (`Phu_tai!D12`). *(Kiểm tra kỹ tài liệu nguồn cho công thức $p_{cp}$ và đặt hộp `canxemlai` nếu Excel tự ghi cần đối chiếu giáo trình máy trục / kiểm tra chuẩn TCVN hoặc sách Nâng hạ!).*
    4. Hệ số dự trữ bánh xe $k_{bx} = R_{cp}/R_{\max} \ge 1$ (`Phu_tai!D13`, nối với `KT-19`).
    5. Phân tích ô `Phu_tai!D14` (`Dnote`): tại sao $D_{bx}$ không làm thay đổi mô-men cản tĩnh $M_c$ quy đổi khi giữ nguyên $v_{\max}$ và $\omega_N$ (chứng minh đại số $M_c = F_c v_{\max}/(\eta \omega_N)$).
- **C1.4. Quy đổi các đại lượng cơ học về trục động cơ (Sheet `Phu_tai`, mục B)**
  - Theo thứ tự `Phu_tai!D16..D22`:
    1. Hệ số quy đổi tịnh tiến–quay $k_{qđ} = D_{bx}/(2i)$ (`Phu_tai!D16`).
    2. Tốc độ góc động cơ khi xe chạy $v_{\max}$: $\omega_m = v_{\max}/k_{qđ}$ (`Phu_tai!D17`).
    3. Tốc độ quay động cơ $n_m = 60\,\omega_m/(2\pi)$ (`Phu_tai!D18`) — giải thích sự chênh lệch nhẹ $1424{,}05$ vs $n_N = 1415\text{ vg/ph}$ ($+0{,}64\%$, đạt dung sai $\pm 5\%$ tại `KT-06`).
    4. Mô-men cản đầy tải quy đổi $M_c = F_c k_{qđ} / \eta$ (`Phu_tai!D19`).
    5. Mô-men cản không tải quy đổi $M_{c,0} = F_{c,0} k_{qđ} / \eta$ (`Phu_tai!D20`).
    6. Quán tính tải quy đổi đầy tải $J_{\text{tải}} = \delta M_\Sigma k_{qđ}^2$ (`Phu_tai!D21`).
    7. Quán tính tải quy đổi không tải $J_{\text{tải},0} = \delta m_0 k_{qđ}^2$ (`Phu_tai!D22`).
  - **Cảnh báo kỹ thuật / Hộp `canxemlai` quan trọng**: So sánh `Phu_tai!D21` ($J_{\text{tải}} = \delta M_\Sigma k^2$, không chia $\eta$) với công thức trong bài giảng (`DINH-B3` tr. 6: $J_{qđ} = \frac{1}{\eta_{hs}\eta_T} m (V/\omega_{dc})^2$) và với `Phu_tai!D32` ($M_{\text{đg}} = \delta M_\Sigma a^* k / \eta + J_B a^*/k$, có chia $\eta$) cũng như `context.md` ($J_{\text{tải}} = \delta M k^2 / \eta$). Giải thích cho người đọc biết cách Excel tách phần quy đổi hình học $J_{\text{tải}}$ và phần hiệu suất $1/\eta$ khi tính $M_{\text{đg}}$ để không bị nhầm lẫn khi đối chiếu sang Chương 2 và khi chạy mô phỏng!
- **Tóm tắt chương C1 & Bảng tổng hợp các đại lượng tính ra** (mã, ký hiệu, công thức, giá trị $x=2$, đơn vị, ô Excel).
