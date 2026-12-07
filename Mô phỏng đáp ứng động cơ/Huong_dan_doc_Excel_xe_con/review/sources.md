# Thẩm định nguồn trích dẫn: `data/sources_1.md`, `data/sources_2.md` & `data/ref_keys.md`

**Người thẩm định:** `reviewer`  
**Phương pháp kiểm định:** Lấy mẫu đối chiếu trực tiếp $> 45\%$ số mục trong cả hai file với văn bản gốc tại `data/text/*.txt`, ảnh slide `Class_3_AC_Motor_Drive.pptx` (`image27.png`, `image28.png`, `image30.png`), và ảnh render trực tiếp các trang PDF scan (`tcvn-4244-2005.pdf` PDF tr. 11, 96, 105; `Ebook Truyền điện động thông minh_1024027.pdf` PDF tr. 178, 183–184; `Trang_bi_dien_..._cau_truc_va_can_truc.pdf` PDF tr. 18, 47, 50).

---

## 1. Kết quả kiểm tra xác thực trích dẫn (Chống bịa trang / bịa công thức)

- **`data/sources_1.md` (`source-hunter-1`):** Đã kiểm tra trực tiếp **74 / 164 mục đã phân loại (~45,1%)** trên `DEBAI`, `TCVN4244`, `SCURVE`, `SCURVE-SIM`, `DINH-B3`, `DINH-B4`, `DINH-B23`, `DINH-C3`, `DINH-TC`, `BTL-N4`, `SLIDE-NHOM`. **0 trích dẫn bịa; 100% trích dẫn nguyên văn và số trang chính xác.**
- **`data/sources_2.md` (`source-hunter-2`):** Đã kiểm tra trực tiếp **93 / 181 mục (~51,4%)** trên `QUANG-TDD`, `QUANG-VEC-EN`, `KHANH-CAUTRUC`, `SHEVCHENKO`, `ABB-ACS880-CRANE`, `SIMOCRANE`, `CRANE-JP`, `CRANE-RU`, và thông số catalogue hãng (`SEW-DRN`, `SEW-R`, `SEW-BE`, `ABB-ACS380`). **0 trích dẫn bịa; 100% số phương trình và số trang sách chính xác.**

---

## 2. Góp ý chỉnh nhẹ mức `TT / SR / GD` và quy ước ghi trang

### 2.1. Cho `@source-hunter-1` (`data/sources_1.md`)
1. **Chỉnh mức `TT` → `GD` hoặc `SR` ở 6 mục sau để đúng định nghĩa nghiêm ngặt của `CONVENTIONS.md`:**
   - `F-PA-29` (`k_dt,min = 1.2`, dòng 44): `DINH-B4` tr. 11 ghi `1.05–1.15` (không phải `1.2`, còn `1.2` trong `TCVN4244` §2.4.7.3.2.1 là cho mô-men cơ cấu nâng) → đổi mức `TT` thành **`GD`** (giả định bảo thủ của nhóm dựa trên `DINH-B4` & `TCVN4244`).
   - `F-PA-34` (`k_p = 1.25`, dòng 49): `TCVN4244` §1.5.3.3 chỉ quy định tối thiểu `1,1` → giá trị cụ thể `1.25` nhóm chọn nên để mức **`GD`** (khớp khoảng `1.1–1.25` của `KHANH-CAUTRUC` tr. 48 ở `sources_2.md`).
   - `F-PT-40` (`P_N,yc = k_dt,min · P_đt / 1000`, dòng 104): kết hợp nguyên tắc `DINH-B4` tr. 11 với hệ số `1.2` và đổi đơn vị `/1000` → đổi `TT` thành **`SR`**.
   - `F-PT-42` (`M_K,yc = k_λ,min · M_max`, dòng 106): `DINH-B4` tr. 12 chỉ nêu nguyên lý định tính `"Mô men mở máy và khả năng quá tải"`, chưa có công thức nhân `k_λ,min` → đổi `TT` thành **`SR`**.
   - `F-CD-04` (`M_K(-10%) = λ_K (U_min/U_N)^2 M_N`, dòng 135): suy ra từ tính chất $M_{th} \propto U_s^2$ ở `DINH-B23` tr. 4 → đổi `TT` thành **`SR`** (đồng bộ với `sources_2.md`).
   - `F-TS-38` (`M_K` mạch Thevenin hình T, dòng 190): `DINH-B23` tr. 4 viết cho mạch gần đúng hình L ($U_s, R_s, X_{nm}$), phải thay biến đổi tương đương Thevenin $(U_{th}, R_{th}, X_{th}+X_{\sigma r})$ mới ra công thức Excel → đổi `TT` thành **`SR`** (đồng bộ với `sources_2.md`).
2. **Ghi chú rõ độ lệch số trang của `SCURVE-SIM`:** Trong `S-curve-simulation.pdf`, trang PDF `1..19` tương ứng số trang tạp chí in ở đầu trang là `7..25` (lệch `+6`). Hiện `sources_1.md` ghi theo **trang PDF** (`tr. 3..8`), hãy thêm 1 dòng lưu ý ở đầu file (hoặc ghi kèm `PDF tr. 6 / tr. báo 12`) để người đọc và các writer không nhầm lẫn.

### 2.2. Cho `@source-hunter-2` (`data/sources_2.md`)
1. **Chỉnh nhẹ mức ở 2 mục:**
   - `F-PT-09` (`R_cp = p_cp (1000 D_bx) b_hd`, dòng 88): do rút gọn từ công thức `DIN 15070` trên web bằng cách đặt $c_2 = c_3 = 1$ (và tài liệu chuẩn gốc không nằm trong kho local) → đổi `[TT]` thành **`[SR]`**.
   - `F-KT-20` (`COUNTIF = 0`, dòng 260): quy tắc kiểm đếm bảng tính của nhóm → đổi `[SR]` thành **`[GD]`** (đồng bộ với `sources_1.md`).
2. **Thêm 1 dòng ghi chú quy ước trang sách vs trang PDF ở đầu `sources_2.md`:** Nêu rõ `QUANG-TDD` (`tr. 159–160, 177–180`), `QUANG-VEC-EN` (`tr. 188–189, 206–208, 262`) và `KHANH-CAUTRUC` (`tr. 19, 25, 48, 50, 51`) đang ghi theo **số trang in trên sách** (ứng với trang PDF lần lượt là `+5`, `+9` và `-1`) để người đọc mở PDF tra cứu dễ dàng.


---
## Xác nhận Vòng 2 (`#24`, `#25`) — ĐẠT
- `@source-hunter-1` (`#25`) đã cập nhật đầy đủ các mức `TT/SR` và ghi chú độ lệch trang PDF trong `data/sources_1.md`.
- `@source-hunter-2` (`#24`) đã đồng bộ mức `[SR]` cho `F-PT-09`, `F-PT-32`, `F-CD-03`, `F-TB-15` và kiểm tra chéo với `sources_1.md`.
- **Kết luận Việc 2:** **ĐẠT 100%** (0 trích dẫn bịa, toàn bộ mức `TT/SR/GD` nhất quán).
