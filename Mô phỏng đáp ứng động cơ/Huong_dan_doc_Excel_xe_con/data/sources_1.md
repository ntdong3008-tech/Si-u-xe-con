# Bảng truy xuất nguồn tài liệu — Phần 1 (`sources_1.md`)

> **Phụ trách:** `source-hunter-1` (Giáo trình/slide Thầy Đỉnh, đề bài, BTL mẫu, TCVN 4244:2005, bài báo S-curve, slide & context nhóm).  
> **Quy ước mức nguồn:**
> - **[TT] Trực tiếp**: công thức / thông số xuất hiện trực tiếp trong tài liệu thuộc phạm vi `source-hunter-1`.
> - **[SR] Suy ra**: suy trực tiếp bằng đại số/tích phân/cân bằng tĩnh-động học từ công thức có nguồn `[TT]`.
> - **[GD] Giả định nhóm**: tham số thiết kế/ngưỡng kiểm tra do nhóm chọn (có trong `CONTEXT` / `SLIDE-NHOM` / Excel), hoặc chưa có nguồn trong phạm vi `source-hunter-1` (chuyển `@source-hunter-2` đối chiếu sách/catalogue/web).
> - **Chưa có nguồn (H1)**: ký hiệu `—` ở mức nguồn, chuyển `@source-hunter-2` đối chiếu sách EN/scan, giáo trình máy trục/máy điện, catalogue hãng (`SEW-DRN`, `SEW-R`, `SEW-BE`, `ABB-ACS380`) hoặc web.
> - **Quy ước số trang `SCURVE-SIM` (`S-curve-simulation.pdf`)**: toàn bộ số trang `tr. 2..8` trong bảng dưới là **số trang PDF** (`tr. báo = tr. PDF + 6`, tức trang tạp chí *HIDRAULICA* số `8..14`).

## Tổng hợp độ phủ nguồn (`source-hunter-1`)

| Phân loại | Số mã | Tỷ lệ |
|---|---:|---:|
| `[TT]` Trực tiếp trong tài liệu H1 | 82 | 43,9% |
| `[SR]` Suy ra từ tài liệu H1 | 55 | 29,4% |
| **Tổng có nguồn tài liệu H1 (`TT + SR`)** | **137** | **73,3%** |
| `[GD]` Giả định nhóm / quy ước bài toán | 27 | 14,4% |
| `—` Chưa có nguồn ở H1 (chuyển `@source-hunter-2`) | 23 | 12,3% |
| **Tổng cộng** | **187** | **100,0%** |

### Danh sách 23 mã chưa có nguồn ở H1 (chuyển `@source-hunter-2`)
1. **Thông số cơ khí & lưới (`Params`, `Phu_tai`):** `F-PA-15` ($\varphi = 0.2$), `F-PA-16` ($\eta = 0.9$), `F-PA-18` ($T_{ck} = 600\text{ s}$ theo IEC 60034-1), `F-PA-20` ($\Delta U = \pm 10\%$ theo IEC 60038), `F-PA-25` ($\delta = 1.15$), `F-PA-28` ($k_{\text{bám},\min} = 1.2$), `F-PA-41` ($p_{cp} = 5\text{ N/mm}^2$), `F-PT-09` ($R_{cp} = p_{cp} D_{bx} b_{hd}$).
2. **Catalogue hãng (`Params`, `Catalogue`, `Thiet_bi`, `Kiem_tra`):** `F-PA-31` ($U_N = 400\text{ V}$), `F-PA-32` ($p = 2$), `F-PA-39` ($i_{\text{thực}} = 155.34$), `F-CA-02`, `F-CA-04`, `F-CA-05`, `F-TB-12`, `F-TB-16`, `F-TB-18`, `F-KT-13`, `F-KT-17`.
3. **Sơ đồ vòng tròn dòng đỉnh động cơ KĐB (`Thiet_bi`):** `F-TB-02` ($b = \lambda_K + \sqrt{\lambda_K^2 - 1}$), `F-TB-03` ($I_0$), `F-TB-04` ($I_{q,N}$), `F-TB-05` ($I_{\text{đỉnh}}$) — lưu ý Excel ghi `Bài 4 [R5]` nhưng `DINH-B4` tr. 20 không chứa các công thức vòng tròn này.
4. *(Ngoài ra, một số mã `[SR]`/`[GD]` cần `@source-hunter-2` bổ sung giá trị điển hình hoặc số trang sách máy điện/hãng: `F-PA-03`, `F-PA-13`, `F-PA-33`, `F-PA-35..38`, `F-TS-20..23`, `F-TS-35`, `F-TB-01`, `F-TB-06`, `F-KT-04..05`, `F-KT-10`, `F-KT-12`, `F-KT-19`).*

---

## 1. Sheet `Params` (`F-PA-01` .. `F-PA-42`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-PA-01` | TT | `DEBAI`, `CONTEXT` | tr. 1 (`DEBAI`); mục 2.1 (`CONTEXT`) | Đề 0~9 | `"Tải trọng định mức : 1x,xxx kg"` | Với $x=2 \implies Q = 12\,222\text{ kg}$ |
| `F-PA-02` | TT | `DEBAI`, `CONTEXT` | tr. 1 (`DEBAI`); mục 2.1 (`CONTEXT`) | Đề 0~9 | `"Khối lượng cơ cấu nâng hạ : 2xx kg"` | Với $x=2 \implies m_{nh} = 222\text{ kg}$ |
| `F-PA-03` | GD | `CONTEXT` | mục 3.1 | — | `"Khối lượng bản thân xe con: m_xc = 1,800 kg (khoảng 15% Q)"` | Giả định nhóm; nhờ `@source-hunter-2` đối chiếu tỷ lệ $m_{xc}/Q$ điển hình |
| `F-PA-04` | SR | `TCVN4244`, `CONTEXT` | tr. 99 (`TCVN4244`, PDF tr. 95); mục 3.1 (`CONTEXT`) | §2.4.7.2.2.1 | `"(a[Σm_H + m_L] + W)"` (tổng khối lượng chuyển động ngang) | Suy từ tổng tải $m_L = Q$ và khối lượng bản thân $\Sigma m_H = m_{nh}+m_{xc}$: $M_\Sigma = Q + m_{nh} + m_{xc}$ |
| `F-PA-05` | SR | `TCVN4244`, `CONTEXT` | tr. 99 (`TCVN4244`, PDF tr. 95); mục 3.1 (`CONTEXT`) | §2.4.7.2.2.1 | `"(a[Σm_H + m_L] + W)"` | Trường hợp không tải ($Q = 0$): $m_0 = m_{nh} + m_{xc}$ |
| `F-PA-06` | TT | `DEBAI`, `CONTEXT` | tr. 1 (`DEBAI`); mục 2.1 (`CONTEXT`) | Đề 0~9 | `"Chiều cao nâng : h = 1x m"` | Với $x=2 \implies h = 12\text{ m}$ |
| `F-PA-07` | TT | `SCURVE` | tr. 2 | Mục 2 | `"g (= 9.81 m/s2)"` | Gia tốc trọng trường tiêu chuẩn |
| `F-PA-08` | TT | `SCURVE` | tr. 3 | Sau CT (3) | `"angular natural frequency ω0 ... are given by ω0 = √(g/l)"` | Với chiều dài cáp $l = h$: $\omega_p = \sqrt{g/h}$ |
| `F-PA-09` | TT | `SCURVE` | tr. 3 | Sau CT (3) | `"and the natural period T(s) ... T = 2π/ω0"` | Chu kỳ dao động con lắc tự do $T_p = 2\pi/\omega_p$ |
| `F-PA-10` | TT | `DEBAI`, `CONTEXT` | tr. 1 (`DEBAI`); mục 2.1 (`CONTEXT`) | Đề 0~9 | `"Tốc độ tối đa : v = 0.1x m/s"` | Với $x=2 \implies v_{\max} = 0.12\text{ m/s}$ |
| `F-PA-11` | TT | `DEBAI` | tr. 1 | Đề 0~9 | `"Gia tốc cực đại : a ≤ 0.5 m/s2"` | Giới hạn trên của gia tốc theo đề bài |
| `F-PA-12` | TT | `DEBAI` | tr. 1 | Đề 0~9 | `"Độ giật cực đại : ρ ≤ 2 m/s3"` | Giới hạn trên của độ giật theo đề bài |
| `F-PA-13` | GD | `SLIDE-NHOM`, `CONTEXT` | slide 8 (`SLIDE-NHOM`); mục 3.1 (`CONTEXT`) | — | `"Bánh xe cầu trục đường kính từ 100mm đến 1200mm"` | Nhóm chọn $D_{bx} = 0.25\text{ m}$; nhờ `@source-hunter-2` kiểm tra bảng dãy đường kính chuẩn |
| `F-PA-14` | TT | `TCVN4244` | tr. 109 (PDF tr. 105) | §2.5.2 | `"lực cản lăn là 10 N/kN ... ổ lăn chống ma sát hoặc bằng 15 N/kN ... ổ trượt"` | $15\text{ N/kN} = 0.015$; nhờ `@source-hunter-2` đối chiếu khoảng $0.013\text{--}0.018$ trong `KHANH-CAUTRUC` |
| `F-PA-15` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Hệ số bám $\varphi = 0.2$ thép/ray (lưu ý `TCVN4244` tr. 109 §2.5.2 ghi $0.14$ cho bánh có phanh chống gió; không có $0.2$ trong `NANGHA` bản scan cắt cụt) |
| `F-PA-16` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Hiệu suất cơ khí $\eta = 0.9$ (cần đối chiếu `KHANH-CAUTRUC` / `SEW-R` / web) |
| `F-PA-17` | TT | `DINH-TC`, `TCVN4244` | tr. 23 (`DINH-TC`); tr. 101 (`TCVN4244`, PDF tr. 97) | Bảng 2.4.7.2.2.1 | `"Chế độ vận hành gián đoạn theo chu kì(S3)"` (`DINH-TC`); nhóm `M6` — `"Hệ số sử dụng: 40%"` (`TCVN4244`) | Chế độ S3-40% (`CD = 0.4`) |
| `F-PA-18` | — | `DINH-TC` | tr. 23 | — | `DINH-TC` chỉ nêu định nghĩa S3 theo IEC; chưa ghi con số $10\text{ phút} = 600\text{ s}$ | Chuyển `@source-hunter-2` xác minh chu kỳ chuẩn $10\text{ phút} = 600\text{ s}$ theo IEC 60034-1 |
| `F-PA-19` | TT | `DINH-B4` | tr. 19 | — | `"UN=380...600V"` | Điện áp lưới công nghiệp 3 pha $380\text{ V}$ |
| `F-PA-20` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Dao động điện áp lưới $\Delta U = \pm 10\%$ (`DINH-TC` tr. 126 chỉ liệt kê tên `IEC 60038:1983`) |
| `F-PA-21` | TT | `DINH-B4` | tr. 19 | — | `"fN=50Hz, 60Hz"` | Tần số lưới điện Việt Nam $f = 50\text{ Hz}$ |
| `F-PA-22` | SR | `TCVN4244` | tr. 99, 109 (PDF tr. 95, 105) | §2.4.7.2.2.1, §2.5.2 | `"Tổng các lực (W) ... Sức cản di chuyển gây ra bởi tải trọng tĩnh"`; lực cản lăn theo N/kN | Suy lực cản tĩnh đầy tải $F_c = M_\Sigma g w_0$; nhờ `@source-hunter-2` đối chiếu `KHANH-CAUTRUC` nếu có CT trực tiếp |
| `F-PA-23` | GD | `CONTEXT`, `SLIDE-NHOM` | mục 3.1 (`CONTEXT`); slide 7 (`SLIDE-NHOM`) | — | `"Gia tốc đặt vận hành thực tế (S-curve): a* = 0.10 m/s2 (thỏa mãn <= 0.5)"` | Nhóm chọn để giảm cỡ ĐC và góc lắc cáp |
| `F-PA-24` | GD | `CONTEXT`, `SLIDE-NHOM` | mục 3.1 (`CONTEXT`); slide 7 (`SLIDE-NHOM`) | — | `"Độ giật đặt vận hành: ρ* = 0.40 m/s3 (Tj = a*/ρ* = 0.25 s)"` | Thỏa $\rho^* \le 2\text{ m/s}^3$ |
| `F-PA-25` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Hệ số quán tính khối lượng quay $\delta = 1.15$ (`DINH-B3` tr. 6 cộng trực tiếp $\sum J_{bri}/i^2$, không dùng $\delta$) |
| `F-PA-26` | GD | `CONTEXT` | mục 3.1 | — | `"Đường kính bánh xe di chuyển: D_bx = 0.25 m (4 bánh, 2 bánh dẫn động)"` | $2/4\text{ bánh dẫn} \implies k_{\text{dẫn}} = 0.5$ |
| `F-PA-27` | GD | `SLIDE-NHOM` | slide 5 | — | `"Chu trình 1 công nghệ hành trình: Khởi động ... Nghỉ"` | 1 chu kỳ S3 gồm 1 lượt tiến đầy + 1 lượt lùi không $\implies n_{ht} = 2$ |
| `F-PA-28` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Hệ số an toàn bám tối thiểu $k_{\text{bám},\min} = 1.2$ |
| `F-PA-29` | GD | `DINH-B4`, `TCVN4244` | tr. 11 (`DINH-B4`); tr. 105 (`TCVN4244`, PDF tr. 101) | §2.4.7.3.2.1 (`TCVN4244`) | `"-P chọn = 1.05-1,15 Ptt"` (`DINH-B4`); `"không bao giờ được nhỏ hơn 1,2 lần mômen quay"` (`TCVN4244`) | Giả định bảo thủ $k_{dt,\min} = 1.2$ của nhóm (cao hơn khoảng $1.05\text{--}1.15$ trong `DINH-B4`; tham chiếu thêm ngưỡng `1.2` mô-men di chuyển ở `TCVN4244`) |
| `F-PA-30` | GD | `CONTEXT` | — | — | Dự trữ quá tải mô-men $k_{\lambda,\min} = 1.2$ (20%) | Nhờ `@source-hunter-2` đối chiếu `KHANH-CAUTRUC` / web |
| `F-PA-31` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-DRN`) | Điện áp định mức động cơ $U_N = 400\text{ V}$ |
| `F-PA-32` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-DRN`) | Số đôi cực $p = 2$ (động cơ 4 cực) |
| `F-PA-33` | GD | *(chưa có ở H1)* | — | — | Hiệu suất biến tần $\eta_{inv} = 0.97$ | Giả định điển hình; nhờ `@source-hunter-2` đối chiếu `ABB-ACS380` / web |
| `F-PA-34` | GD | `TCVN4244` | tr. 15 (PDF tr. 11) | §1.5.3.3 | `"Phanh tự động hoặc thiết bị chống bão của cơ cấu di chuyển phải được thiết kế với hệ số an toàn không nhỏ hơn 1,1 lần lực tác dụng lớn nhất"` | Giả định bảo thủ $k_p = 1.25 \ge 1.1$ của nhóm (khớp khoảng `1.1–1.25` theo `KHANH-CAUTRUC` tr. 48; lưu ý §1.5.3.2 cho nâng hạ là `1.6`) |
| `F-PA-35` | GD | `SLIDE-NHOM` | slide 39 | — | `"Đảm bảo sinh đủ mô-men giữ trước khi mở phanh"` | Ngưỡng thử mô-men $M_{hold}/M_N = 1$; nhờ `@source-hunter-2` đối chiếu `ABB-ACS880-CRANE` / `SIEMENS-SIMOCRANE` |
| `F-PA-36` | GD | `SLIDE-NHOM` | slide 39 | — | Hệ số dự trữ phanh khi thử mô-men $k_{\text{thử}} = 1.2$ | Nhờ `@source-hunter-2` đối chiếu `ABB-ACS880-CRANE` / `SIEMENS-SIMOCRANE` |
| `F-PA-37` | GD | *(chưa có ở H1)* | — | — | Tỷ lệ tổn hao sắt + cơ + phụ $k_{Fe} = 0.3$ | Giả định để tách $R_s$; nhờ `@source-hunter-2` kiểm tra tỷ lệ điển hình trên web/sách máy điện |
| `F-PA-38` | GD | `SLIDE-NHOM`, `CONTEXT` | slide 39 (`SLIDE-NHOM`); mục 3.2 (`CONTEXT`) | — | `"Chopper đóng xả qua Rh = 210 Ω / 200 W khi Vdc ≥ 700 V"` | Nhờ `@source-hunter-2` xác minh ngưỡng đóng chopper của `ABB-ACS380` |
| `F-PA-39` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-R`) | Tỷ số truyền hộp số `SEW R87`: $i_{\text{thực}} = 155.34$ |
| `F-PA-40` | GD | *(giả định nhóm)* | — | — | Tỷ lệ tải treo lệch về một ray $k_{\text{lệch}} = 0.6$ | Giả định bảo thủ 60%/40% (so với 50%/50% đối xứng) |
| `F-PA-41` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Áp lực đường tiếp xúc cho phép $p_{cp} = 5\text{ N/mm}^2$ (`NANGHA` bản scan thiếu phần sau tr. 162) |
| `F-PA-42` | GD | *(giả định nhóm)* | — | — | Bề rộng tiếp xúc hữu ích đầu ray $b_{hd} = 40\text{ mm}$ | Giả định từ bề rộng mặt ray $\approx 45\text{ mm}$ trừ bán kính lượn |

---

## 2. Sheet `Phu_tai` (`F-PT-01` .. `F-PT-48`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-PT-01` | TT | `DINH-B4` | tr. 5 | — | `"ω_dc = 2V i / d"` | Áp dụng tại trục bánh xe ($i=1$): $\omega_{bx} = 2 v_{\max}/D_{bx}$ |
| `F-PT-02` | TT | `DINH-C1`, `DINH-C3` | slide 33 (`DINH-C1`); slide 10 (`DINH-C3`) | CT 6 (`DINH-C3`) | `"w = 960 / 60*2pi"` (`DINH-C1`); `"N_n × 2π/60"` (`DINH-C3`) | Suy ngược: $n_{bx} = 60\omega_{bx}/(2\pi)$ |
| `F-PT-03` | SR | `TCVN4244` | tr. 99, 109 (PDF tr. 95, 105) | §2.4.7.2.2.1, §2.5.2 | `"Tổng các lực (W) ... Sức cản di chuyển"`; lực cản lăn theo N/kN | $F_c = M_\Sigma g w_0$ (nhờ `@source-hunter-2` kiểm tra `KHANH-CAUTRUC`) |
| `F-PT-04` | SR | `TCVN4244` | tr. 99, 109 (PDF tr. 95, 105) | §2.4.7.2.2.1, §2.5.2 | Như `F-PT-03` | Khi không tải: $F_{c,0} = m_0 g w_0$ |
| `F-PT-05` | TT | `DINH-B4` | tr. 5 | — | `"M_qd = (F_c/η)·(V/ω_j)"`, `"P_tt = M_qd·ω_dc"` | Nhân hai vế cho $P_{\text{tĩnh}} = F_c v_{\max}/\eta$ |
| `F-PT-06` | TT | `DINH-B4` | tr. 43 | — | `"Truyền lực ma sát trượt Fk = f.G"` | Với tải trọng lên bánh dẫn $G_{\text{dẫn}} = k_{\text{dẫn}} M_\Sigma g \implies F_{\text{bám}} = \varphi k_{\text{dẫn}} M_\Sigma g$ |
| `F-PT-07` | SR | `CONTEXT` | mục 3.1 | — | `"4 bánh, 2 bánh dẫn động"` | Chia đều 4 bánh: $R_{tb} = M_\Sigma g/4$ |
| `F-PT-08` | SR | `CONTEXT` | mục 3.1 | — | Tổng khối lượng $M_\Sigma = Q + m_{nh} + m_{xc}$, 4 bánh trên 2 ray | Cân bằng tĩnh khi tải treo lệch tỷ lệ $k_{\text{lệch}}$ về một ray (2 bánh/ray): $R_{\max} = [k_{\text{lệch}}(Q+m_{nh})+0.5 m_{xc}]g/2$ |
| `F-PT-09` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Kiểm tra áp lực đường tiếp xúc $R_{cp} = p_{cp} (1000 D_{bx}) b_{hd}$ |
| `F-PT-10` | SR | — | — | — | Từ `F-PT-08`, `F-PT-09` | Hệ số dự trữ bánh xe $k_{bx} = R_{cp}/R_{\max} \ge 1$ |
| `F-PT-11` | TT | `DINH-B3`, `DINH-B4` | tr. 5 (`DINH-B3`); tr. 5 (`DINH-B4`) | — | `"M_qd = F/(η_T η_hs) · d_T/(2i)"` (`DINH-B3`); `"1/ρ = V/ω_dc"` (`DINH-B4`) | Bán kính quy đổi $k_{qđ} = D_{bx}/(2 i_{\text{thực}})$ |
| `F-PT-12` | TT | `DINH-B4` | tr. 5 | — | `"ω_dc = 2V i / d"` | Với $k_{qđ} = d/(2i) \implies \omega_m = v_{\max}/k_{qđ}$ |
| `F-PT-13` | TT | `DINH-C1`, `DINH-C3` | slide 33 (`DINH-C1`); slide 10 (`DINH-C3`) | — | `"N_n × 2π/60"` | $n_m = 60\omega_m/(2\pi)$ |
| `F-PT-14` | TT | `DINH-B3`, `DINH-B4` | tr. 5 (`DINH-B3`); tr. 5 (`DINH-B4`) | — | `"M_qd = F/(η_T η_hs) · d_T/(2i)"` | $M_c = F_c k_{qđ}/\eta$ |
| `F-PT-15` | TT | `DINH-B3`, `DINH-B4` | tr. 5 (`DINH-B3`); tr. 5 (`DINH-B4`) | — | Như `F-PT-14` | Khi không tải: $M_{c,0} = F_{c,0} k_{qđ}/\eta$ |
| `F-PT-16` | SR | `DINH-B3` | tr. 6 | — | `"J_qd = 1/(η_hs η_T) [Σ J_bri ω_bri²/ω_dc² + J_T/i² + m V²/ω_dc²]"` | Quy đổi động năng: gộp $\sum J_{bri}, J_T$ thành $\delta = 1.15$, với $V/\omega_{dc} = k_{qđ} \implies J_{\text{tải}} = \delta M_\Sigma k_{qđ}^2$ (lưu ý Excel bỏ $1/\eta$ ở ô này, khác `F-PT-25`) |
| `F-PT-17` | SR | `DINH-B3` | tr. 6 | — | Như `F-PT-16` | Khi không tải: $J_{\text{tải},0} = \delta m_0 k_{qđ}^2$ |
| `F-PT-18` | TT | `SCURVE-SIM` | tr. 6 | CT (45) | `"a_max = J * t_j => t_j = a_max / J"` | Với $J \equiv \rho^*$, $a_{\max} \equiv a^* \implies T_j = a^*/\rho^*$ |
| `F-PT-19` | TT | `SCURVE-SIM` | tr. 6, 7 | CT (46), (49)–(50) | `"v_a = a_max² / J"`; `"v_max * J >= a_max²"` | Ngưỡng đạt đoạn gia tốc không đổi $v_{\lim} = (a^*)^2/\rho^*$ |
| `F-PT-20` | SR | `SCURVE-SIM` | tr. 4, 8 | CT (34)–(35), (58) | `"t_2 = v_max / a_max"`, `"t_2 = t_a"` (mốc kết thúc gia tốc hằng $= T_j + T_a$) | Thời lượng đoạn gia tốc không đổi: $T_a = t_2 - t_1 = v_{\max}/a^* - T_j$ |
| `F-PT-21` | TT | `SCURVE-SIM` | tr. 4, 8 | CT (35), (61) | `"t_3 = t_j + t_a"`; `"s_v = v_max * (v_max/a_max + a_max/J)"` | Tổng thời gian tăng tốc $t_{acc} = 2T_j + T_a = v_{\max}/a^* + a^*/\rho^*$ |
| `F-PT-22` | TT | `SCURVE-SIM` | tr. 5, 8 | CT (41), (61) | `"Integral of the speed = v_max * t_7 / 4"` | Nửa quãng đường hình thang vận tốc đối xứng: $s_{acc} = v_{\max} t_{acc}/2$ |
| `F-PT-23` | SR | `SCURVE-SIM` | tr. 3 | CT (6), (10), (14) | Gia tốc $a(t)$ tuyến tính bậc 1 trên $[0, T_j]$ và $[T_j+T_a, t_{acc}]$, hằng trên $[T_j, T_j+T_a]$ | Tích phân trực tiếp: $\frac{1}{t_{acc}}\int_0^{t_{acc}}\left(\frac{a(t)}{a^*}\right)^2 dt = \frac{\frac{2}{3}T_j + T_a}{t_{acc}}$ |
| `F-PT-24` | SR | `SCURVE` | tr. 2, 3 | CT (2), (3) | `"l θ̈ + g sin θ = ẍ cos θ"` | Cân bằng tựa tĩnh ($\ddot{\theta}=0, \ddot{x}=a^*$): $\tan\theta_0 = a^*/g \implies \theta_0 = \arctan(a^*/g)$ |
| `F-PT-25` | TT | `DINH-B4`, `DINH-B3` | tr. 7 (`DINH-B4`); tr. 6 (`DINH-B3`) | — | `"M_gt(t) = M_c(t) + J dω/dt"` (`DINH-B4`); $J_{qd}$ chia $\eta$ (`DINH-B3`) | Với $J_{qd} = \delta M_\Sigma k_{qđ}^2/\eta + J_{BMot}$ và $d\omega/dt = a^*/k_{qđ} \implies M_{\text{đg}} = \delta M_\Sigma a^* k_{qđ}/\eta + J_{BMot} a^*/k_{qđ}$ |
| `F-PT-26` | TT | `DINH-B4`, `DINH-B3` | tr. 7 (`DINH-B4`); tr. 6 (`DINH-B3`) | — | Như `F-PT-25` | Khi không tải: $M_{\text{đg},0} = \delta m_0 a^* k_{qđ}/\eta + J_{BMot} a^*/k_{qđ}$ |
| `F-PT-27` | TT | `DINH-B4` | tr. 7, 10 | — | `"M_gt(t) = M_c(t) + J dω/dt"`; đồ thị $M_k$ | Pha tăng tốc đầy tải ($d\omega/dt > 0$): $M_{\max} = M_c + M_{\text{đg}}$ |
| `F-PT-28` | TT | `DINH-B4` | tr. 7, 10 | — | Như `F-PT-27`; đồ thị $M_h$ | Pha giảm tốc đầy tải ($d\omega/dt < 0$): $M_h = M_c - M_{\text{đg}}$ |
| `F-PT-29` | TT | `DINH-B4` | tr. 7, 10 | — | Như `F-PT-27` | Pha tăng tốc không tải: $M_{\max,0} = M_{c,0} + M_{\text{đg},0}$ |
| `F-PT-30` | TT | `DINH-B4` | tr. 7, 10 | — | Như `F-PT-27` | Pha giảm tốc không tải: $M_{h,0} = M_{c,0} - M_{\text{đg},0}$ |
| `F-PT-31` | TT | `DINH-TC`, `DINH-B4` | tr. 23 (`DINH-TC`); tr. 7 (`DINH-B4`) | — | Chế độ gián đoạn theo chu kỳ S3; chu kỳ $T = t_{LV} + t_{Ng}$ | $\Sigma t_{lv} = CD \cdot T_{ck}$ |
| `F-PT-32` | TT | `DINH-B4` | tr. 7 | — | Đồ thị phụ tải: $T = t_{LV} + t_{Ng}$ | $\Sigma t_0 = T_{ck} - \Sigma t_{lv}$ |
| `F-PT-33` | SR | `SLIDE-NHOM` | slide 5 | — | 1 chu kỳ gồm $n_{ht}=2$ hành trình (tiến đầy + lùi không) | $t_{ht} = \Sigma t_{lv}/n_{ht}$ |
| `F-PT-34` | TT | `DINH-B4` | tr. 7 | — | Đồ thị phụ tải: $t_{LV} = t_k + t_{od} + t_h$ | Với $t_k = t_h = t_{acc} \implies t_{\text{đều}} = t_{ht} - 2 t_{acc}$ |
| `F-PT-35` | SR | `SCURVE-SIM` | tr. 5 | CT (41) | Quãng đường = tích phân $v(t)$ | Hình thang vận tốc đối xứng: $L_{ht} = v_{\max}(t_{\text{đều}} + t_{acc})$ |
| `F-PT-36` | SR | `TCVN4244`, `DINH-B4` | tr. 100 (`TCVN4244`, PDF tr. 96); tr. 7, 10 (`DINH-B4`) | §2.4.7.2.2.1 (`TCVN4244`) | `M_n,med = √[(M_1²t_1 + M_2²t_2 + M_3²t_3)/(t_1+t_2+t_3)]` | Với $M(t) = M_c \pm M_{\text{đg}} a(t)/a^*$, số hạng chéo $\pm 2 M_c M_{\text{đg}}$ của pha tăng và giảm tốc triệt tiêu nên $\int_0^{t_{ht}} M^2 dt = M_c^2 t_{ht} + 2 t_{acc} M_{\text{đg}}^2 f_2$ |
| `F-PT-37` | SR | `TCVN4244`, `DINH-B4` | tr. 100 (`TCVN4244`); tr. 7, 10 (`DINH-B4`) | §2.4.7.2.2.1 | Như `F-PT-36` | Hành trình không tải: $\Sigma M^2 t_{,0} = M_{c,0}^2 t_{ht} + 2 t_{acc} M_{\text{đg},0}^2 f_2$ |
| `F-PT-38` | TT | `TCVN4244` | tr. 100 (PDF tr. 96) | §2.4.7.2.2.1 | `"M_n med = √[(M_1² t_1 + M_2² t_2 + M_3² t_3)/(t_1 + t_2 + t_3)]"` | Lưu ý: `TCVN4244` chia tổng thời gian đóng điện $\Sigma t_{lv}$ khi chọn động cơ định mức ở S3; trong Excel áp dụng cho ĐC định mức S1 (`F-CA-02`) thông qua hệ số dự trữ $k_{dt,\min}=1.2$ |
| `F-PT-39` | TT | `DINH-B4` | tr. 5, 10 | — | `"P_tt = M_qd · ω_dc"` | $P_{\text{đt}} = M_{\text{đt}} \cdot \omega_m$ |
| `F-PT-40` | SR | `DINH-B4` | tr. 11 | — | `"-P chọn = 1.05-1,15 Ptt"` | Kết hợp nguyên tắc chọn công suất `DINH-B4` với $k_{dt,\min} = 1.2$ (`F-PA-29`) và đổi đơn vị `/1000`: $P_{N,yc} = k_{dt,\min} P_{\text{đt}}/1000$ |
| `F-PT-41` | TT | `DINH-B4` | tr. 12 | — | `"-Phù hợp về mô men và tốc độ định mức (công suất)"` | $M_{N,yc} = M_c$ (không quá tải khi chạy đều $\approx 117\text{ s}$) |
| `F-PT-42` | SR | `DINH-B4` | tr. 12 | — | `"-Mô men mở máy và khả năng quá tải"` | Suy từ nguyên lý kiểm tra quá tải `DINH-B4` kết hợp hệ số dự trữ $k_{\lambda,\min} = 1.2$ (`F-PA-30`): $M_{K,yc} = k_{\lambda,\min} M_{\max}$ |
| `F-PT-43` | TT | `DINH-B4`, `DINH-C1` | tr. 7, 10 (`DINH-B4`); slide 20 (`DINH-C1`) | — | Chu trình phụ tải ($t_k, t_{od}, t_h, t_{Ng}$); 4 góc phần tư I, II, III, IV | Phân loại $Q_j$: $M_h < 0$ chuyển sang góc II/IV (hãm tái sinh) |
| `F-PT-44` | GD | — | — | — | Trục thời gian rời rạc $\Delta t = 0.02\text{ s}$ | Tham số vẽ đồ thị trong Excel ($230$ điểm) |
| `F-PT-45` | TT | `SCURVE-SIM` | tr. 3, 4 | CT (6), (10), (14), (18), (22), (26), (30) | Các phương trình $a(t)$ trên 7 đoạn $[0, t_1), \dots, [t_6, t_7)$ | Rời rạc hóa đồ thị gia tốc S-curve 7 đoạn đối xứng |
| `F-PT-46` | SR | `SCURVE-SIM` | tr. 2 | CT (3) | `"v(t) = v_0 + a_0*t + j(t)*t²/2"` (tức $v = \int a\,dt$) | Áp dụng quy tắc tích phân hình thang với bước $\Delta t$ |
| `F-PT-47` | TT | `DINH-B4` | tr. 7 | — | `"M_gt(t) = M_c(t) + J dω/dt"` | Viết theo tỉ số $a(t_k)/a^*$: $M_c + M_{\text{đg}} a(t_k)/a^*$, bằng $0$ khi đứng yên |
| `F-PT-48` | TT | `DINH-B4` | tr. 7 | — | Như `F-PT-47` | Không tải: $M_{c,0} + M_{\text{đg},0} a(t_k)/a^*$ |

---

## 3. Sheet `Catalogue` (`F-CA-01` .. `F-CA-05`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-CA-01` | GD | — | — | — | Ô chỉ mục chọn động cơ $\text{sel}_{\text{mot}} = 2$ | Phản ánh kết quả sheet `Chon_DC` |
| `F-CA-02` | — | *(catalogue + GD)* | — | — | Chuyển `@source-hunter-2` (`SEW-DRN`) | Bảng 4 ĐC SEW DRN..; riêng $J_{BMot} = 0.00262\text{ kg·m}^2$ cho DRN71/80MK là **[GD]** (lấy bằng DRN80M4 làm cận trên) |
| `F-CA-03` | GD | — | — | — | Ô chỉ mục chọn biến tần $\text{sel}_{\text{inv}} = 1$ | Phản ánh kết quả sheet `Thiet_bi` |
| `F-CA-04` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`ABB-ACS380`) | Bảng 3 biến tần ABB ACS380 & cầu chì gG |
| `F-CA-05` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-BE`, `SEW-R`, `ABB-ACS380`) | Thông số phanh BE1, hộp số R87, điện trở hãm Danotherm |

---

## 4. Sheet `Chon_DC` (`F-CD-01` .. `F-CD-14`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-CD-01` | SR | `DINH-B4` | tr. 11–12 | — | Đối chiếu 3 yêu cầu tải với dãy động cơ sản xuất | Liên kết từ `Phu_tai` (`F-PT-40..42`) và `Catalogue` (`F-CA-02`) |
| `F-CD-02` | TT | `DINH-B4` | tr. 11 | — | `"-P chọn = 1.05-1,15 Ptt đối chiếu với seri động cơ sản xuất"` | Kiểm tra ĐK1 phát nhiệt $P_N \ge P_{N,yc}$ |
| `F-CD-03` | TT | `DINH-B4` | tr. 12 | — | `"-Phù hợp về mô men và tốc độ định mức (công suất)"` | Kiểm tra ĐK2 chạy đều $M_N \ge M_{N,yc}$ |
| `F-CD-04` | SR | `DINH-B23` | tr. 4 | — | `"M_th = (3 U_s² / (2 ω_s)) × 1 / (R_s + √(R_s² + X_nm²))"` | Suy từ tính chất $M_{th} \propto U_s^2$: khi lưới sụt $-\Delta U$ còn $U_{\min} = U_{\text{lưới}}(1-\Delta U)$ thì $M_K(-10\%) = \lambda_K (U_{\min}/U_N)^2 M_N$ |
| `F-CD-05` | TT | `DINH-B4` | tr. 12 | — | `"-Mô men mở máy và khả năng quá tải"` | Kiểm tra ĐK3 quá tải $M_K(-10\%) \ge M_{K,yc}$ |
| `F-CD-06` | TT | `DINH-B4` | tr. 11–12 | — | Kiểm tra nhiệt, định mức, quá tải để chọn ĐC | Logic chọn ĐC ĐẠT cả 3 ĐK có $P_N$ nhỏ nhất (`DRN71M4`) |
| `F-CD-07` | SR | `DINH-B4` | tr. 11 | — | Suy từ ĐK1 `F-CD-02` | Hệ số dự trữ nhiệt $k_{dt} = 1000 P_N / P_{\text{đt}}$ |
| `F-CD-08` | SR | `DINH-B4` | tr. 12 | — | Suy từ ĐK3 `F-CD-05` | Hệ số dự trữ quá tải $k_\lambda = M_K(-10\%)/M_{\max}$ |
| `F-CD-09` | SR | `DINH-B4` | tr. 12 | — | Suy từ ĐK2 `F-CD-03` | Tỷ số tải chạy đều $r_c = M_c/M_N \le 1$ |
| `F-CD-10` | TT | `DINH-B3` | tr. 5 | — | `"ω_T / ω_dc = 1 / i_hs"` | Suy ra $i_{yc} = \omega_N / \omega_{bx}$ |
| `F-CD-11` | GD | — | — | — | Giữ tỷ lệ $\rho^* = 4 a^*$ ($T_j = 0.25\text{ s}$) | Quy ước khảo sát độ nhạy trong Excel |
| `F-CD-12` | TT | `SCURVE-SIM` | tr. 7, 8 | CT (49)–(51), (61) | `"t_j = √(v_max/J)"` (khi $v_{\max}J < a_{\max}^2$); `"v_max/a_max + a_max/J"` (khi $v_{\max}J \ge a_{\max}^2$) | Tổng quát hóa $t_{acc}$ cho cả S-curve 7 đoạn và suy biến 5 đoạn |
| `F-CD-13` | SR | `SCURVE-SIM`, `DINH-B4` | tr. 7 (`SCURVE-SIM`); tr. 7 (`DINH-B4`) | CT (52) (`SCURVE-SIM`) | `"a_1 = J * √(v_max/J) = √(v_max·J)"` | Khi tam giác không đạt $a^*$, gia tốc cực đại thực là $\min(a^*, \sqrt{v_{\max}\rho^*})$ |
| `F-CD-14` | SR | `DINH-B4` | tr. 11–12 | — | Chọn động cơ nhỏ nhất đạt cả 3 tiêu chí | Áp dụng cho bảng độ nhạy $a^*$ |

---

## 5. Sheet `Tham_so_DC` (`F-TS-01` .. `F-TS-40`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-TS-01` | TT | `DINH-C3`, `BTL-N4` | slide 9 (`DINH-C3`); tr. 21 (`BTL-N4`) | CT 1–3 (`DINH-C3`) | `"U_ph = U_N/√3"` (đấu $Y$); $I_{ph}, N_n, \cos\varphi, M_N, \lambda_K$ | Liên kết nhãn máy từ `Catalogue!H` |
| `F-TS-02` | TT | `DINH-C3` | slide 10 | CT 6 | `"ω_sl,n = 2π f_n - ..."` | Tần số góc lưới $\omega_s = 2\pi f$ |
| `F-TS-03` | TT | `DINH-C3` | slide 9 | CT 3 | Ký hiệu `"N_s"` (tốc độ đồng bộ) | Công thức chuẩn $N_s = 60f/p$ |
| `F-TS-04` | TT | `DINH-C3` | slide 9 | CT 1 | `"1. Công suất định mức: P_n = 3 U_ph I_ph cosφ"` | Công suất điện đầu vào định mức |
| `F-TS-05` | TT | `DINH-C3` | slide 9 | CT 2 | `"2. Trở kháng một pha: Z_ph = U_ph / I_ph"` | Tổng trở 1 pha |
| `F-TS-06` | TT | `DINH-C3` | slide 9 | CT 3 | `"3. Hệ số trượt định mức: s_n = (N_s - N_n)/N_n"` | **Lưu ý:** ảnh slide 9 in nhầm mẫu số $N_n$; Excel dùng đúng mẫu số $N_s$ |
| `F-TS-07` | TT | `DINH-C3` | slide 9 | CT 4 | `"4. Điện trở rotor: R_r ≈ s_n Z_n"` | với $Z_n = Z_{ph}$ |
| `F-TS-08` | TT | `DINH-C3` | slide 9 | CT 5 | `"5. Dòng điện định mức kênh d và q: I_sd,n ≈ √2 I_n √(1 - cosφ)"` | Biên độ dòng từ hóa trục $d$ |
| `F-TS-09` | TT | `DINH-C3` | slide 9 | CT 5 | `"I_sq,n ≈ √(2 I_n² - I_sd,n²)"` | Biên độ dòng mô-men trục $q$ |
| `F-TS-10` | TT | `DINH-C3`, `BTL-N4` | slide 10 (`DINH-C3`); tr. 21 (`BTL-N4`) | CT 6 (`DINH-C3`) | `"6. Tốc độ trượt: ω_sl,n = 2π f_n - N_n × 2π/60"` (`DINH-C3`); `"2π f_N - z_p n_N / 60 [·2π]"` (`BTL-N4`) | Slide 10 viết cho $p=1$; Excel nhân $p$ (`Params!D35 = 2`) đúng vật lý |
| `F-TS-11` | TT | `DINH-C3` | slide 10 | CT 7 | `"7. Hằng số thời gian mạch Rotor: T_r = I_sq,n / (ω_sl,n I_sd,n)"` | — |
| `F-TS-12` | TT | `DINH-C3` | slide 10 | CT 8 | `"8. Điện kháng rò: X_σ ≈ (sinφ - cosφ · I_sd,n/I_sq,n) (U_ph/I_ph)"` | Excel viết $\sin\varphi = \sqrt{1 - \cos^2\varphi}$ |
| `F-TS-13` | TT | `DINH-C3` | slide 10 | CT 9 | `"9. Điện kháng chính: X_s = 2π f_n L_s = √2 U_ph / I_sd,n - X_σ"` | — |
| `F-TS-14` | TT | `DINH-C3` | slide 11 | CT 10 | `"10. Điện trở stator: R_s ≈ R_r ≈ (ω_sl,n / (2π f_n)) × (I_sd,n/I_sq,n) X_s"` | Giả thiết xấp xỉ $R_s \approx R_r$ |
| `F-TS-15` | TT | `DINH-C3` | slide 11 | CT 11 | `"11. Hệ số rò: σ = 1 - L_m²/(L_s L_r) ≈ X_σ / X_s"` | — |
| `F-TS-16` | TT | `DINH-C3` | slide 11 | CT 12 | `"12. Hằng số thời gian mạch Stator: T_s = L_s/R_s ≈ X_s / (2π f_n R_s)"` | Thay CT10 vào dẫn tới $T_s \equiv T_r$ (hệ quả của CT10) |
| `F-TS-17` | TT | `DINH-C3` | slide 11 | CT 13 | `"13. Điện cảm rotor: L_r = T_r R_r"` | — |
| `F-TS-18` | TT | `DINH-C3` | slide 10 | CT 9 | `"X_s = 2π f_n L_s"` | Suy $L_s = X_s/\omega_s$ |
| `F-TS-19` | TT | `DINH-C3` | slide 11 | CT 14 | `"14. Hỗ cảm: L_m = √(L_s L_r (1 - σ))"` | — |
| `F-TS-20` | SR | — | — | — | Định nghĩa hiệu suất $\eta_{\text{đc}} = P_N / (P_N + \Sigma\Delta P)$ | Chuyển `@source-hunter-2` đối chiếu sách máy điện / `QUANG-VEC-EN` |
| `F-TS-21` | SR | — | — | — | Giản đồ công suất ĐC KĐB ($\Delta P_{Cu2} = \frac{s_n}{1-s_n} P_N$ bỏ qua tổn hao cơ/phụ) | Chuyển `@source-hunter-2` đối chiếu sách máy điện / `QUANG-VEC-EN` |
| `F-TS-22` | GD | — | — | — | Tách $\Delta P_{Cu1} = \Sigma\Delta P(1 - k_{Fe}) - \Delta P_{Cu2}$ | Dùng hệ số giả định $k_{Fe} = 0.3$ (`F-PA-37`) |
| `F-TS-23` | SR | — | — | — | Định luật Joule 3 pha: $\Delta P_{Cu1} = 3 I_{ph}^2 R_s$ | Chuyển `@source-hunter-2` đối chiếu sách máy điện |
| `F-TS-24` | GD | `SLIDE-NHOM` | slide 26 | — | `"Solver mạch T (Cột G)"` | 3 biến tối ưu hóa đặc thù cho `DRN71M4` |
| `F-TS-25` | TT | `DINH-B23` | tr. 3 | — | Sơ đồ thay thế một pha hình T: $R_s, X_{\sigma s}, X'_{\sigma r}, R'_r/s, X_\mu$ | Với bộ 14 CT: $L_{\sigma s} = L_s - L_m$, $L_{\sigma r} = L_r - L_m$ |
| `F-TS-26` | TT | `DINH-B23`, `DINH-C3` | tr. 3 (`DINH-B23`); slide 10 (`DINH-C3`) | — | Điện kháng $X = \omega_s L$ | $X_m, X_{\sigma s}, X_{\sigma r}$ |
| `F-TS-27` | TT | `DINH-B23` | tr. 3 | — | Nhánh rotor quy đổi `"R'_r / s"` | Đặt $a_1 = R'_r/s_n$ |
| `F-TS-28` | SR | `DINH-B23` | tr. 3 | — | Suy từ mạch song song $(R'_r/s + jX'_{\sigma r}) \parallel (jX_m)$ | Mẫu số $dd = |Z_r + Z_m|^2 = a_1^2 + (X_{\sigma r} + X_m)^2$ |
| `F-TS-29` | SR | `DINH-B23` | tr. 3 | — | Suy từ mạch song song $Z_r \parallel Z_m$ | Phần thực $R_p = \operatorname{Re}(Z_r \parallel Z_m)$ |
| `F-TS-30` | SR | `DINH-B23` | tr. 3 | — | Suy từ mạch song song $Z_r \parallel Z_m$ | Phần ảo $X_p = \operatorname{Im}(Z_r \parallel Z_m)$ |
| `F-TS-31` | SR | `DINH-B23` | tr. 3 | — | Nối tiếp $Z_s + (Z_r \parallel Z_m)$ | $|Z| = \sqrt{(R_s+R_p)^2 + (X_{\sigma s}+X_p)^2}$ |
| `F-TS-32` | SR | `DINH-B23` | tr. 3 | — | Định luật Ohm mạch 1 pha: $I_s = U_{ph}/|Z|$ | — |
| `F-TS-33` | SR | `DINH-B23` | tr. 3 | — | Hệ số công suất $\cos\varphi = \operatorname{Re}(Z)/|Z|$ | $\cos\varphi = (R_s + R_p)/|Z|$ |
| `F-TS-34` | SR | `DINH-B23` | tr. 3 | — | Chia dòng trong mạch song song $Z_r \parallel Z_m$ | $I_r' = I_s X_m / \sqrt{dd}$ |
| `F-TS-35` | SR | `DINH-B23` | tr. 3–4 | — | Công suất điện từ truyền qua khe hở $P_{\text{đt}} = 3 (I_r')^2 R_r'/s_n$ | $M = P_{\text{đt}} / \omega_{\text{đb,cơ}}$ (nhờ `@source-hunter-2` bổ sung trang `QUANG-VEC-EN`) |
| `F-TS-36` | SR | `DINH-B23` | tr. 3–4 | — | Biến đổi Thevenin phía stator của mạch hình T | $d_{th} = R_s^2 + (X_{\sigma s}+X_m)^2$, $U_{th} = U_{ph} X_m/\sqrt{d_{th}}$ |
| `F-TS-37` | SR | `DINH-B23` | tr. 3–4 | — | Biến đổi Thevenin trở kháng vào | $R_{th}, X_{th}$ của $Z_s \parallel Z_m$ |
| `F-TS-38` | SR | `DINH-B23` | tr. 4 | — | `"M_th = (3 U_s² / (2 ω_s)) × 1 / (R_s + √(R_s² + X_nm²))"` | Suy từ công thức mạch hình L tại `DINH-B23` tr. 4 bằng biến đổi Thevenin mạch hình T (`F-TS-36..37`): thay $U_s \to U_{th}$, $R_s \to R_{th}$, $X_{nm} \to X_{th}+X_{\sigma r}$, $\omega_s \to \omega_{\text{đb,cơ}}$ |
| `F-TS-39` | GD | `SLIDE-NHOM` | slide 26 | — | `"Sai số sau hiệu chỉnh ... Đạt ≤ 5%"` | Sai số tương đối $\varepsilon = X_{\text{mô hình}}/X_{\text{nhãn}} - 1$ |
| `F-TS-40` | GD | `SLIDE-NHOM` | slide 26 | — | Tiêu chí sai số lớn nhất $\varepsilon_{\max}$ & hàm mục tiêu $SS = \sum \varepsilon^2$ | Dùng cho Excel Solver |

---

## 6. Sheet `Thiet_bi` (`F-TB-01` .. `F-TB-18`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-TB-01` | SR | — | — | — | $\varphi_N = \arccos(\cos\varphi_N)$ | Chuyển `@source-hunter-2` kiểm tra sơ đồ vòng tròn trong `KHANH-CAUTRUC` / `QUANG-VEC-EN` / sách máy điện |
| `F-TB-02` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Hệ số vòng tròn $b = \lambda_K + \sqrt{\lambda_K^2 - 1}$ (Excel ghi `Bài 4 [R5]`, nhưng `DINH-B4` tr. 20 không có công thức này) |
| `F-TB-03` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Dòng từ hóa không tải $I_0 = I_N(\sin\varphi_N - \cos\varphi_N/b)$ |
| `F-TB-04` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Dòng mô-men định mức $I_{q,N} = \sqrt{I_N^2 - I_0^2}$ |
| `F-TB-05` | — | *(chưa có ở H1)* | — | — | Chuyển `@source-hunter-2` | Dòng đỉnh $I_{\text{đỉnh}} = \sqrt{I_0^2 + (I_{q,N} M_{\max}/M_N)^2}$ |
| `F-TB-06` | TT | `DINH-B4` | tr. 20 | — | `"Chọn I_NL ≥ (1,2 - 1,5) I_s (1,5 với tải khởi động nặng)"` | Giá trị cụ thể $1.5 I_{Hd}$ trong `1 phút/10 phút` chuyển `@source-hunter-2` (`ABB-ACS380`) |
| `F-TB-07` | TT | `DINH-B4` | tr. 7 | — | `"M_gt(t) = M_c(t) + J dω/dt"` | Khi hãm $a_{\max}$, lực hãm $F_h = \delta M_\Sigma a_{\max} - F_c$ (ghi nhận nghi vấn bỏ sót $J_{BMot}$) |
| `F-TB-08` | SR | `DINH-B4` | tr. 7 | — | `"P_gt = M_gt(t)·ω(t)"` | Công suất cơ về DC-link khi hãm: $P_{dc} = F_h v_{\max} \eta \eta_{\text{đc}} \eta_{inv}$ |
| `F-TB-09` | SR | `DINH-B4` | tr. 7 | — | Như `F-TB-08` | Tại $a^*$: $P_{dc}^* = \max(0, -M_{h,0})\omega_m \eta_{\text{đc}} \eta_{inv}$ |
| `F-TB-10` | SR | `DINH-B4` | tr. 44 | — | Sơ đồ mạch động lực biến tần có bộ chopper xả qua $R_h$ | Từ $P = U_{chop}^2/R \implies R_{up} = U_{chop}^2/P_{dc}$ |
| `F-TB-11` | SR | `DINH-B4` | tr. 44 | — | Kết hợp `F-TB-10` với giới hạn $R_{\max}$ của biến tần (`ABB-ACS380`) | $R_{h,\max} = \min(R_{up}, R_{\max})$ |
| `F-TB-12` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`ABB-ACS380`, Danotherm) | $R_{h,\min}$ và $R_h = 210\,\Omega$ |
| `F-TB-13` | SR | `DINH-B4` | tr. 44 | — | Định luật Joule trên điện trở hãm $R_h$ khi chopper dẫn | $P_{\text{chop}} = U_{chop}^2/R_h$ |
| `F-TB-14` | SR | `TCVN4244`, `SLIDE-NHOM` | tr. 15 (`TCVN4244`, PDF tr. 11); slide 39 (`SLIDE-NHOM`) | §1.5.3.3 (`TCVN4244`) | Hệ số an toàn phanh di chuyển (`TCVN4244`); thử mô-men trước mở phanh (`SLIDE-NHOM`) | $M_{B,\min} = \max(k_p M_c,\, k_{\text{thử}} M_{hold})$ |
| `F-TB-15` | SR | `DINH-B4`, `DINH-B3` | tr. 43 (`DINH-B4`); tr. 5 (`DINH-B3`) | — | `"F_k = f.G"`; quy đổi mô-men $M = F k_{qđ} \eta$ | Cận trên không trượt bánh khi phanh: $M_{B,\max} = F_{\text{bám}} k_{qđ} \eta$ |
| `F-TB-16` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-BE`) | Mô-men phanh chọn `BE1`: $M_B = 5\text{ N·m}$ |
| `F-TB-17` | TT | `DINH-B3` | tr. 5 | — | `"M_qd = M_T / (η_T · i_hs)"` | Suy mô-men đầu ra hộp số: $M_{\text{ra}} = M_{\max} i_{\text{thực}} \eta$ |
| `F-TB-18` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-R`, `ABB-ACS380`) | $M_{a,\max} = 1550\text{ N·m}$, cầu chì `OFAF000H4`, contactor `AF09-30-10-13` |

---

## 7. Sheet `Kiem_tra` (`F-KT-01` .. `F-KT-20`)

| Mã | Mức | Khóa | Trang / Slide | Số CT trong TL | Trích ngắn nguyên văn | Ghi chú |
|---|---|---|---|---|---|---|
| `F-KT-01` | TT | `SCURVE-SIM` | tr. 7 | CT (50) | `"v_max * J >= a_max²"` | Kiểm tra $v_{\lim} = (a^*)^2/\rho^* < v_{\max}$ (đủ 7 đoạn) |
| `F-KT-02` | TT | `DEBAI` | tr. 1 | Đề 0~9 | `"Gia tốc cực đại : a ≤ 0.5 m/s2"` | $a^* \le a_{\max}$ |
| `F-KT-03` | TT | `DEBAI` | tr. 1 | Đề 0~9 | `"Độ giật cực đại : ρ ≤ 2 m/s3"` | $\rho^* \le \rho_{\max}$ |
| `F-KT-04` | SR | `DINH-B4` | tr. 43 | — | `"Truyền lực ma sát trượt Fk = f.G"` | $k_{\text{bám}}(a^*) = F_{\text{bám}}/(F_c + \delta M_\Sigma a^*) \ge 1.2$ (ngưỡng $1.2$ chuyển `@source-hunter-2`) |
| `F-KT-05` | SR | `DINH-B4` | tr. 43 | — | Như `F-KT-04` | $k_{\text{bám}}(a_{\max}) = F_{\text{bám}}/(F_c + M_\Sigma a_{\max}) \ge 1.2$ (không nhân $\delta$) |
| `F-KT-06` | GD | — | — | — | Ngưỡng sai lệch tốc độ $\le 5\%$ (`SRS-PERM-02`) | $|i_{yc}/i_{\text{thực}} - 1| \le 0.05$ |
| `F-KT-07` | TT | `DINH-B4` | tr. 11 | — | Chọn động cơ theo phát nhiệt | $P_N \ge P_{N,yc}$ |
| `F-KT-08` | TT | `DINH-B4` | tr. 12 | — | Phù hợp mô-men và tốc độ định mức | $M_N \ge M_{N,yc}$ |
| `F-KT-09` | TT | `DINH-B4` | tr. 12 | — | Kiểm tra khả năng quá tải | $M_K(-10\%) \ge M_{K,yc}$ |
| `F-KT-10` | TT | `DINH-B4` | tr. 20 | — | Chọn dòng liên tục biến tần $\ge$ dòng động cơ | $I_N \le I_{Hd}$ (thông số $I_{Hd}$ thuộc `ABB-ACS380`) |
| `F-KT-11` | TT | `DINH-B4` | tr. 20 | — | `"I_NL ≥ (1,2 - 1,5) I_s"` | $I_{\text{đỉnh}} \le 1.5 I_{Hd}$ |
| `F-KT-12` | SR | `DINH-B4` | tr. 44 | — | Công suất hãm xả qua chopper không vượt giới hạn biến tần | $P_{dc}(a_{\max}) \le 1000 P_{BRmax}$ (`P_BRmax` thuộc `ABB-ACS380`) |
| `F-KT-13` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`ABB-ACS380`) | $R_h \ge R_{h,\min}$ |
| `F-KT-14` | SR | `DINH-B4` | tr. 44 | — | Kết hợp `F-TB-11`, `F-TB-12` | $R_h \le R_{h,\max}$ |
| `F-KT-15` | TT | `TCVN4244` | tr. 15 (PDF tr. 11) | §1.5.3.3 | Hệ số an toàn phanh cơ cấu di chuyển | $M_B \ge M_{B,\min}$ |
| `F-KT-16` | SR | `DINH-B4` | tr. 43 | — | Không trượt bánh khi phanh | $M_B \le M_{B,\max}$ |
| `F-KT-17` | — | *(catalogue)* | — | — | Chuyển `@source-hunter-2` (`SEW-R`) | $M_{\text{ra}} \le M_{a,\max}$ |
| `F-KT-18` | GD | `CONTEXT`, `SLIDE-NHOM` | mục 4.2 (`CONTEXT`); slide 26 (`SLIDE-NHOM`) | — | `"đều sai lệch < 5%"` | $\varepsilon_{\max,\text{hc}} \le 0.05$ |
| `F-KT-19` | SR | — | — | — | Từ `F-PT-08`, `F-PT-09` | $R_{\max} \le R_{cp}$ ($p_{cp}$ chuyển `@source-hunter-2`) |
| `F-KT-20` | GD | — | — | — | Tổng hợp `COUNTIF(E2:E20,"KHÔNG ĐẠT") = 0` | Kiểm tra toàn bộ 19 điều kiện |
