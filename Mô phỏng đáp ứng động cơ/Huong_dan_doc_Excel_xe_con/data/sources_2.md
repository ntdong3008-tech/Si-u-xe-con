# Bảng ánh xạ nguồn tài liệu — Phạm vi `source-hunter-2` (`data/sources_2.md`)

> **Phạm vi phụ trách:** 18 tài liệu sách/giáo trình EN & VN/bài báo/tài liệu hãng (`QUANG-VEC-EN`, `QUANG-TDD`, `KHANH-CAUTRUC`, `TBD-HUE`, `TBD-LMH`, `QUANG-DKS`, `ABB-ACS880-CRANE`, `SIEMENS-SIMOCRANE`, `SHEVCHENKO`, `CRANE-JP`, `CRANE-ID`, `DEMAG-DR`, `DYN-CRANE`, `CRANE-RU`, `SM2693`, `IEEE-A54`) + catalogue hãng trên web (`SEW-DRN`, `SEW-R`, `SEW-BE`, `ABB-ACS380`) + khoảng giá trị điển hình trên web (`WEB-TYPICAL`) cho các giả định `[C]`.  
> **Quy ước mức nguồn:** `[TT]` Trực tiếp | `[SR]` Suy ra | `[GD]` Giả định nhóm.  
> **Quy ước số trang sách in vs trang PDF:** Với 3 cuốn sách giáo trình, cột `Trang` ghi theo **số trang in trên sách**, ứng với số trang file PDF như sau: `QUANG-TDD` (`tr. PDF = tr. sách + 5`, vd tr. 177 → PDF tr. 182), `QUANG-VEC-EN` (`tr. PDF = tr. sách + 9`, vd tr. 206 → PDF tr. 215), `KHANH-CAUTRUC` (`tr. PDF = tr. sách − 1`, vd tr. 19 → PDF tr. 18).
> **Lưu ý về tài liệu scan & mã hóa:**
> - `SÁCH SCAN - ĐIỀU KHIỂN VECTOR TRUYỀN ĐỘNG ĐIỆN XOAY CHIỀU BA PHA (NGUYỄN PHÙNG QUANG).pdf` (`QUANG-VEC-VN`) bị mã hóa mật khẩu (`needs_pass=1`), không mở được; đã dùng bản tiếng Việt không mã hóa cùng tác giả `QUANG-TDD` (*Truyền động điện thông minh*, NXB KHKT 2002) và bản tiếng Anh chuẩn `QUANG-VEC-EN` (*Vector Control of Three-Phase AC Machines*, Springer 2008) thay thế hoàn toàn.
> - `Dynamic crane trolley.pdf` (`DYN-CRANE`) lỗi bảng ánh xạ font CMap khi trích text; đã kiểm chứng bằng ảnh render trực tiếp các trang cần thiết (`tr. 1–3, 7–8`).
> - `21313344_111130.pdf` trùng nội dung 100% với `Dầm đôi_cấu trúc truyền động_Đức.pdf` (`DEMAG-DR`).
> - Các trang trong `[W-xx]` do Excel tự ghi (thư mục `Catalogue web/` không tồn tại trên đĩa) được đối chiếu độc lập qua tra cứu web và tách bạch rõ phần xác minh trên web với số trang nội bộ Excel ghi chú.

---

## Tổng hợp độ phủ nguồn (`source-hunter-2`)

| Nhóm mã (`formula_catalog.md`) | Tổng mã | `[TT]` | `[SR]` | `[GD]` | Đã có nguồn/đối chiếu trong `sources_2` | Ghi chú phân công với `source-hunter-1` |
|---|---:|---:|---:|---:|---:|---|
| `F-PA-01..42` (`Params`) | 42 | 8 | 3 | 25 | 36/42 | 6 mã đề bài `[A]` (`F-PA-01,02,06,10,11,12`) thuộc `DEBAI` (`source-hunter-1`); `F-PA-17,18,34` tra chéo `IEC/TCVN` (`hunter-1`) & có đối chiếu ở `KHANH-CAUTRUC`/`SHEVCHENKO` |
| `F-PT-01..48` (`Phu_tai`) | 48 | 18 | 30 | 0 | 48/48 | Công thức vật lý đối chiếu trực tiếp/suy ra từ `KHANH-CAUTRUC`, `SHEVCHENKO`, `CRANE-JP`, `DYN-CRANE`, `ABB-ACS880-CRANE`, `CRANE-RU` |
| `F-CA-01..05` (`Catalogue`) | 5 | 3 | 0 | 2 | 5/5 | `F-CA-02,04,05` đối chiếu web (`SEW-DRN`, `SEW-R`, `SEW-BE`, `ABB-ACS380`, `WEB-TYPICAL`); `F-CA-01,03` là ô chỉ số chọn cấu hình |
| `F-CD-01..14` (`Chon_DC`) | 14 | 2 | 12 | 0 | 14/14 | Suy ra từ điều kiện chọn ĐC (`SHEVCHENKO`, `KHANH-CAUTRUC`), $M_K \propto U^2$ (`QUANG-TDD`/`QUANG-VEC-EN`) và S-curve suy biến |
| `F-TS-01..40` (`Tham_so_DC`) | 40 | 18 | 21 | 1 | 40/40 | 14 CT từ `QUANG-TDD` §6.3.1 & `QUANG-VEC-EN` §6.3.1 (gốc của `DINH-C3`); mạch T từ `QUANG-TDD` §6.1.1.1 & `QUANG-VEC-EN` §6.1.1.1 |
| `F-TB-01..18` (`Thiet_bi`) | 18 | 5 | 13 | 0 | 18/18 | Biến tần/chopper/phanh/hộp số/khí cụ từ `ABB-ACS380`, `ABB-ACS880-CRANE`, `KHANH-CAUTRUC`, `SEW-BE`, `SEW-R`, `WEB-TYPICAL` |
| `F-KT-01..20` (`Kiem_tra`) | 20 | 4 | 15 | 1 | 20/20 | Điều kiện nghiệm thu đối chiếu chuẩn thiết bị và công thức kiểm tra cơ-điện tương ứng |
| **Tổng cộng** | **187** | **58** | **94** | **29** | **181/187 (96.8%)** | 6 mã còn lại là đầu vào đề bài `[A]` thuộc `DEBAI` của `source-hunter-1` (`F-PA-01,02,06,10,11,12`) |

---

## 1. Sheet `Params` (`F-PA-01` .. `F-PA-42`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-PA-01` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $Q = 1x{,}xxx\text{ kg}$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-02` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $m_{nh} = 2xx\text{ kg}$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-03` | `[GD]` | `WEB-TYPICAL` | — | Trolley dead weight typically **10%–15% of Q** (standard electric hoist) to **15%–20% of Q** (open winch); **15% × Q** is standard median baseline. | `m_xc = 1800 kg ≈ 14.73% Q`. Tham khảo web: tính trọng lượng xe con cầu trục dầm đôi (10–20% $Q$) |
| `F-PA-04` | `[SR]` | `KHANH-CAUTRUC` | tr. 50 (PDF tr. 49) | Tổng tải trọng thẳng đứng lên bánh gồm trọng lượng cầu trục/xe con và tải nâng $G + Q$. | Suy ra khối lượng tổng đầy tải $M_\Sigma = Q + m_{nh} + m_{xc}$; cũng dùng trong `SHEVCHENKO` tr. 33 Eq (2.8) |
| `F-PA-05` | `[SR]` | `SHEVCHENKO` | tr. 32 Eq (2.6) | $G_0 = G_B + G_M$ (trọng lượng bản thân không hàng). | Suy ra $m_0 = m_{nh} + m_{xc}$ khi không mang tải $Q$ |
| `F-PA-06` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $h = 1x\text{ m}$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-07` | `[TT]` | `KHANH-CAUTRUC` | tr. 25 (PDF tr. 24) | "g - gia tốc trọng trường bằng 9,81 m/s²" | Hằng số vật lý chuẩn |
| `F-PA-08` | `[TT]` | `CRANE-JP`; `DYN-CRANE` | `CRANE-JP` tr. 1; `DYN-CRANE` tr. 7 (869) | "Angular frequency of free swinging ($\omega = \sqrt{g/l}$)"; "$\omega_1^2 = g/\ell_{cr}$ is the natural frequency of payload pendulations" | Eq (12)-(14) trong `DYN-CRANE`; với $l = h = 12\text{ m}$ |
| `F-PA-09` | `[SR]` | `CRANE-JP`; `DYN-CRANE` | `CRANE-JP` tr. 1; `DYN-CRANE` tr. 7 | $T_p = 2\pi / \omega_p$ (chu kỳ dao động riêng con lắc đơn). | Suy từ định nghĩa $\omega_p = \sqrt{g/h}$; `CRANE-RU` tr. 7 cũng dùng chu kỳ dao động tải $4.13\text{ s}$ |
| `F-PA-10` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $v_{\max} = 0.1x\text{ m/s}$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-11` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $a_{\max} \le 0.5\text{ m/s}^2$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-12` | `[TT]` | `DEBAI` *(hunter-1)* | — | Thuộc đề bài gốc $\rho_{\max} \le 2\text{ m/s}^3$ | Thuộc phạm vi `source-hunter-1` (`DEBAI` tr. 1) |
| `F-PA-13` | `[GD]` | `WEB-TYPICAL`; `SHEVCHENKO` | `SHEVCHENKO` tr. 31 | Đường kính bánh xe xe con cầu trục thường 160–400 mm (với tải ~12.5 tấn, chọn $D_{bx} = 0.25\text{ m}$ và kiểm tra áp lực tiếp xúc ở `F-PT-09`). | Đã kiểm đạt `KT-19` ($k_{bx} = 1.218$) |
| `F-PA-14` | `[GD]` | `WEB-TYPICAL`; `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 51 (PDF tr. 50) | Web: "A coefficient span of **0.015 to 0.02** matches heavy industrial wheel-rail interaction... accounts for flange rubbing, unlevel tracks, and bearing drag combined." | URL tham khảo: `engineeringtoolbox.com` / `voittocrane.com` / `hamiltoncaster.com` (khoảng $w_0 = 0.013\text{–}0.020$; `KHANH-CAUTRUC` tr. 51 tính chi tiết từ $f = 0.0007\text{ m}$, $\mu = 0.01$, $k$ thành bánh) |
| `F-PA-15` | `[GD]` | `WEB-TYPICAL` | — | Hệ số bám bánh thép trên ray thép khô công nghiệp điển hình $\varphi = 0.15\text{–}0.20$ (khô, sạch: $0.20$). | Giả định nhóm `[C]`; đối chiếu thêm `TCVN4244` / `DINH-B4` của `source-hunter-1` |
| `F-PA-16` | `[GD]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `KHANH-CAUTRUC` tr. 19 (PDF tr. 18); `SHEVCHENKO` tr. 31 | `KHANH-CAUTRUC`: Eq (2.11) $\eta_{co} = \eta_1\eta_2\eta_3$, "Hiệu suất các thành phần của các cơ cấu có thể chọn trong khoảng 0,93 ÷ 0,95" (tích 2–3 cấp $\approx 0.85\text{–}0.91$). `SHEVCHENKO`: $\eta_M = 0.8$. | Chọn $\eta = 0.90$ nằm đúng khoảng $0.85\text{–}0.92$ cho hộp giảm tốc bánh răng trụ 3 cấp + ổ đỡ bánh xe |
| `F-PA-17` | `[TT]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `KHANH-CAUTRUC` tr. 17, 115; `SHEVCHENKO` tr. 31, 35 | Tất cả cơ cấu cầu trục làm việc ở chế độ ngắn hạn lặp lại S3; `SHEVCHENKO` tr. 35 dùng động cơ S3 với độ đóng điện (ТВ/ED) = 25% hoặc 40%. | Chuẩn gốc `IEC 60034-1` (`DINH-TC` của `source-hunter-1`); chọn $CD = 40\%$ |
| `F-PA-18` | `[GD]` | `WEB-TYPICAL`; `SHEVCHENKO` | — | Theo chuẩn IEC 60034-1 cho chế độ S3, chu kỳ chuẩn quy ước $T_{ck} = 10\text{ phút} = 600\text{ s}$. | Chi tiết chuẩn IEC thuộc `DINH-TC` (`source-hunter-1`) |
| `F-PA-19` | `[GD]` | `WEB-TYPICAL`; `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 213 | Lưới điện công nghiệp 3 pha hạ áp tại Việt Nam (TCVN) có điện áp dây danh định $U_{\text{lưới}} = 380\text{ V}$. | Giá trị chuẩn lưới công nghiệp VN |
| `F-PA-20` | `[GD]` | `WEB-TYPICAL` | — | Dao động điện áp lưới cho phép $\Delta U = \pm 10\%$ (tức $U_{\min} = 0.9\, U_{\text{lưới}} = 342\text{ V}$). | Khoảng dung sai lưới công nghiệp điển hình $\pm 10\%$ |
| `F-PA-21` | `[TT]` | `SHEVCHENKO`; `KHANH-CAUTRUC` | `SHEVCHENKO` tr. 37, 39; `KHANH-CAUTRUC` tr. 213 | Tần số lưới điện 3 pha $f = 50\text{ Hz}$. | Chuẩn lưới điện 50 Hz |
| `F-PA-22` | `[TT]` | `WEB-TYPICAL`; `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 51 (PDF tr. 50) | Web: "$F_r = f_r \cdot W$" (lực cản lăn tổng cộng bằng hệ số cản tương đương nhân trọng lượng); `KHANH-CAUTRUC` Eq (4.24)–(4.25): $F_n = G_0 w_0$. | $F_c = M_\Sigma g w_0$; khớp `TCVN 4244` bên `source-hunter-1` |
| `F-PA-23` | `[GD]` | `WEB-TYPICAL`; `CRANE-JP`; `SIMOCRANE` | — | Chọn gia tốc đặt vận hành êm $a^* = 0.1\text{ m/s}^2 \le a_{\max} = 0.5\text{ m/s}^2$ để giảm góc lắc tải ($\theta_0 \approx 0.58^\circ$) và chọn được động cơ cỡ nhỏ hơn (`Chon_DC` mục B). | Khoảng gia tốc cầu trục/xe con thực tế thường $0.08\text{–}0.3\text{ m/s}^2$ |
| `F-PA-24` | `[GD]` | `WEB-TYPICAL`; `ABB-ACS880-CRANE` | `ABB-ACS880-CRANE` tr. 353 | Chọn độ giật đặt $\rho^* = 0.4\text{ m/s}^3 \le \rho_{\max} = 2\text{ m/s}^3$ sao cho $T_j = a^*/\rho^* = 0.25\text{ s}$ (bo tròn đầu/cuối ramp S-curve). | Khoảng $T_j$ điển hình cho xe con cầu trục $0.2\text{–}0.5\text{ s}$ |
| `F-PA-25` | `[GD]` | `WEB-TYPICAL`; `SHEVCHENKO` | `SHEVCHENKO` tr. 33 Eq (2.8), tr. 36 Eq (2.18) | Web: "Rotational inertia factor $\phi_{rot}$ typically ranges from **1.10 to 1.25**... **1.05 to 1.15** for traversing (trolley) motions... leave $J_{motor}$ added separately." `SHEVCHENKO` tr. 36 Eq (2.18) dùng $K_\Pi = 1.2$ cộng riêng $J_{\text{đc}}$. | Giá trị $\delta = 1.15$ nằm đúng khoảng $1.10\text{–}1.20$ điển hình cho cơ cấu di chuyển khi $J_{BMot}$ đã cộng riêng |
| `F-PA-26` | `[GD]` | `DEMAG-DR` | `DEMAG-DR` tr. 1–16 | Kết cấu xe con 4 bánh truyền thống có 1 trục (2 bánh) dẫn động và 1 trục (2 bánh) bị động $\Rightarrow k_{\text{dẫn}} = 2/4 = 0.5$. | Thiết kế cơ khí chuẩn 2/4 bánh dẫn động |
| `F-PA-27` | `[GD]` | `SHEVCHENKO` | `SHEVCHENKO` tr. 32–34 | Chu trình làm việc cơ bản gồm 1 hành trình có tải và 1 hành trình không tải ($n_{ht} = 2$ hành trình/chu kỳ). | Giả định chu trình tiêu chuẩn cho tính mô-men đẳng trị |
| `F-PA-28` | `[GD]` | `WEB-TYPICAL` | — | Hệ số an toàn chống trượt bánh-ray tối thiểu $k_{\text{bám},\min} = 1.2$ (thực tế công nghiệp lấy $1.15\text{–}1.25$ tùy có tính gió/dốc hay không). | Giá trị bảo thủ tránh trượt bánh khi khởi động/hãm |
| `F-PA-29` | `[GD]` | `WEB-TYPICAL` | — | Hệ số dự trữ nhiệt tối thiểu $k_{dt,\min} = 1.2$ (bù sai lệch tổn hao PWM biến tần và nhiệt độ môi trường so với S1). | Khoảng dự trữ khi dùng động cơ S1 với biến tần ở chu trình S3 là $1.1\text{–}1.25$ |
| `F-PA-30` | `[GD]` | `WEB-TYPICAL` | — | Hệ số dự trữ quá tải mô-men tối thiểu $k_{\lambda,\min} = 1.2$ (đảm bảo không lật máy khi quá độ sụt áp). | Giá trị an toàn chuẩn trong thiết kế truyền động |
| `F-PA-31` | `[TT]` | `SEW-DRN` | `Excel [W-01] tr.866` | Động cơ SEW DRN71M4 có điện áp định mức $U_N = 400\text{ V}$ (đấu Y, 50 Hz). | Xác minh web trên `sew-eurodrive.com` (380–415 V Star, định mức 400 V / 50 Hz) |
| `F-PA-32` | `[TT]` | `SEW-DRN` | `Excel [W-01] tr.866` | Số hiệu `DRN71M4` chỉ động cơ 4 cực ($2p = 4 \Rightarrow p = 2$ đôi cực, $n_s = 1500\text{ rpm}$). | Xác minh web trên `sew-eurodrive.com` |
| `F-PA-33` | `[GD]` | `WEB-TYPICAL` | — | Web: "Modern low-voltage VFDs utilizing IGBTs boast efficiencies typically ranging between **96% and 98%** (frequently cited around **97%**)." | Dùng $\eta_{inv} = 0.97$ khi ước lượng công suất trả về DC-link |
| `F-PA-34` | `[GD]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 48 (PDF tr. 47) | `KHANH-CAUTRUC` nêu hệ số dự trữ phanh cơ cấu di chuyển $K_H \approx 1.1\div 1.25$ (và `TCVN 4244` của `hunter-1` quy định $k_p = 1.25$ cho cơ cấu di chuyển). | Khớp khoảng $1.1\text{–}1.25$ trong `KHANH-CAUTRUC` |
| `F-PA-35` | `[GD]` | `SIMOCRANE`; `ABB-ACS880-CRANE` | `SIMOCRANE` tr. 98; `ABB-ACS880-CRANE` tr. 43 | Trước khi mở phanh, biến tần cấp mô-men giữ/thử ($M_{hold}/M_N = 1$ bảo thủ, trong khi `ABB-ACS880-CRANE` tr. 43 khuyến nghị `Brake open torque = 50%` hoặc `0%` cho xe con). | Giả định bảo thủ $M_{hold} = M_N$ cho bài toán chọn cỡ phanh không bị trượt khi thử mô-men |
| `F-PA-36` | `[GD]` | `WEB-TYPICAL` | — | Hệ số dự trữ phanh khi thử mô-men trước khi nhả phanh $k_{\text{thử}} = 1.2$. | Giả định an toàn cơ khí để phanh giữ chặt trục khi động cơ thử mô-men $M_{hold}$ |
| `F-PA-37` | `[GD]` | `WEB-TYPICAL` | — | Web: "Core/iron losses generally account for roughly **15% to 25%** of a standard motor's total losses under sinusoidal operation... under PWM VFD can drive toward **30%**." | Chọn $k_{Fe} = 0.30$ để tách $\Delta P_{Fe+cơ+phụ} = 0.3\Sigma\Delta P$ khỏi tổn hao đồng khi hiệu chỉnh $R_s$ |
| `F-PA-38` | `[GD]` | `WEB-TYPICAL`; `ABB-ACS380` | — | Web: "**700V DC**: most common default factory setting for 380V/400V class VFDs" (trên mức chỉnh lưu đỉnh $440\sqrt{2} \approx 622\text{ V}$; với ABB ACS380 ngưỡng giới hạn vận hành chopper có thể lên tới 780 V DC, quá áp 840 V DC). | Giả định bảo thủ $U_{chop} = 700\text{ V}$ cho lưới 380 V (dư địa tính $R_{up} = U_{chop}^2/P_{dc}$ an toàn hơn lấy 780 V) |
| `F-PA-39` | `[TT]` | `SEW-R` | `Excel [W-06]` | Hộp giảm tốc bánh răng trụ 3 cấp SEW `R87` có tỷ số truyền thực tế chuẩn catalogue $i = 155.34$. | Xác minh web: SEW R87 ratio `155.34` (3-stage helical, exact $869913/5600$) |
| `F-PA-40` | `[GD]` | `WEB-TYPICAL` | — | Tỷ lệ tải treo dồn về một phía ray khi móc lệch tâm $k_{\text{lệch}} = 0.6$ (lệch 60/40, bảo thủ hơn đối xứng 50/50). | Giả định bảo thủ theo vị trí lệch nhỏ của móc trên dầm xe con |
| `F-PA-41` | `[GD]` | `WEB-TYPICAL` | — | Web (DIN 15070 / FEM 1.001): áp lực đường tiếp xúc cơ bản cho phép $p_{zul}$ với thép bánh/ray chuẩn ($R_m \approx 590\text{ N/mm}^2$) nằm khoảng **$5.0 \text{–} 5.6\text{ N/mm}^2$** (các loại thép hợp kim cao đạt 6.5–7.5 $\text{N/mm}^2$). | Xác minh từ công thức DIN 15070 ($R \le p_{zul} c_2 c_3 d_1 (k - 2r_1)$) |
| `F-PA-42` | `[GD]` | `WEB-TYPICAL` | — | Ray đầu phẳng công nghiệp bề rộng đỉnh ~45 mm (như ray P18/P24 hoặc DIN A45) trừ bán kính lượn hai mép $2r_1 \approx 5\text{ mm}$ còn bề rộng tiếp xúc hữu ích $b_{hd} = 40\text{ mm}$. | Khớp khái niệm $(k - 2r_1)$ trong chuẩn DIN 15070 |

---

## 2. Sheet `Phu_tai` (`F-PT-01` .. `F-PT-48`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-PT-01` | `[TT]` | `KHANH-CAUTRUC` | tr. 48 (PDF tr. 47) Eq (4.7) | Tương đương $V = \omega_{bx} \cdot D_k / 2 \Rightarrow \omega_{bx} = 2 v_{\max}/D_{bx}$ | Từ liên hệ vận tốc dài và tốc độ góc bánh xe |
| `F-PT-02` | `[TT]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `KHANH-CAUTRUC` tr. 48 Eq (4.7) | $n_k = \dfrac{60 V_n}{\pi D_k} = \dfrac{60\,\omega_{bx}}{2\pi}$ | Quy đổi rad/s sang vg/ph |
| `F-PT-03` | `[TT]` | `KHANH-CAUTRUC`; `WEB-TYPICAL` | `KHANH-CAUTRUC` tr. 51 Eq (4.24)–(4.25) | $F_n = G_0 w_0 = M_\Sigma g w_0$ | Khớp `F-PA-22` và `engineeringtoolbox.com` ($F_r = f_r W$) |
| `F-PT-04` | `[SR]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `SHEVCHENKO` tr. 32 Eq (2.6) | $F_{c,0} = m_0 g w_0$ | Áp dụng cùng công thức `F-PT-03` cho trường hợp không tải $m_0$ |
| `F-PT-05` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 19 Eq (2.7), tr. 48 Eq (4.7) | Eq (4.7): $V_n = \dfrac{102 P \eta_c}{F_n} \Rightarrow P_{\text{tĩnh}} = \dfrac{F_c v_{\max}}{\eta}$ (trong SI: W, N, m/s) | Đổi đơn vị kG·m/s (chia 102 để ra kW) sang SI (W) |
| `F-PT-06` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 50 | Tải trọng bám trên các bánh dẫn bằng tỷ lệ tải $k_{\text{dẫn}} M_\Sigma g$ nhân hệ số bám $\varphi$ | Định luật ma sát Coulomb giới hạn lực kéo không trượt $F_{\text{bám}} = \varphi k_{\text{dẫn}} M_\Sigma g$ |
| `F-PT-07` | `[SR]` | `CRANE-ID` | `CRANE-ID` tr. 6 | Phân bố tải đều lên 4 bánh xe: $R_{tb} = M_\Sigma g / 4$ | Tĩnh học chia đều 4 bánh |
| `F-PT-08` | `[SR]` | `WEB-TYPICAL` | — | Tải bánh lớn nhất khi tải treo lệch về 1 ray với hệ số $k_{\text{lệch}}$ chia lên 2 bánh cùng phía: $R_{\max} = [k_{\text{lệch}}(Q+m_{nh}) + 0.5 m_{xc}]g/2$ | Khung xe con đối xứng (50% mỗi ray), tải treo dồn $k_{\text{lệch}} = 0.6$ |
| `F-PT-09` | `[SR]` | `WEB-TYPICAL` | — | Web (DIN 15070 / FEM 1.001): "$R \le p_{zul} \cdot c_2 \cdot c_3 \cdot d_1 \cdot (k - 2r_1)$" | Rút gọn với $c_2 = c_3 = 1$, $d_1 = 1000 D_{bx}$, $(k-2r_1) = b_{hd}$ cho $R_{cp} = p_{cp} (1000 D_{bx}) b_{hd}$ |
| `F-PT-10` | `[SR]` | `WEB-TYPICAL` | — | Hệ số dự trữ bánh xe $k_{bx} = R_{cp}/R_{\max} \ge 1$ | Suy trực tiếp từ điều kiện $R_{\max} \le R_{cp}$ của DIN 15070 |
| `F-PT-11` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.7) | "Розрахуємо коефіцієнт приведення: $\rho = \dfrac{D_k}{2 i_p}$" | Ký hiệu Excel là $k_{qđ} = D_{bx}/(2 i_{\text{thực}})$ |
| `F-PT-12` | `[SR]` | `SHEVCHENKO` | tr. 33 Eq (2.7) | Từ $v = \rho\,\omega_m \Rightarrow \omega_m = v_{\max}/k_{qđ}$ | Quan hệ động học chuẩn truyền động quay–tịnh tiến |
| `F-PT-13` | `[SR]` | `KHANH-CAUTRUC` | tr. 19 Eq (2.8), tr. 48 Eq (4.7) | $n_m = \dfrac{60\,\omega_m}{2\pi}$ | Quy đổi rad/s sang vg/ph |
| `F-PT-14` | `[TT]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `KHANH-CAUTRUC` tr. 17 Eq (2.3), tr. 19 Eq (2.9); `SHEVCHENKO` tr. 32 Eq (2.5) | `KHANH-CAUTRUC`: $M_c = F_n \frac{D_k}{2}$, $M^{dc} = \frac{M_c}{i\eta} \Rightarrow M_c = \frac{F_c k_{qđ}}{\eta}$ | Quy đổi mô-men cản tĩnh đầy tải về trục động cơ |
| `F-PT-15` | `[TT]` | `SHEVCHENKO` | tr. 32 Eq (2.6) | $M_{st2} = \dfrac{F_{c,0} D_k}{2 i_p \eta_M} = \dfrac{F_{c,0} k_{qđ}}{\eta}$ | Quy đổi mô-men cản tĩnh không tải về trục động cơ |
| `F-PT-16` | `[TT]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `KHANH-CAUTRUC` tr. 25 Eq (2.28), (2.31); `SHEVCHENKO` tr. 33 Eq (2.8) | $J_0 = \sum m_x v_x^2 / \omega_0^2$; `SHEVCHENKO` Eq (2.8) nhân hệ số $K_z$ kể quán tính truyền động: $J_{\text{tải}} = \delta M_\Sigma k_{qđ}^2$ | Ghi chú: ô này không chia $\eta$ (xem Nghi vấn #3 `formula_catalog.md`) |
| `F-PT-17` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.9) | $J_{\text{tải},0} = \delta m_0 k_{qđ}^2$ | Tương tự `F-PT-16` cho trạng thái không tải |
| `F-PT-18` | `[SR]` | `ABB-ACS880-CRANE`; `CRANE-RU` | `ABB-ACS880-CRANE` tr. 353 | Quỹ đạo S-curve đối xứng có độ dốc gia tốc tăng tuyến tính với độ giật $\rho^*$: $T_j = a^*/\rho^*$ | Tích phân $\int_0^{T_j} \rho^*\,dt = a^*$ |
| `F-PT-19` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Vận tốc đạt được sau 2 đoạn jerk ($2 T_j$) khi không có đoạn gia tốc hằng ($T_a = 0$): $v_{\lim} = a^* T_j = (a^*)^2/\rho^*$ | Điều kiện phân biệt profile 7 đoạn ($v_{\max} > v_{\lim}$) và 5 đoạn |
| `F-PT-20` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Từ $v_{\max} = a^*(T_j + T_a) \Rightarrow T_a = v_{\max}/a^* - T_j$ | Thời gian đoạn gia tốc không đổi của S-curve 7 đoạn |
| `F-PT-21` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Tổng thời gian pha tăng tốc gồm 2 đoạn jerk đầu/cuối và 1 đoạn gia tốc hằng: $t_{acc} = 2 T_j + T_a$ | Đối xứng cho pha giảm tốc |
| `F-PT-22` | `[SR]` | `KHANH-CAUTRUC` | tr. 28 (PDF tr. 27) | Quãng đường tăng tốc với profile vận tốc đối xứng quanh trung điểm $v_{\max}/2$: $s_{acc} = v_{\max} t_{acc}/2$ | Diện tích dưới đường $v(t)$ đối xứng lẻ quanh $(t_{acc}/2, v_{\max}/2)$ |
| `F-PT-23` | `[SR]` | `WEB-TYPICAL` | — | Tính tích phân giải tích $\int_0^{t_{acc}} a^2(t)\,dt = 2\int_0^{T_j} (\rho^* t)^2 dt + (a^*)^2 T_a = (a^*)^2(\frac{2}{3}T_j + T_a) \Rightarrow f_2 = \frac{2T_j/3 + T_a}{t_{acc}}$ | Suy toán học trực tiếp từ hàm $a(t)$ hình thang đối xứng |
| `F-PT-24` | `[TT]` | `CRANE-JP`; `DYN-CRANE` | `CRANE-JP` tr. 3 Eq (9)' | `CRANE-JP` Eq (9)': khi gia tốc $u_\alpha = a^*$ không đổi, góc lệch cân bằng tựa tĩnh $\theta_0 = u_\alpha/g$ (dạng chính xác lực quán tính–trọng lực là $\tan\theta_0 = a^*/g$) | $\theta_0 = \arctan(a^*/g)\cdot 180^\circ/\pi$ |
| `F-PT-25` | `[SR]` | `SHEVCHENKO`; `KHANH-CAUTRUC` | `SHEVCHENKO` tr. 33 Eq (2.11), tr. 36 Eq (2.18); `KHANH-CAUTRUC` tr. 19 Eq (2.9) | $M_{\text{đg}} = \dfrac{\delta M_\Sigma a^* k_{qđ}}{\eta} + \dfrac{J_{BMot} a^*}{k_{qđ}}$ | Kết hợp quán tính tải quy đổi chia $\eta$ (khi kéo) và quán tính nội tại $J_{BMot}$ đặt ngay trên trục động cơ |
| `F-PT-26` | `[SR]` | `SHEVCHENKO` | tr. 33 Eq (2.13), tr. 36 Eq (2.18) | $M_{\text{đg},0} = \dfrac{\delta m_0 a^* k_{qđ}}{\eta} + \dfrac{J_{BMot} a^*}{k_{qđ}}$ | Tương tự `F-PT-25` khi không tải $m_0$ |
| `F-PT-27` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.11) | "$M_{\Pi 1} = M_{CT1} + J_{\Sigma 1}\varepsilon$" | $M_{\max} = M_c + M_{\text{đg}}$ khi tăng tốc đầy tải |
| `F-PT-28` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.12) | "$M_{\Gamma 1} = M_{CT1} - J_{\Sigma 1}\varepsilon$" | $M_h = M_c - M_{\text{đg}}$ khi giảm tốc đầy tải |
| `F-PT-29` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.13) | "$M_{\Pi 2} = M_{CT2} + J_{\Sigma 2}\varepsilon$" | $M_{\max,0} = M_{c,0} + M_{\text{đg},0}$ |
| `F-PT-30` | `[TT]` | `SHEVCHENKO` | tr. 33 Eq (2.14) | "$M_{\Gamma 2} = M_{CT2} - J_{\Sigma 2}\varepsilon$" | $M_{h,0} = M_{c,0} - M_{\text{đg},0}$ ($< 0$: hãm tái sinh) |
| `F-PT-31` | `[TT]` | `SHEVCHENKO` | tr. 32 Eq (2.2) | Thời gian làm việc trong chu kỳ $\Sigma t_{lv} = CD \cdot T_{ck}$ | Khớp định nghĩa hệ số đóng điện S3 (ED% / ПВ%) |
| `F-PT-32` | `[TT]` | `SHEVCHENKO` | tr. 32 Eq (2.4) | Thời gian nghỉ trong chu kỳ $\Sigma t_0 = T_{ck} - \Sigma t_{lv}$ | Phần bù chu kỳ S3 |
| `F-PT-33` | `[SR]` | `SHEVCHENKO` | tr. 32–34 | Chia đều tổng thời gian đóng điện cho $n_{ht} = 2$ hành trình: $t_{ht} = \Sigma t_{lv}/n_{ht}$ | Giả định thời gian hành trình đi (có tải) = về (không tải) |
| `F-PT-34` | `[TT]` | `SHEVCHENKO` | tr. 32 Eq (2.3) | "$t_{\text{уст}} = t_{\text{ц}} - t_{\Pi} - t_{\Gamma}$" | $t_{\text{đều}} = t_{ht} - 2 t_{acc}$ |
| `F-PT-35` | `[SR]` | `KHANH-CAUTRUC` | tr. 28 | Quãng đường chạy gồm 2 đoạn tăng/giảm tốc ($2 \cdot \frac{1}{2}v_{\max}t_{acc}$) và đoạn chạy đều ($v_{\max}t_{\text{đều}}$): $L_{ht} = v_{\max}(t_{\text{đều}} + t_{acc})$ | Diện tích hình thang vận tốc theo thời gian |
| `F-PT-36` | `[SR]` | `SHEVCHENKO` | tr. 34 Eq (2.15) | Khai triển $\int_0^{t_{ht}} (M_c + M_{\text{đg}}(t))^2 dt$: số hạng chéo $+2M_c M_{\text{đg}}$ (tăng tốc) và $-2M_c M_{\text{đg}}$ (giảm tốc) triệt tiêu, còn $M_c^2 t_{ht} + 2 t_{acc} M_{\text{đg}}^2 f_2$ | Tổng quát hóa công thức (2.15) của `SHEVCHENKO` cho profile S-curve (thay $1$ bằng $f_2$) |
| `F-PT-37` | `[SR]` | `SHEVCHENKO` | tr. 34 Eq (2.15) | Tương tự `F-PT-36` cho hành trình không tải: $\Sigma M^2 t_{,0} = M_{c,0}^2 t_{ht} + 2 t_{acc} M_{\text{đg},0}^2 f_2$ | Cho nửa chu trình về không tải |
| `F-PT-38` | `[TT]` | `SHEVCHENKO` | tr. 34 Eq (2.15) | $M_{e\text{ТВ}} = \sqrt{\dfrac{\Sigma M_i^2 t_i}{\Sigma t_{lv}}}$ (công thức căn bậc hai trung bình bình phương mô-men trên tổng thời gian có điện, gộp cả có tải và không tải) | $M_{\text{đt}} = \sqrt{(\Sigma M^2 t + \Sigma M^2 t_{,0})/\Sigma t_{lv}}$ |
| `F-PT-39` | `[TT]` | `SHEVCHENKO` | tr. 34 Eq (2.17) | "$P_{\text{ном}} = M_{e\text{ТВ}} \cdot \omega$" | $P_{\text{đt}} = M_{\text{đt}} \cdot \omega_m$ |
| `F-PT-40` | `[SR]` | `SHEVCHENKO` | tr. 34–35 | Nhân công suất đẳng trị với hệ số dự trữ nhiệt $k_{dt,\min}$: $P_{N,yc} = k_{dt,\min} P_{\text{đt}}/1000$ | Bảo đảm động cơ S1 dư nhiệt khi chạy S3 qua biến tần |
| `F-PT-41` | `[SR]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `SHEVCHENKO` tr. 35 | Mô-men định mức phải lớn hơn mô-men tĩnh cản lớn nhất ở đoạn chạy đều kéo dài (~117 s): $M_{N,yc} = M_c$ | Tránh quá tải kéo dài trong pha chạy đều |
| `F-PT-42` | `[SR]` | `KHANH-CAUTRUC`; `SHEVCHENKO` | `SHEVCHENKO` tr. 39 | Mô-men tới hạn khi sụt áp lưới phải thắng mô-men đỉnh tăng tốc $M_{\max}$ với hệ số an toàn $k_{\lambda,\min}$: $M_{K,yc} = k_{\lambda,\min} M_{\max}$ | Điều kiện quá tải ngắn hạn |
| `F-PT-43` | `[SR]` | `SHEVCHENKO` | tr. 32–34 | Bảng 7 pha của 1 chu kỳ S3-40% (3 pha tiến đầy + 3 pha lùi không + nghỉ) và quy ước góc phần tư I/II/III/IV theo dấu $(M, \omega)$ | Khớp định nghĩa 4 góc phần tư truyền động (`TBD-HUE` tr. 46: II/IV là hãm tái sinh) |
| `F-PT-44` | `[SR]` | `QUANG-DKS` | tr. 3–5 | Rời rạc hóa trục thời gian $t_k = k\Delta t$ | Biểu diễn tín hiệu thời gian rời rạc chuẩn |
| `F-PT-45` | `[SR]` | `ABB-ACS880-CRANE`; `CRANE-RU` | `ABB-ACS880-CRANE` tr. 353 | Hàm gia tốc $a(t)$ từng đoạn tuyến tính theo S-curve 7 đoạn đối xứng (tăng tốc $[0, t_{acc}]$ và giảm tốc đối xứng âm sau $T_{\text{hiển thị}}$) | Khớp đồ thị S-curve `23.16..23.19` trong `ABB-ACS880-CRANE` |
| `F-PT-46` | `[SR]` | `WEB-TYPICAL` | — | Tích phân số quy tắc hình thang: $v_k = \max(0, v_{k-1} + \frac{a_k + a_{k-1}}{2}\Delta t)$ | Giải tích số tiêu chuẩn |
| `F-PT-47` | `[SR]` | `SHEVCHENKO`; `ABB-ACS880-CRANE` | `SHEVCHENKO` tr. 33; `ABB-ACS880-CRANE` tr. 43 | Khi chạy: $M(t_k) = M_c + M_{\text{đg}} a(t_k)/a^*$; khi dừng ($v<10^{-4}, a=0, t>0$): phanh cơ đóng, $M = 0$ | Khớp logic đóng phanh cơ khi tốc độ về 0 |
| `F-PT-48` | `[SR]` | `SHEVCHENKO`; `ABB-ACS880-CRANE` | `SHEVCHENKO` tr. 33; `ABB-ACS880-CRANE` tr. 43 | Tương tự `F-PT-47` cho trường hợp không tải ($M_{c,0}, M_{\text{đg},0}$) | Cho phép vẽ so sánh hai đường cong mô-men |

---

## 3. Sheet `Catalogue` (`F-CA-01` .. `F-CA-05`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-CA-01` | `[GD]` | — | — | Chỉ số chọn cấu hình động cơ ứng viên ($\text{sel}_{\text{mot}} = 2 \rightarrow \text{DRN71M4}$). | Quyết định thiết kế từ bảng so sánh `Chon_DC` |
| `F-CA-02` | `[TT]` | `SEW-DRN` | `Excel [W-01] tr.866, [W-02] tr.25` | Tra web xác nhận đầy đủ thông số 4 động cơ 4 cực 400 V / 50 Hz: `DRN71MS4` (0.25 kW, 1405 rpm, 1.70 Nm, 0.72 A, 73.5%), `DRN71M4` (0.37 kW, 1415 rpm, 2.50 Nm, 1.02 A, $\cos\varphi=0.66$, 77.3%, $M_A/M_N=2.8$, $\lambda_K=2.8$), `DRN80MK4` (0.55 kW, 1435 rpm, 3.65 Nm, 1.29 A, 80.8%), `DRN80M4` (0.75 kW, 1440 rpm, 4.95 Nm, 1.75 A, 82.9%). Quán tính `0.00262 kg·m²` khớp `DRN80M4` kèm quạt đà/tùy chọn (`J_Mot + J_Z` = $26.2\times 10^{-4}\text{ kg·m}^2$); gán chung cho 4 khung là giả định cận trên `[C]`. | URL: `https://www.sew-eurodrive.com` (lưu ý: `DRN71M4` + phanh `BE05` chuẩn trên web có $J_{B\text{-Mot}} = 0.000844\text{ kg·m}^2$; Excel lấy $0.00262\text{ kg·m}^2$ làm cận trên bảo thủ) |
| `F-CA-03` | `[GD]` | — | — | Chỉ số chọn cấu hình biến tần ($\text{sel}_{\text{inv}} = 1 \rightarrow \text{ACS380-04xS-01A8-4}$). | Quyết định thiết kế từ `Thiet_bi` |
| `F-CA-04` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.12, tr.24; [W-08]` | Tra web `3AXD50000029274` xác nhận cho `ACS380-04xx-01A8-4` (Frame R0, 380–480 V): $I_N=1.8\text{ A}$, $I_{Hd}=1.2\text{ A}$, $P_{Hd}=0.37\text{ kW}$, $I_{\max}=2.2\text{ A}$, $R_{\min}=98.8\,\Omega$ (làm tròn $99\,\Omega$), $R_{\max}=933.3\,\Omega$ ($933\,\Omega$), cầu chì gG **4 A** (`OFAF000H4`) / 6 A cho các mã lớn hơn (`OFAF000H6`). Ghi chú web: $P_{BRcont}$ của `01A8-4` ghi 0.4 kW (Excel ghi 0.37 kW tương đương $P_{Hd}$). | URL: `https://library.abb.com/en/document/3AXD50000029274/acs380-drives-hardware-manual` |
| `F-CA-05` | `[TT]` | `SEW-BE`; `SEW-R`; `ABB-ACS380`; `WEB-TYPICAL` | `Excel [W-06], [W-07], [W-09]` | Tra web xác nhận: (1) Phanh `SEW BE1` có $M_{B\max} = 10\text{ Nm}$ với các cấp lò xo **10 / 7.0 (lò xo xanh) / 5.0 Nm (lò xo trắng/chuẩn giảm)**; (2) Hộp giảm tốc `SEW R87` có $M_{a\max} = 1550\text{ Nm}$; (3) Điện trở `Danotherm CBH 360 CT 406 210R` có điện trở $210\,\Omega$, công suất $200\text{ W}$ (tản nhiệt tự nhiên). | URLs: `https://www.sew-eurodrive.com` ; `danotherm.com` (`CBH 360 CT 406 210R`) |

---

## 4. Sheet `Chon_DC` (`F-CD-01` .. `F-CD-14`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-CD-01` | `[SR]` | `SHEVCHENKO` | tr. 34–35 | Liên kết 3 giá trị yêu cầu và dữ liệu nhãn máy để chọn động cơ | Tổng hợp đầu vào chọn máy |
| `F-CD-02` | `[SR]` | `SHEVCHENKO` | tr. 34–35 | Điều kiện phát nhiệt $P_N \ge P_{N,yc}$ | Kiểm chứng khả năng tản nhiệt dài hạn |
| `F-CD-03` | `[SR]` | `SHEVCHENKO` | tr. 35 | Điều kiện mô-men định mức $M_N \ge M_{N,yc} = M_c$ | Bảo đảm động cơ không quá tải ở đoạn chạy đều |
| `F-CD-04` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159 Eq (6.11)–(6.12); `SHEVCHENKO` tr. 39 | Từ mạch thay thế hình T, mô-men điện từ và mô-men tới hạn tỷ lệ với bình phương điện áp nguồn ($M_K \propto U^2$); khi điện áp giảm xuống $U_{\min} = U_{\text{lưới}}(1-\Delta U)$, ta có $M_K(-10\%) = \lambda_K (U_{\min}/U_N)^2 M_N$ | Xét trường hợp bất lợi nhất sụt áp lưới 380 V xuống −10% |
| `F-CD-05` | `[SR]` | `SHEVCHENKO` | tr. 39 | Kiểm tra khả năng quá tải ngắn hạn khi tăng tốc ở lưới yếu: $M_K(-10\%) \ge M_{K,yc}$ | Đảm bảo không lật máy khi kéo tải ở lưới −10% |
| `F-CD-06` | `[SR]` | `SHEVCHENKO` | tr. 35 | Chọn ứng viên thỏa đồng thời cả 3 điều kiện ($c_1 \land c_2 \land c_3$) có $P_N$ nhỏ nhất (`DRN71M4`, 0.37 kW) | Nguyên tắc tối ưu kinh tế–kỹ thuật |
| `F-CD-07` | `[SR]` | `SHEVCHENKO` | tr. 35 | Tỷ số dự trữ nhiệt $k_{dt} = 1000 P_N / P_{\text{đt}} \ge k_{dt,\min}$ | Tương đương `F-CD-02` ở dạng tỷ số không thứ nguyên |
| `F-CD-08` | `[SR]` | `SHEVCHENKO` | tr. 35, 39 | Tỷ số dự trữ quá tải $k_\lambda = M_K(-10\%) / M_{\max} \ge k_{\lambda,\min}$ | Tương đương `F-CD-05` ở dạng tỷ số |
| `F-CD-09` | `[SR]` | `KHANH-CAUTRUC` | tr. 16 | Hệ số mang tải chạy đều $M_c / M_N \le 1$ (trong `KHANH-CAUTRUC` tr. 16 nêu phụ tải trung bình động cơ cầu trục đạt $60\text{–}70\%$; ở đây $75\%$) | Đo lường mức tận dụng mô-men động cơ |
| `F-CD-10` | `[TT]` | `KHANH-CAUTRUC` | tr. 48 Eq (4.10) | "$i_M = \dfrac{n_{dc}}{n_k} = \dfrac{\omega_N}{\omega_{bx}}$" | Kiểm tra độ phù hợp của $i_{\text{thực}} = 155.34$ với tốc độ định mức từng ứng viên |
| `F-CD-11` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Giữ cố định $T_j = a^*/\rho^* = 0.25\text{ s} \Rightarrow \rho^* = 4 a^*$ khi khảo sát độ nhạy | Khảo sát một tham số biến thiên theo $a^*$ |
| `F-CD-12` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Nếu $(a^*)^2/\rho^* < v_{\max}$: S-curve 7 đoạn cho $t_{acc} = v_{\max}/a^* + a^*/\rho^*$; nếu $\ge v_{\max}$: suy biến tam giác 5 đoạn ($T_a = 0$), $\frac{1}{2}\rho^* T_j^2 \cdot 2 = v_{\max} \Rightarrow t_{acc} = 2\sqrt{v_{\max}/\rho^*}$ | Điều kiện chuyển đổi 7 đoạn ↔ 5 đoạn khi $a^*$ lớn (vd $a^* = 0.45\text{ m/s}^2$) |
| `F-CD-13` | `[SR]` | `SHEVCHENKO` | tr. 33 Eq (2.11) | Trong chế độ suy biến 5 đoạn, gia tốc đỉnh thực tế chỉ đạt $a_{\text{peak}} = \rho^* T_j = \sqrt{v_{\max}\rho^*}$, nên dùng $\min(a^*, \sqrt{v_{\max}\rho^*})$ để tính $M_{\max}(a^*)$ | Lưu ý trong Excel: viết cứng `0.00262` (Nghi vấn #4 `formula_catalog.md`) |
| `F-CD-14` | `[TT]` | `SHEVCHENKO` | tr. 35 | Chọn ứng viên nhỏ nhất theo thứ tự $P_N$ tăng dần thỏa cả 3 điều kiện ứng với từng mức $a^*$ | Cho thấy giảm $a^*$ từ $0.45 \rightarrow 0.10\text{ m/s}^2$ hạ cỡ ĐC từ `DRN80M4` (0.75 kW) xuống `DRN71M4` (0.37 kW) |

---

## 5. Sheet `Tham_so_DC` (`F-TS-01` .. `F-TS-40`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-TS-01` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN`; `SHEVCHENKO` | `QUANG-TDD` tr. 179; `QUANG-VEC-EN` tr. 207; `SHEVCHENKO` tr. 39 | $U_{ph} = U_N/\sqrt{3}$ (đấu sao Y); thông số nhãn máy $I_N, n_N, \cos\varphi, M_N, \lambda_K$ | Khớp `SEW-DRN` |
| `F-TS-02` | `[TT]` | `SHEVCHENKO`; `QUANG-TDD` | `SHEVCHENKO` tr. 39 Eq (2.21); `QUANG-TDD` tr. 178 | $\omega_s = 2\pi f$ | Tần số góc lưới điện |
| `F-TS-03` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.62); `QUANG-VEC-EN` tr. 207 Eq (6.63) | Tốc độ đồng bộ từ số đôi cực $p$ và tần số $f$: $N_s = 60 f / p$ | Khớp thuật ngữ $z_p n_N / 60 = f_N$ khi không trượt |
| `F-TS-04` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 177 (bước 1); `QUANG-VEC-EN` tr. 205–206 | Công suất tác dụng đầu vào 3 pha $P_{e,n} = 3 U_{Pha} I_{Pha} \cos\varphi$ | Chú ý: bản gốc của Quang ghi $P_N = 3U_{Pha}I_{Pha}\cos\varphi$ (bỏ qua tổn hao stator & lõi) |
| `F-TS-05` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 177 (bước 3); `QUANG-VEC-EN` tr. 205–206 | "$Z_N = U_{Pha} / I_{Pha}$" | Tổng trở pha danh định |
| `F-TS-06` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159, 178 Eq (6.62) | Từ $\omega_{rN} = 2\pi(f_N - \frac{z_p n_N}{60})$ và $s = (\omega_s - \omega)/\omega_s \Rightarrow s_n = (N_s - N_n)/N_s$ | Hệ số trượt định mức |
| `F-TS-07` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 177 (bước 4); `QUANG-VEC-EN` tr. 206 (bước 4) | "$R_r \approx s Z_N$" | Ước lượng sơ bộ điện trở rotor |
| `F-TS-08` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.60); `QUANG-VEC-EN` tr. 206 Eq (6.61) | "$\hat{I}_{sdN} \approx \sqrt{2} I_N \sqrt{1 - \cos\varphi}$" | Biên độ dòng tạo từ thông định mức |
| `F-TS-09` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.61); `QUANG-VEC-EN` tr. 207 Eq (6.62) | "$\hat{I}_{sqN} \approx \sqrt{2 I_N^2 - \hat{I}_{sdN}^2}$" | Biên độ dòng tạo mô-men định mức |
| `F-TS-10` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.62); `QUANG-VEC-EN` tr. 207 Eq (6.63) | "$\omega_{rN} = 2\pi \left(f_N - \dfrac{z_p n_N}{60}\right)$" | Tần số góc trượt (ký hiệu $\omega_{rN}$ trong sách, $\omega_{sl,n}$ trong Excel) |
| `F-TS-11` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.63); `QUANG-VEC-EN` tr. 207 Eq (6.64) | "$T_r = \dfrac{\hat{I}_{sqN}}{\omega_{rN} \hat{I}_{sdN}}$" | Hằng số thời gian rotor |
| `F-TS-12` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 179 Eq (6.64); `QUANG-VEC-EN` tr. 208 Eq (6.65) | "$X_\sigma \approx \left(\sin\varphi - \cos\varphi \dfrac{\hat{I}_{sdN}}{\hat{I}_{sqN}}\right)\dfrac{U_N}{\sqrt{3} I_N}$" | Điện kháng tản tổng; $\sin\varphi = \sqrt{1-\cos^2\varphi}$ |
| `F-TS-13` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 179 Eq (6.65); `QUANG-VEC-EN` tr. 208 Eq (6.66) | "$X_h \approx \dfrac{\sqrt{2} U_N}{\sqrt{3} \hat{I}_{sdN}} - X_\sigma$" | Điện kháng chính stator (ký hiệu $X_h$ trong sách, $X_s$ trong Excel) |
| `F-TS-14` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 179 Eq (6.66); `QUANG-VEC-EN` tr. 208 Eq (6.67) | "$R_s \approx R_r \approx \dfrac{\omega_{rN}}{2\pi f_N} \dfrac{\hat{I}_{sdN}}{\hat{I}_{sqN}} X_h$" | Ước lượng điện trở stator |
| `F-TS-15` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 179 Eq (6.67); `QUANG-VEC-EN` tr. 208 Eq (6.68) | "$\sigma \approx \dfrac{X_\sigma}{X_h}$" | Hệ số tản toàn phần |
| `F-TS-16` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 180 Eq (6.68); `QUANG-VEC-EN` tr. 208 Eq (6.69) | "$T_s = \dfrac{L_s}{R_s} \approx \dfrac{X_h}{2\pi f_N R_s}$" | Thay Eq (6.66) vào cho $T_s \equiv T_r$ (hệ quả phép xấp xỉ) |
| `F-TS-17` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 180; `QUANG-VEC-EN` tr. 208 | Theo định nghĩa hằng số thời gian rotor $T_r = L_r / R_r \Rightarrow L_r = T_r R_r$ | Bổ sung từ tham số mạch đẳng trị |
| `F-TS-18` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 179; `QUANG-VEC-EN` tr. 208 | Từ $X_h \approx \omega_s L_s \Rightarrow L_s = X_s / \omega_s$ | Điện cảm stator |
| `F-TS-19` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 160 Eq (6.14); `QUANG-VEC-EN` tr. 189 Eq (6.14) | Từ $\sigma = 1 - \dfrac{L_m^2}{L_s L_r} \Rightarrow L_m = \sqrt{L_s L_r (1 - \sigma)}$ | Suy trực tiếp bằng biến đổi đại số từ Eq (6.14) |
| `F-TS-20` | `[SR]` | `WEB-TYPICAL` | — | Định nghĩa hiệu suất máy điện $\eta_{\text{đc}} = P_N / P_1 \Rightarrow \Sigma\Delta P = P_1 - P_N = P_N/\eta_{\text{đc}} - P_N$ | Cân bằng công suất chuẩn động cơ KĐB |
| `F-TS-21` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159 Eq (6.12) | Từ mạch rotor ở chế độ xác lập, công suất điện từ $P_{em} = 3(I_r')^2 \frac{R_r'}{s}$, công suất cơ $P_{\text{cơ}} = (1-s)P_{em}$, tổn hao đồng rotor $\Delta P_{Cu2} = s P_{em} \Rightarrow \Delta P_{Cu2} = \frac{s}{1-s} P_N$ (bỏ qua $\Delta P_{\text{cơ}}$) | Giải thích được sai lệch nhỏ đã nêu ở Nghi vấn #5 `formula_catalog.md` |
| `F-TS-22` | `[SR]` | `WEB-TYPICAL` | — | Tách tổn hao sắt + cơ + phụ bằng tỷ lệ $k_{Fe} = 0.3$: $\Delta P_{Cu1} = \Sigma\Delta P(1 - k_{Fe}) - \Delta P_{Cu2}$ | Suy từ cân bằng tổn hao $\Sigma\Delta P = \Delta P_{Cu1} + \Delta P_{Cu2} + \Delta P_{Fe+cơ+phụ}$ |
| `F-TS-23` | `[SR]` | `WEB-TYPICAL` | — | Định luật Joule 3 pha: $\Delta P_{Cu1} = 3 I_{ph}^2 R_s \Rightarrow R_{s,\text{hc}} = \Delta P_{Cu1}/(3I_{ph}^2)$ | Giá trị $R_{s,\text{hc}} = 17.25\,\Omega$ hợp lý cho động cơ nhỏ $0.37\text{ kW}$ |
| `F-TS-24` | `[GD]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 160 | Sách nêu: "Để có thể nhận dạng được, ta thường phải giả thiết $L_{r\sigma} = L_{s\sigma} = L_\sigma$." Nhóm dùng Excel Solver tối ưu $(R_r', L_\sigma, L_m)$ để khớp 4 chỉ số nhãn máy $(I_N, \cos\varphi, M_N, \lambda_K)$ | Ý tưởng chia đều $L_{s\sigma} = L_{r\sigma} = L_\sigma$ lấy từ `QUANG-TDD` tr. 160; thuật toán Solver là công cụ tối ưu số của nhóm |
| `F-TS-25` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN`; `SHEVCHENKO` | `QUANG-TDD` tr. 159–160 Hình 6.2; `SHEVCHENKO` tr. 41 | Liên hệ mạch T: $L_{\sigma s} = L_s - L_m$, $L_{\sigma r} = L_r - L_m$ | Với cột G dùng trực tiếp bộ hiệu chỉnh Solver |
| `F-TS-26` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159 Eq (6.11)–(6.12) | $X_m = \omega_s L_m$, $X_{\sigma s} = \omega_s L_{\sigma s}$, $X_{\sigma r} = \omega_s L_{\sigma r}$ | Điện kháng xác lập tại tần số lưới $\omega_s$ |
| `F-TS-27` | `[TT]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159 Eq (6.12); `QUANG-VEC-EN` tr. 188 Eq (6.12) | Phần thực nhánh rotor trong mạch T xác lập: $R_r'/s_n$ | Chú ý trong Eq (6.12) viết quy đổi về stator |
| `F-TS-28` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | $|Z_r + Z_m|^2 = (R_r'/s_n)^2 + (X_{\sigma r} + X_m)^2$ | Số học phức của 2 nhánh song song $Z_r \parallel Z_m$ |
| `F-TS-29` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | $R_p = \operatorname{Re}\!\left(\dfrac{j X_m (a_1 + j X_{\sigma r})}{a_1 + j(X_{\sigma r}+X_m)}\right) = \dfrac{a_1 X_m^2}{|Z_r+Z_m|^2}$ | Khai triển số phức chuẩn mạch điện AC |
| `F-TS-30` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | $X_p = \operatorname{Im}\!\left(\dfrac{j X_m (a_1 + j X_{\sigma r})}{a_1 + j(X_{\sigma r}+X_m)}\right) = \dfrac{X_m[a_1^2 + X_{\sigma r}(X_{\sigma r}+X_m)]}{|Z_r+Z_m|^2}$ | Khai triển số phức chuẩn mạch điện AC |
| `F-TS-31` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | $|Z| = |(R_s + R_p) + j(X_{\sigma s} + X_p)| = \sqrt{(R_s+R_p)^2 + (X_{\sigma s}+X_p)^2}$ | Tổng trở vào một pha của mạch T |
| `F-TS-32` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Định luật Ohm AC một pha: $I_s = U_{ph}/|Z|$ | Dòng stator hiệu dụng từ mô hình |
| `F-TS-33` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Hệ số công suất đầu vào: $\cos\varphi = \operatorname{Re}(Z)/|Z| = (R_s + R_p)/|Z|$ | Hệ số công suất từ mô hình |
| `F-TS-34` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Chia dòng nhánh song song: $I_r' = I_s \dfrac{|j X_m|}{|Z_r + Z_m|} = I_s \dfrac{X_m}{\sqrt{dd}}$ | Độ lớn dòng rotor quy đổi |
| `F-TS-35` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 159 Eq (6.12) | Công suất khe hở không khí $P_{em} = 3(I_r')^2 (R_r'/s_n)$, suy ra mô-men điện từ $M = P_{em}/\omega_{\text{đb,cơ}}$ | Với $\omega_{\text{đb,cơ}} = 2\pi N_s / 60$ |
| `F-TS-36` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Biến đổi Thevenin nhìn từ nhánh rotor của mạch T: $d_{th} = |R_s + j(X_{\sigma s}+X_m)|^2$, $U_{th} = U_{ph}\dfrac{X_m}{\sqrt{d_{th}}}$ | Mạch tương đương Thevenin chuẩn cho máy điện KĐB |
| `F-TS-37` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Tổng trở Thevenin $Z_{th} = (R_s + jX_{\sigma s}) \parallel (j X_m) = R_{th} + j X_{th}$ | Khai triển phần thực/ảo như `F-TS-29,30` |
| `F-TS-38` | `[SR]` | `QUANG-TDD` | tr. 159–160 Hình 6.2b | Cực đại hàm mô-men Kloss theo $s$ trên mạch Thevenin xảy ra tại $s_k = \dfrac{R_r'}{\sqrt{R_{th}^2 + (X_{th}+X_{\sigma r})^2}}$, cho $M_K = \dfrac{3 U_{th}^2}{2\omega_{\text{đb,cơ}}(R_{th} + \sqrt{R_{th}^2+(X_{th}+X_{\sigma r})^2})}$, $\lambda_K = M_K/M_N$ | Công thức mô-men tới hạn chính xác từ mạch T |
| `F-TS-39` | `[SR]` | `WEB-TYPICAL` | — | Định nghĩa sai số tương đối $\varepsilon = (X_{\text{mô hình}} - X_{\text{nhãn}})/X_{\text{nhãn}}$ | Đánh giá độ khớp 4 thông số nhãn máy |
| `F-TS-40` | `[SR]` | `WEB-TYPICAL` | — | Chuẩn $L_\infty$ ($\varepsilon_{\max}$) để kiểm tra ngưỡng 5% và tổng bình phương sai số $SS$ làm hàm mục tiêu bình phương tối thiểu phi tuyến cho Excel Solver | Thuật toán tối ưu hóa chuẩn |

---

## 6. Sheet `Thiet_bi` (`F-TB-01` .. `F-TB-18`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-TB-01` | `[TT]` | `ABB-ACS380`; `SEW-DRN` | — | Liên kết biến tần chọn `ACS380-04xS-01A8-4`; góc pha $\varphi_N = \arccos(\cos\varphi_N)$ | Biến đổi lượng giác cơ bản |
| `F-TB-02` | `[SR]` | `WEB-TYPICAL` | — | Phương trình Kloss rút gọn ($R_s \approx 0$): $\dfrac{M_K}{M_N} = \lambda_K = \dfrac{s_N/s_k + s_k/s_N}{2} \Rightarrow b = \dfrac{s_k}{s_N} = \lambda_K + \sqrt{\lambda_K^2 - 1}$ | Giải phương trình bậc hai $b^2 - 2\lambda_K b + 1 = 0$ theo $b = s_k/s_N > 1$ (thuộc thêm `DINH-B4` bên `hunter-1`) |
| `F-TB-03` | `[SR]` | `WEB-TYPICAL` | — | Từ giản đồ vòng tròn (Heyland/Ossanna) gần đúng của động cơ KĐB: $I_0 \approx I_N(\sin\varphi_N - \cos\varphi_N / b)$ | Phép xấp xỉ dòng từ hóa không tải từ $\lambda_K$ và $\cos\varphi_N$ (thuộc thêm `DINH-B4` bên `hunter-1`) |
| `F-TB-04` | `[SR]` | `QUANG-TDD`; `QUANG-VEC-EN` | `QUANG-TDD` tr. 178 Eq (6.61) | Phân tách trực giao dòng tác dụng/tạo mô-men hiệu dụng: $I_{q,N} = \sqrt{I_N^2 - I_0^2}$ | Dạng giá trị hiệu dụng tương ứng Eq (6.61) (dạng biên độ) |
| `F-TB-05` | `[SR]` | `QUANG-VEC-EN` | tr. 262 Eq (8.10), (8.13) | Trong điều khiển từ thông không đổi ($I_0 = \text{const}$), thành phần $I_q$ tỷ lệ tuyến tính với mô-men ($I_q = I_{q,N} M_{\max}/M_N$), cho $I_{\text{đỉnh}} = \sqrt{I_0^2 + (I_{q,N} M_{\max}/M_N)^2}$ | Suy trực tiếp từ quan hệ $M \propto \psi_r i_{sq}$ và $|\mathbf{i}_s|^2 = i_{sd}^2 + i_{sq}^2$ |
| `F-TB-06` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.12` | Biến tần ACS380 chế độ Heavy Duty cho phép quá tải $150\%\, I_{Hd}$ (1 phút mỗi 10 phút). | URL: `https://library.abb.com/en/document/3AXD50000029274/acs380-drives-hardware-manual` |
| `F-TB-07` | `[SR]` | `SHEVCHENKO`; `KHANH-CAUTRUC` | `SHEVCHENKO` tr. 33 Eq (2.12); `KHANH-CAUTRUC` tr. 27 | Khi giảm tốc khẩn ở $a_{\max}$, lực quán tính đẩy về trước trừ lực cản lăn: $F_h = \delta M_\Sigma a_{\max} - F_c$ | Lưu ý Nghi vấn #1 (`formula_catalog.md`): công thức này bỏ sót phần quán tính $J_{BMot}$ |
| `F-TB-08` | `[SR]` | `SHEVCHENKO`; `KHANH-CAUTRUC` | `SHEVCHENKO` tr. 37; `KHANH-CAUTRUC` tr. 213 | Công suất cơ truyền ngược qua hộp số ($\eta$), động cơ ($\eta_{\text{đc}}$) và biến tần ($\eta_{inv}$) về DC-link: $P_{dc} = F_h v_{\max} \eta\,\eta_{\text{đc}}\,\eta_{inv}$ | Bảo toàn năng lượng ở chế độ máy phát hãm tái sinh (lấy tại $v_{\max}$ cho cận trên công suất) |
| `F-TB-09` | `[SR]` | `SHEVCHENKO` | tr. 37 | Công suất hãm tái sinh thực tế tại lượng đặt $a^*$ khi không tải ($M_{h,0} < 0$): $P_{dc}^* = \max(0, -M_{h,0})\,\omega_m\,\eta_{\text{đc}}\,\eta_{inv}$ | Phần năng lượng phát lại khi giảm tốc không tải |
| `F-TB-10` | `[SR]` | `ABB-ACS880-CRANE`; `WEB-TYPICAL` | `ABB-ACS880-CRANE` tr. 53, 444 | Để chopper xả hết công suất $P_{dc}$ ở điện áp ngưỡng $U_{chop}$: $P_{\text{xả}} = U_{chop}^2/R \ge P_{dc} \Rightarrow R \le U_{chop}^2/P_{dc}$ | Định luật Ohm $P = U^2/R$ trên điện trở xả |
| `F-TB-11` | `[SR]` | `ABB-ACS380` | `Excel [W-05] tr.24` | Kết hợp cận trên công suất $R_{up}$ và giới hạn phần cứng biến tần $R_{\max}$: $R_{h,\max} = \min(R_{up}, R_{\max})$ | Đảm bảo cả khả năng xả công suất lẫn đặc tính mạch chopper |
| `F-TB-12` | `[TT]` | `ABB-ACS380`; `WEB-TYPICAL` | `Excel [W-05] tr.24, [W-09]` | Tra web `3AXD50000029274` xác nhận $R_{\min} = 98.8\,\Omega$ (`ACS380-01A8-4`) và điện trở mẫu `Danotherm CBH 360 CT 406 210R` ($210\,\Omega$, $200\text{ W}$). | URLs: `https://library.abb.com/en/document/3AXD50000029274/acs380-drives-hardware-manual` ; `danotherm.com` |
| `F-TB-13` | `[SR]` | `ABB-ACS380` | — | Công suất đỉnh tức thời trên $R_h$ khi IGBT chopper dẫn bão hòa: $P_{\text{chop}} = U_{chop}^2 / R_h$ | Công thức $P = U^2/R$; dùng kiểm tra khả năng chịu xung của điện trở |
| `F-TB-14` | `[SR]` | `KHANH-CAUTRUC`; `SIMOCRANE` | `KHANH-CAUTRUC` tr. 48 Eq (4.13); `SIMOCRANE` tr. 98 | Kết hợp 2 điều kiện giữ: thắng mô-men cản tĩnh với hệ số $k_p$ (`KHANH-CAUTRUC` Eq (4.13)) và giữ chặt trục khi thử mô-men trước khi nhả phanh $k_{\text{thử}} M_{hold}$ | $M_{B,\min} = \max(k_p M_c, k_{\text{thử}} M_{hold})$ |
| `F-TB-15` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 19 Eq (2.10), tr. 48 Eq (4.14) | `KHANH-CAUTRUC` Eq (2.10): "Mômen hãm trên các trục nhỏ hơn mômen chuyển động vì có sự cản trở chuyển động: $M^H = M_c \eta_{co}$". Thay $M_c = F_{\text{bám}} k_{qđ}$ cho $M_{B,\max} = F_{\text{bám}} k_{qđ} \eta$ | Cận trên chặt để khi đóng phanh đột ngột bánh xe không bị trượt lết trên ray |
| `F-TB-16` | `[TT]` | `SEW-BE` | `Excel [W-07] SEW B-107-04` | Tra web xác nhận phanh `SEW BE1` có cấp mô-men $M_B = 5.0\text{ Nm}$ (cấu hình lò xo trắng) trong các cấp **5.0 / 7.0 / 10 Nm** | URL: `https://www.sew-eurodrive.com` |
| `F-TB-17` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 19 Eq (2.9) | Quy đổi mô-men từ trục động cơ ra trục ra hộp số (hiệu suất truyền xuôi $\eta$): $M_{\text{ra}} = M_{\max} \cdot i_{\text{thực}} \cdot \eta$ | Tải mô-men cực đại trên trục ra hộp số khi tăng tốc |
| `F-TB-18` | `[TT]` | `SEW-R`; `ABB-ACS380`; `WEB-TYPICAL` | `Excel [W-06], [W-08], [W-10]` | Tra web xác nhận: (1) Hộp số `SEW R87` có $M_{a\max} = 1550\text{ Nm}$; (2) Cầu chì `ABB OFAF000H4` (gG **4 A** theo `3AXD50000029274`); (3) Contactor `ABB AF09-30-10-13` (ID `1SBL137001R1310`, AC-3 **9 A** tại 380/400 V). | URLs: `https://library.abb.com/en/document/3AXD50000029274/acs380-drives-hardware-manual` ; `https://new.abb.com/products/1SBL137001R1310/af09-30-10-13` ; `https://www.sew-eurodrive.com` |

---

## 7. Sheet `Kiem_tra` (`F-KT-01` .. `F-KT-20`)

| Mã | Mức | Khóa | Trang | Trích ngắn | Ghi chú / URL |
|---|---|---|---|---|---|
| `F-KT-01` | `[SR]` | `ABB-ACS880-CRANE` | tr. 353 | Điều kiện có đoạn gia tốc hằng trong S-curve 7 đoạn: $v_{\lim} = (a^*)^2/\rho^* < v_{\max}$ | Suy từ `F-PT-19` |
| `F-KT-02` | `[SR]` | `CRANE-RU` | tr. 4 | Ràng buộc gia tốc đặt trong giới hạn đề bài: $a^* \le a_{\max}$ | Tham chiếu `F-PA-23, F-PA-11` |
| `F-KT-03` | `[SR]` | `CRANE-RU` | tr. 4, 7 | Ràng buộc độ giật đặt trong giới hạn đề bài: $\rho^* \le \rho_{\max}$ | Tham chiếu `F-PA-24, F-PA-12` |
| `F-KT-04` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 50 | Kiểm tra bám ở $a^*$: $k_{\text{bám}} = F_{\text{bám}} / (F_c + \delta M_\Sigma a^*) \ge 1.2$ | Đáp ứng lực kéo không trượt bánh-ray (xem Nghi vấn #2 về $\delta$) |
| `F-KT-05` | `[SR]` | `KHANH-CAUTRUC` | `KHANH-CAUTRUC` tr. 50 | Kiểm tra bám tham khảo ở $a_{\max}$: $F_{\text{bám}} / (F_c + M_\Sigma a_{\max}) \ge 1.2$ | Kiểm chứng ngay cả ở biên $a_{\max}$ |
| `F-KT-06` | `[SR]` | `KHANH-CAUTRUC` | tr. 48 Eq (4.10) | Sai lệch tỷ số truyền thực tế $i_{\text{thực}}$ so với $i_{yc}$ không vượt $\pm 5\%$ (dải điều chỉnh vận tốc) | Đảm bảo động cơ đạt $v_{\max}$ gần tốc độ định mức |
| `F-KT-07` | `[SR]` | `SHEVCHENKO` | tr. 34–35 | Điều kiện 1 chọn động cơ: $P_N \ge P_{N,yc}$ | Khớp `F-CD-02` |
| `F-KT-08` | `[SR]` | `SHEVCHENKO` | tr. 35 | Điều kiện 2 chọn động cơ: $M_N \ge M_{N,yc}$ | Khớp `F-CD-03` |
| `F-KT-09` | `[SR]` | `SHEVCHENKO` | tr. 39 | Điều kiện 3 chọn động cơ: $M_K(-10\%) \ge M_{K,yc}$ | Khớp `F-CD-05` |
| `F-KT-10` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.12` | Dòng định mức động cơ $I_N \le I_{Hd}$ của biến tần chế độ Heavy Duty ($1.02 \le 1.2\text{ A}$) | Chuẩn chọn biến tần tải nặng cho cầu trục |
| `F-KT-11` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.12` | Dòng đỉnh tăng tốc $I_{\text{đỉnh}} \le 1.5 I_{Hd}$ ($1.327 \le 1.8\text{ A}$) | Trong giới hạn quá tải 1 phút/10 phút |
| `F-KT-12` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.24` | Công suất hãm đỉnh về DC-link $P_{dc}(a_{\max}) \le P_{BRmax}$ ($493.5 \le 560\text{ W}$) | Xem Nghi vấn #1 về $J_{BMot}$ khi hãm gấp ở $a_{\max}$ |
| `F-KT-13` | `[TT]` | `ABB-ACS380` | `Excel [W-05] tr.24` | $R_h \ge R_{\min}$ ($210 \ge 99\,\Omega$) để không quá dòng IGBT chopper | Xác minh `3AXD50000029274` ($R_{\min} = 98.8\,\Omega$) |
| `F-KT-14` | `[SR]` | `ABB-ACS380` | `Excel [W-05] tr.24` | $R_h \le R_{h,\max}$ ($210 \le 933\,\Omega$) để đủ dòng xả công suất hãm | Xác minh `3AXD50000029274` ($R_{\max} = 933.3\,\Omega$) |
| `F-KT-15` | `[SR]` | `KHANH-CAUTRUC` | tr. 48 Eq (4.13) | $M_B \ge M_{B,\min}$ ($5 \ge 3\text{ N·m}$) đảm bảo giữ tải tĩnh và giữ trục khi thử mô-men | Khớp `F-TB-14` |
| `F-KT-16` | `[SR]` | `KHANH-CAUTRUC` | tr. 48 Eq (4.14) | $M_B \le M_{B,\max}$ ($5 \le 10.12\text{ N·m}$) tránh trượt lết bánh trên ray khi đóng phanh | Khớp `F-TB-15` |
| `F-KT-17` | `[SR]` | `SEW-R` | `Excel [W-06]` | $M_{\text{ra}} \le M_{a,\max}$ ($512.3 \le 1550\text{ N·m}$) đảm bảo độ bền cơ khí hộp giảm tốc R87 | Khớp `F-TB-17, F-TB-18` |
| `F-KT-18` | `[SR]` | `WEB-TYPICAL` | — | Kiểm chứng mô hình mạch T hiệu chỉnh đạt sai số lớn nhất $\varepsilon_{\max} \le 5\%$ ($1.86\% \le 5\%$) | Tiêu chí chấp nhận mô hình nhận dạng tham số |
| `F-KT-19` | `[SR]` | `WEB-TYPICAL` | — | Kiểm tra đường kính bánh xe theo áp lực đường tiếp xúc DIN 15070: $R_{\max} \le R_{cp}$ ($41{,}037 \le 50{,}000\text{ N}$) | Khớp `F-PT-08, F-PT-09` |
| `F-KT-20` | `[GD]` | — | — | Tổng hợp đếm số tiêu chí không đạt = 0 (`COUNTIF = 0`, 19/19 ĐẠT) | Quy ước kiểm đếm tổng hợp bảng tính của nhóm |
