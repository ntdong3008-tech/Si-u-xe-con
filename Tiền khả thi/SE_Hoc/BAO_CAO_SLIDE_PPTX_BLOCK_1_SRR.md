# BÁO CÁO KỊCH BẢN & Bố CỤC SLIDE POWERPOINT — KHỐI 1: PHÂN TÍCH YÊU CẦU KỸ THUẬT & RÀO CHẮN VẬT LÝ (GATE `SRR-EVT` v2.0 — HUST TEMPLATE)

> **Mã tài liệu:** `PPTX-BLUEPRINT-BLOCK1-SRR-v2.0`
> **Dự án:** Thiết kế Hệ truyền động Cơ cấu Di chuyển Xe con Cầu trục $10\text{ tấn}$ (`NHÓM 8.5-EMG`)
> **Bản mẫu PowerPoint (Template gốc bắt buộc):** [`Mô tả nguyên lý công nghệ.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/M%C3%B4%20t%E1%BA%A3%20nguy%C3%AAn%20l%C3%BD%20c%C3%B4ng%20ngh%E1%BB%87.pptx) kết hợp hình sơ đồ cắt sẵn từ [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx)
> **Cổng kiểm duyệt (Gate Review):** `SRR` (*System Requirements Review*) tích hợp `EVT` (*Engineering Verification Test* — Tiền kiểm toán Simulink)
> **Tiêu chuẩn áp dụng:** [`SLIDE_PPTX_RULES_SE.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/SLIDE_PPTX_RULES_SE.md) + [`SE_RULES.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/SE_RULES.md) + **NASA SP-2016-6105** + **ISO/IEC/IEEE 29148**
> **Nguồn dữ liệu cô đọng:** 7 tài liệu Khối 1 (`SRS`, `Boundary Diagram`, `P-Diagram`, `RTM`, `DVP&R`, `SRR Gate Review`, `Simulink Pre-Audit`) + `SRS-diagram.pptx` (`10 slides`) + `Hinh_3_2_Quy_dao_S_curve.jpg` & `Hinh_3_3_Dac_tinh_4_goc_phan_tu.jpg`
> **Quy mô bộ Slide:** **22 Slides** (**16 Main Deck Slides** cho $15\text{ phút}$ báo cáo chính thức + **6 Backup/Appendix Slides** cho $10\text{ phút}$ hỏi đáp bảo vệ Hội đồng)

---

## I. MA TRẬN ÁNH XẠ "TỪ 7 BÁO CÁO DÀI + `SRS-diagram.pptx` SANG 16 MAIN + 6 BACKUP SLIDES"

| Nguồn dữ liệu gốc (`Block 1` + `Báo cáo hàng tuần`) | Quy mô gốc | Vấn đề nếu copy nguyên văn lên Slide | Giải pháp cô đọng theo `SLIDE_PPTX_RULES_SE.md` v2.0 | Slide đích |
| :--- | :--- | :--- | :--- | :--- |
| **Slide 1 của `Mô tả nguyên lý công nghệ.pptx` & `SRS-diagram.pptx`** | 1 Slide bìa HUST | Cần đồng bộ 100% nhận diện `NHÓM 8.5-EMG` | **Sao chép nguyên bản 100% Slide 1** (`slideLayout1`) + chèn dòng phụ đề `Khối 1 — Gate SRR-EVT` | **Slide 01** |
| [`SRS_Tam_ung_Yeu_cau_Ky_thuat.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/SRS_Tam_ung_Yeu_cau_Ky_thuat.md) | 183 dòng, **26 mã `REQ`** (7 nhóm A–G) | Bảng 26 dòng `REQ` bất khả thi để đọc trên 1 slide | Nhóm thành **4 Slide theo cụm chức năng cốt lõi** (Động lực học, Chất lượng điều khiển, Chế độ 4Q & Quá tải, An toàn & Giao diện); bảng đầy đủ 26 dòng đẩy xuống `Backup B1-1 & B1-2` | **Slide 02, 05, 06, 07, 08** (`+ B1-1, B1-2`) |
| [`So_do_Ranh_gioi_He_thong_Boundary_Diagram.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/So_do_Ranh_gioi_He_thong_Boundary_Diagram.md) + `SRS-diagram.pptx` (Slide 5–8) | 140 dòng, 12 dòng ICD + 4 ảnh cắt sẵn | Nhét cả sơ đồ tổng và bảng 12 luồng vào 1 slide gây rối | Tách thành **2 Slide trực quan**: **Slide 03** (Sơ đồ Ranh giới 3 phân vùng dùng ảnh `Slide 5` của `SRS-diagram.pptx`) & **Slide 04** (3 ảnh zoom chi tiết `Slide 6, 7, 8` của `SRS-diagram.pptx` + Bảng 5 luồng giao diện `ICD` cốt lõi) | **Slide 03, 04** (`+ B1-3`) |
| [`So_do_Tham_so_P_Diagram.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/So_do_Tham_so_P_Diagram.md) + `SRS-diagram.pptx` (Slide 9) | 150 dòng, 5 khối biến số + 6 kịch bản nhiễu `N1..N6` | Quá nhiều chữ giải thích cơ chế đối kháng | Tách thành **2 Slide**: **Slide 09** (Sơ đồ 5 khối P-Diagram lấy từ `Slide 9` của `SRS-diagram.pptx`) + **Slide 10** (Ma trận Đối kháng 6 Nhiễu cực단 `N1..N6` $\leftrightarrow$ `C1..C6`) | **Slide 09, 10** (`+ B1-4`) |
| [`Ma_tran_Truy_xuat_RTM.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Ma_tran_Truy_xuat_RTM.md) | 109 dòng, ma trận 26 hàng $\times$ 7 cột | Bảng 26 hàng vỡ font hoàn toàn | Biểu diễn bằng **Sơ đồ Phễu Truy xuất 2 chiều (Bi-directional Traceability Funnel)** (`14 Need` $\leftrightarrow$ `26 REQ` $\leftrightarrow$ `21 Spec` $\leftrightarrow$ `14 Test`, đạt `100% Zero Orphan / Zero Gold-Plating`) | **Slide 11** (`+ B1-5`) |
| [`Ke_hoach_Kiem_chung_DVPR.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Ke_hoach_Kiem_chung_DVPR.md) + `Hinh_3_2`, `Hinh_3_3` | 154 dòng, 14 `DV-01..14` + 4 kịch bản `TS-01..04` | Dàn trải 14 bài test làm mất trọng tâm | Tách thành **2 Slide**: **Slide 12** (4 Kịch bản Mô phỏng Chuẩn hóa `TS-01..TS-04` kèm hình `Hinh_3_2` & `Hinh_3_3`) + **Slide 13** (Top 6 bài test `DVP&R` sát hạch gắt nhất) | **Slide 12, 13** (`+ B1-6`) |
| [`Tien_Kiem_toan_Mô_phong_Simulink_Block1.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Tien_Kiem_toan_M%C3%B4_phong_Simulink_Block1.md) | 96 dòng, 4 phương trình vi phân & rào chắn giải tích | Công thức dài dòng nếu không đóng khung | Đóng gói thành **1 Slide Điểm nhấn Kỹ thuật (`Highlight Slide`)**: Giải phẫu Toán học Lọc Đạo hàm `Derivative Filter` $N/(1+N/s)$ triệt tiêu gai dòng $I_{\text{peak}} > 1.5\cdot I_{\text{đm}}$ | **Slide 14** |
| [`Bien_ban_Rao_chan_Ky_thuat_SRR_Gate_Review.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Bien_ban_Rao_chan_Ky_thuat_SRR_Gate_Review.md) + Slide 10 `SRS-diagram.pptx` | 91 dòng, 7 tiêu chí `SRR` + 4 tiêu chí `EVT` | Bảng 11 dòng chữ dày | **Slide 15**: **Bảng Quyết định Gate `SRR-EVT` (`11/11 PASS`)** & Bàn giao sang Khối 2; **Slide 16**: **Tài liệu tham khảo & `THANK YOU !`** (`slideLayout4`) | **Slide 15, 16** |

---

## II. BẢN THIẾT KẾ CHI TIẾT TỪNG SLIDE — MAIN DECK (SLIDE 01 ĐẾN SLIDE 16)

---

### SLIDE 01: TRANG BÌA (TITLE SLIDE — BẢN SAO NGUYÊN BẢN SLIDE 1 CỦA TEMPLATE HUST)
- **Layout & Tọa độ Khung chuẩn HUST:**
  - Sử dụng **`slideLayout1`** của file [`Mô tả nguyên lý công nghệ.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/M%C3%B4%20t%E1%BA%A3%20nguy%C3%AAn%20l%C3%BD%20c%C3%B4ng%20ngh%E1%BB%87.pptx) (hoặc Slide 1 tương đương trong [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx) có nền tòa nhà C1 Bách Khoa + khung viền góc phải trên/trái dưới).
  - **Giữ nguyên 100% các phần tử nhận diện của Nhóm:**
    1. **Logo ĐHBK Hà Nội (`image5.png`):** `pos=(1.00", 0.37"), size=(2.23" x 0.67")`.
    2. **Tiêu đề chính Đề tài:** `pos=(0.81", 1.75"), size=(11.98" x 1.38")` — Font `Arial` hoặc `Segoe UI`, **48pt Bold**, Màu Đỏ Bách Khoa `#C00000`:
       `THIẾT KẾ HỆ TRUYỀN ĐỘNG CƠ CẤU XE CON CẦU TRỤC`
    3. **Phụ đề Cổng kiểm duyệt Khối 1 (bổ sung ngay dưới tiêu đề chính):** `pos=(0.81", 3.12"), size=(11.50" x 0.55")` — Font `Arial` hoặc `Segoe UI`, **20pt Bold**, Màu Xanh Navy `#0E2841`:
       `BÁO CÁO TIẾN ĐỘ KHỐI 1 (GATE SRR-EVT): ĐẶC TẢ YÊU CẦU HỆ THỐNG (SRS), SƠ ĐỒ RANH GIỚI, P-DIAGRAM, RTM & DVP&R`
    4. **Tên Nhóm:** `pos=(0.81", 3.79"), size=(3.60" x 0.40")` — **24pt Bold**, Màu Đen `#000000`:
       `NHÓM 8.5-EMG`
    5. **Danh sách thành viên Cột 1:** `pos=(0.81", 4.19"), size=(3.91" x 1.66")` — **20.5pt Regular**, Màu `#000000`:
       - `Đinh Hoàng Long-20222059`
       - `Lê Tuấn Minh-20232177`
       - `Trần Trọng Hiệp-20232089`
    6. **Danh sách thành viên Cột 2:** `pos=(4.38", 4.19"), size=(4.47" x 1.66")` — **20.5pt Regular**, Màu `#000000`:
       - `Lê Văn Anh-20231929`
       - `Nguyễn Đức Anh-20231939`
       - `Hoàng Minh Ngọc-20232205`
    7. **Giảng viên hướng dẫn:** `pos=(0.68", 6.18"), size=(7.95" x 0.52")` — **24pt Bold**, Màu `#000000`:
       `Giảng viên hướng dẫn: TS. Nguyễn Duy Đỉnh`
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn mới:** Giữ nguyên **Slide 1** khi nhân bản từ file `Mô tả nguyên lý công nghệ.pptx` (hoặc `SRS-diagram.pptx`). Chỉ cần thêm 1 Textbox phụ đề `BÁO CÁO TIẾN ĐỘ KHỐI 1 (GATE SRR-EVT)...` tại `pos=(0.81", 3.12")`.
- **Ghi chú Thuyết trình (Speaker Notes — ~30s):**
  > *"Kính chào thầy Nguyễn Duy Đỉnh và Hội đồng. Tiếp nối báo cáo Khối 0 (Gate MCR) đã chốt phạm vi đề tài và kiến trúc biến tần 4 góc phần tư điều khiển FOC có Encoder, hôm nay nhóm 8.5-EMG xin trình bày Báo cáo Tiến độ Khối 1 (Cổng rà soát Yêu cầu Hệ thống SRR tích hợp Tiền kiểm toán EVT). Nhiệm vụ của Khối 1 là chuyển hóa 14 nhu cầu ban đầu thành bộ 26 Yêu cầu Kỹ thuật định lượng (SRS), khóa chặt Sơ đồ Ranh giới, Sơ đồ P-Diagram, Ma trận Truy xuất RTM và Kế hoạch Kiểm chứng DVP&R trước khi bước sang tính chọn phần cứng ở Khối 2."*

---

### SLIDE 02: TỔNG QUAN KIẾN TRÚC TÀI LIỆU KHỐI 1 (`SRS` $\to$ `BOUNDARY` $\to$ `P-DIAGRAM` $\to$ `RTM` $\to$ `DVP&R`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `I. TỔNG QUAN KHỐI 1 — KIẾN TRÚC RÀO CHẮN KỸ THUẬT (SRR-EVT)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Khối 1 chuyển hóa 14 Nhu cầu Khối 0 thành 26 Yêu cầu Kỹ thuật (`REQ`), khóa chặt ranh giới vật lý và kịch bản kiểm chứng Simulink**
- **Bố cục Hình ảnh / Bảng biểu (4 Thẻ Quy trình Ngang + 3 Hộp KPI Đạt Chuẩn):**
  - **Hàng trên (`y=1.65" .. 3.55"`): 4 Thẻ KPI Tổng quan Khối 1 (`3.00" x 1.85"` mỗi thẻ, nền `#F2F4F8`, viền `#0E2841`):**
    1. **Card 1 (`26 REQ`):** **100% Định lượng** (`REQ-A01` $\to$ `REQ-G03`), 0% từ ngữ mơ hồ, gắn nhãn xác minh `[A]` / `[S]` / `[I]`.
    2. **Card 2 (`12 Luồng ICD`):** **Khóa 3 Phân vùng Ranh giới** (Môi trường ngoài $\leftrightarrow$ Hệ truyền động xe con $\leftrightarrow$ Khung tải $14,244\text{ kg}$).
    3. **Card 3 (`6 Nhiễu N1..N6`):** **Khóa Sơ đồ P-Diagram** đối kháng sụt áp $-15\%$, cáp ướt $\mu=0.12$, tăng điện trở rô-to $+35\%$, tải lắc $\theta(t)$.
    4. **Card 4 (`14 Bài Test DV`):** **Truy xuất 2 chiều 100% (`RTM`)** gắn với 4 kịch bản Simulink chuẩn hóa `TS-01..TS-04` (`0 Orphan / 0 Gold-Plating`).
  - **Hàng dưới (`y=3.80" .. 6.65"`): Sơ đồ Luồng Liên kết 7 Tài liệu Khối 1 (`12.65" x 2.80"`):**
    - Chuỗi 5 khối mũi tên ngang:
      $$\text{Khối 0 (14 Need + 21 Spec)} \longrightarrow \textbf{1. SRS (26 REQ)} \longrightarrow \textbf{2. Boundary (12 ICD) + 3. P-Diagram (N1..N6)} \longrightarrow \textbf{4. RTM (100\%)} \longrightarrow \textbf{5. DVP\&R (14 DV) + 6. Simulink Audit} \longrightarrow \textbf{7. Gate SRR-EVT (PASS)}$$
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh bitmap ngoài:** Slide này dùng **4 Card KPI + Sơ đồ mũi tên 5 bước** vẽ trực tiếp bằng PowerPoint Shapes để định hướng toàn bộ câu chuyện của Khối 1.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Thưa thầy, để tránh tình trạng tính toán rời rạc hoặc mô phỏng Simulink không khớp với thuyết minh, toàn bộ Khối 1 được tổ chức thành một chuỗi 7 văn kiện liên hoàn. Từ 14 nhu cầu của Khối 0, nhóm phân rã thành 26 yêu cầu kỹ thuật định lượng (SRS), xác lập 12 giao diện vật lý trên Sơ đồ Ranh giới, nhận diện 6 nhiễu cực đoan trên P-Diagram, nối dây truy xuất 2 chiều đạt 100% trên RTM và đóng gói thành 14 bài kiểm thử DVP&R trước khi thông qua cổng SRR-EVT."*

---

### SLIDE 03: SƠ ĐỒ RANH GIỚI HỆ THỐNG TỔNG THỂ (`SYSTEM BOUNDARY DIAGRAM` — 3 PHÂN VÙNG)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `II. SƠ ĐỒ RANH GIỚI HỆ THỐNG (SYSTEM BOUNDARY DIAGRAM)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Ranh giới hệ thống phân tách rõ 3 phân vùng: Nguồn & Người vận hành (Ngoài) $\leftrightarrow$ Truyền động Xe con (Trong) $\leftrightarrow$ Cụm Tải (Ngoài)**
- **Bố cục Hình ảnh / Bảng biểu (1 Hình trung tâm lớn + 3 Callout Box chân trang):**
  - **Khung Hình trung tâm (`pos=(0.34", 1.60"), size=(12.65" x 4.30")`):** Hiển thị Sơ đồ Ranh giới Hệ thống 3 phân vùng (Môi trường ngoài bên trái $\to$ Hệ truyền động xe con ở giữa trong khung nét đứt $\to$ Phần tải bên phải).
  - **3 Hộp tóm tắt phân vùng (`pos=(0.34", 6.00"), size=(12.65" x 0.90")`, chia 3 cột ngang):**
    1. **Phân vùng 1 — Môi trường ngoài (Trái):** Lưới điện $3\text{ pha } 380\text{ VAC} \pm 10\%$, Người vận hành (Tay bấm / Cabin), Đường ray & Dầm chính ($L_{\text{ray}} = 20\text{ m}$).
    2. **Phân vùng 2 — Hệ truyền động Xe con (`IN-SCOPE`, Giữa):** Biến tần $4\text{Q}$ + Điện trở hãm $R_{\text{brake}}$ + Bộ tạo quỹ đạo S-curve + Động cơ KĐB 3 pha + Hộp giảm tốc & Bánh xe + Vòng phản hồi Encoder & Phanh điện từ.
    3. **Phân vùng 3 — Phần tải (`EXTERNAL LOAD`, Phải):** Khung xe con ($1,800\text{ kg}$) + Cơ cấu nâng hạ ($222\text{ kg}$) + Hàng hóa ($Q = 12,222\text{ kg}$) $\Rightarrow M_\Sigma = 14,244\text{ kg}$.
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Nguồn lấy ảnh có sẵn:** Mở file [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx) tại thư mục `Báo cáo hàng tuần\`, vào **Slide 5** (sơ đồ ranh giới tổng thể ghép từ 3 khối `Picture 6`, `Picture 8`, `Picture 9` — file ảnh gốc trong media là `image7.png`).
  - **Vị trí & Kích thước chèn:** Copy cụm hình ở **Slide 5 của `SRS-diagram.pptx`** dán vào chính giữa `pos=(0.50", 1.62"), size=(12.30" x 4.20")`.
  - **Chú thích dưới ảnh (`12pt Italic`, `#595959`):** `Hình 2.1. Sơ đồ Ranh giới Hệ thống (System Boundary Diagram) 3 phân vùng của Cơ cấu di chuyển xe con cầu trục 10 tấn.`
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Trên Slide 03 là Sơ đồ Ranh giới Hệ thống tổng thể đã được nhóm thiết kế chi tiết. Đường nét đứt ở giữa đóng khung phạm vi thiết kế (In-Scope) của Đề tài 8.5, bao gồm từ đầu vào tủ biến tần 4Q, bộ tạo quỹ đạo S-curve, động cơ KĐB 3 pha, hộp giảm tốc, bánh xe chủ động cho tới vòng phản hồi Encoder và phanh điện từ. Bên trái là môi trường cấp nguồn và lệnh điều khiển; bên phải là khối tải cơ học tổng cộng 14,244 kg tác động ngược lại trục động cơ."*

---

### SLIDE 04: GIẢI PHẪU CHI TIẾT 3 PHÂN VÙNG & BẢNG ĐẶC TẢ GIAO DIỆN VẬT LÝ (`ICD`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `II. SƠ ĐỒ RANH GIỚI HỆ THỐNG — GIAO DIỆN VẬT LÝ (ICD)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **12 luồng giao diện vật lý (`ICD`) định lượng hóa toàn bộ trao đổi Năng lượng, Cơ học và Tín hiệu qua biên hệ thống**
- **Bố cục Hình ảnh / Bảng biểu (Cột Trái 42%: 3 Hình cắt chi tiết từ Slide 6–8 của `SRS-diagram.pptx` | Cột Phải 58%: Bảng 6 Luồng ICD Trọng tâm):**
  - **Cột Trái (`pos=(0.34", 1.65"), size=(5.10" x 5.05")`):** Đặt 3 khung ảnh xếp dọc minh họa 3 phân vùng cắt phóng to từ `SRS-diagram.pptx` (Slide 6: Môi trường ngoài; Slide 7: Hệ truyền động xe con; Slide 8: Phần tải).
  - **Cột Phải (`pos=(5.60", 1.65"), size=(7.39" x 5.05")`):** Bảng 6 Luồng Giao diện `ICD` Cốt lõi (`Header 15pt Bold #0E2841`, `Body 14pt`):

| Mã ICD | Luồng Giao diện (Từ $\to$ Đến) | Bản chất | Thông số Định lượng Khóa chặt |
| :---: | :--- | :---: | :--- |
| **`IF-E01`** | Lưới điện $\to$ Tủ Biến tần $4\text{Q}$ | Năng lượng điện | $3\text{ pha } 380\text{ V} \pm 10\%, 50\text{ Hz}$, sụt áp thoáng qua $-15\%$ |
| **`IF-E02`** | DC-Link + Chopper $\to$ $R_{\text{brake}}$ | Nhiệt tái sinh | Xả công suất hãm khi $V_{dc} > 680\text{ VDC}$ ($V_{dc,\max} < 750\text{ V}$) |
| **`IF-M01`** | Bánh xe chủ động $\leftrightarrow$ Ray & Tải | Cơ học kéo/hãm | $v_{\max} = 0.5\text{ m/s}$, $F_{\text{kéo}} < F_{\text{bám,min}}$ ($\mu_{\text{ướt}} = 0.12$) |
| **`IF-M02`** | Phanh điện từ $\to$ Trục động cơ | Cơ học an toàn | Thường đóng (*Fail-safe*), mô-men giữ $T_{\text{brake}} \ge 1.5\cdot T_{L,\max}$ |
| **`IF-S01`** | Tay bấm / PLC $\to$ Bộ S-Curve | Lệnh điều khiển | Chạy thuận/ngược, `Creep` $0.030\text{–}0.036\text{ m/s}$, `E-Stop` |
| **`IF-S02`** | Encoder + Công tắc hành trình $\to$ Biến tần | Phản hồi kín | Xung vuông góc `A/B/Z` ($1024\text{ PPR}$) + Ngắt cứng `LS1/LS2` |

- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Nguồn lấy ảnh có sẵn:** Mở file [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx):
    - Lấy ảnh ở **Slide 6** (`Môi trường ngoài`) chèn vào góc trên cột trái `pos=(0.34", 1.65"), size=(5.00" x 1.55")`.
    - Lấy ảnh ở **Slide 7** (`Hệ truyền động xe con`) chèn vào giữa cột trái `pos=(0.34", 3.30"), size=(5.00" x 1.65")`.
    - Lấy ảnh ở **Slide 8** (`Phần tải`) chèn vào dưới cột trái `pos=(0.34", 5.05"), size=(5.00" x 1.55")`.
  - *(Gợi ý: Nếu muốn trình bày từng phân vùng phóng to khi trả lời câu hỏi của thầy, có thể giữ thêm 3 slide zoom này ở phần Backup `B1-3`)*.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 04 bóc tách chi tiết 3 phân vùng từ Slide 6, 7, 8 trong bộ sơ đồ của nhóm và đối chiếu với 6 luồng giao diện vật lý (ICD) quan trọng nhất. Điểm mấu chốt ở đây là mọi mũi tên đi qua ranh giới hệ thống đều được gắn giá trị biên: đường cấp nguồn chịu sụt áp -15%, nhánh xả nhiệt kích hoạt ở 680 VDC, giao diện bánh xe - mặt ray bị chặn bởi hệ số bám ướt 0.12, và phanh cơ khí thường đóng đảm bảo hệ số an toàn tối thiểu 1.5 lần mô-men cản tĩnh."*

---

### SLIDE 05: ĐẶC TẢ YÊU CẦU HỆ THỐNG (`SRS` PHẦN 1) — ĐỘNG LỰC HỌC & TRÀO LƯU CÔNG SUẤT (`REQ-A`, `REQ-B`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `III. ĐẶC TẢ YÊU CẦU KỸ THUẬT (SRS) — NHÓM A & NHÓM B`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Nhóm yêu cầu Động lực học (`REQ-A`, `REQ-B`) khóa chặt gia tốc $a_{\max} \le 0.15\text{ m/s}^2$, lực bám ray ướt và công suất tĩnh $P_{\text{tĩnh}} \approx 1.158\text{ kW}$**
- **Bố cục Hình ảnh / Bảng biểu (Bảng 7 Yêu cầu `REQ-A01..A05` & `REQ-B01..B03` + Hộp Công thức Kiểm chứng Bám ray):**
  - **Bảng Đặc tả `REQ-A` & `REQ-B` (`pos=(0.34", 1.65"), size=(12.65" x 3.85")`, Header `15pt Bold`, Body `14pt`):**

| Mã `REQ` | Tên Yêu cầu Kỹ thuật | Giá trị Định lượng & Dung sai Khóa chặt | Phương pháp Xác minh | Truy xuất Nguồn |
| :---: | :--- | :--- | :---: | :---: |
| **`REQ-A01`** | Khối lượng tổng quy đổi $M_\Sigma$ | **$M_\Sigma = 14,244\text{ kg}$** (Đầy tải) / **$m_{\text{tĩnh}} = 2,022\text{ kg}$** (Không tải) | `[A]` Giải tích | `Need #1` |
| **`REQ-A02`** | Vận tốc di chuyển định mức $v_{\text{đm}}$ | **$v_{\text{đm}} = 30\text{ m/phút} = 0.50\text{ m/s}$** ($\pm 2\%$) | `[A]`, `[S]` | `Need #2` |
| **`REQ-A03`** | Thời gian & Gia tốc khởi động/hãm | $t_{\text{acc}} = t_{\text{dec}} \in [3.3;\ 5.0]\text{ s} \Rightarrow$ **$a_{\text{tb}} \in [0.10;\ 0.15]\text{ m/s}^2$** | `[A]`, `[S]` | `Need #5, #11` |
| **`REQ-A04`** | Quỹ đạo S-curve giới hạn độ giật (*Jerk*) | **$j_{\max} = |da/dt|_{\max} \le 0.30\text{ m/s}^3$**; $a_{\text{peak}} \le 0.15\text{ m/s}^2$ | `[S]` Simulink | `Need #11` |
| **`REQ-A05`** | Dự trữ chống trượt quay bánh xe | **$K_{\text{bám}} = F_{\text{bám,min}} / F_{\text{kéo,max}} \ge 1.20$** tại $\mu_{\text{min}} = 0.12$ | `[A]` Giải tích | `Need #12` |
| **`REQ-B01`** | Lực cản tĩnh & Mô-men cản quy đổi | **$F_{\text{cản}} \approx 2,096\text{ N}$** ($\mu_r = 0.015$, đầy tải); $F_{\text{cản,0}} \approx 297.5\text{ N}$ (không tải) | `[A]` Giải tích | `Need #1, #6` |
| **`REQ-B02`** | Công suất tĩnh yêu cầu tại trục động cơ | **$P_{\text{tĩnh}} = F_{\text{cản}} \cdot v_{\text{đm}} / \eta_\Sigma \approx 1.158\text{ kW}$** ($\eta_\Sigma = 0.9052$) | `[A]` Giải tích | `Need #2, #6` |

  - **Hộp Kiểm chứng Toán học (`pos=(0.34", 5.65"), size=(12.65" x 1.15")`, nền `#F2F4F8`, viền `#C00000`):**
    $$\text{Tại } a_{\max} = 0.15\text{ m/s}^2:\quad F_{\text{kéo,max}} = F_{\text{cản}} + k_i M_\Sigma a_{\max} = 2,096 + 1.08 \times 14,244 \times 0.15 \approx \mathbf{4,404\text{ N}} < F_{\text{bám,min}}(\mu=0.12, k_{\text{bám}}=0.5) \approx \mathbf{8,384\text{ N}} \implies \mathbf{K_{\text{bám}} = 1.90 \ge 1.20\ (PASS)}$$
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng 7 dòng chuẩn IEEE 29148 + Hộp công thức kiểm chứng toán học.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 05 trình bày cụm yêu cầu SRS đầu tiên (Nhóm A và B) về Động lực học và Công suất. Tại đây, nhóm chứng minh bằng con số vì sao gia tốc tối đa bị khóa ở 0.15 m/s²: ở mức gia tốc này, tổng lực kéo cực đại khi đầy tải 14,244 kg là 4,404 N, nhỏ hơn gần một nửa so với giới hạn bám cực tiểu 8,384 N khi mặt ray ẩm ướt (hệ số bám 0.12), đạt hệ số dự trữ chống trượt K_bám = 1.90, vượt xa ngưỡng yêu cầu 1.20."*

---

### SLIDE 06: ĐẶC TẢ YÊU CẦU HỆ THỐNG (`SRS` PHẦN 2) — CHẤT LƯỢNG ĐIỀU KHIỂN ĐỘNG & BÒ CHẬM `CREEP SPEED` (`REQ-C`, `REQ-D`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `III. ĐẶC TẢ YÊU CẦU KỸ THUẬT (SRS) — NHÓM C & NHÓM D`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Nhóm yêu cầu Điều khiển (`REQ-C`, `REQ-D`) mở rộng dải điều chỉnh $D \ge 10:1$, khóa sai số tĩnh $\delta s_{\text{ss}} \le 2.0\text{ mm}$ và quá điều chỉnh $\sigma\% \le 5\%$**
- **Bố cục Hình ảnh / Bảng biểu (Bảng 7 Yêu cầu `REQ-C01..C04` & `REQ-D01..D03` + Hộp Giải thích Đánh đổi $D \ge 10:1$):**
  - **Bảng Đặc tả `REQ-C` & `REQ-D` (`pos=(0.34", 1.65"), size=(12.65" x 3.90")`, Header `15pt Bold`, Body `14pt`):**

| Mã `REQ` | Tên Yêu cầu Kỹ thuật | Giá trị Định lượng & Dung sai Khóa chặt | Phương pháp Xác minh | Truy xuất Nguồn |
| :---: | :--- | :--- | :---: | :---: |
| **`REQ-C01`** | Dải điều chỉnh tốc độ $D$ | **$D = \omega_{\max}/\omega_{\min} \ge 10:1$** (Mục tiêu thiết kế **$15:1$**, tần số $3.3\text{ Hz} \div 50\text{ Hz}$) | `[A]`, `[S]` | `Need #7` |
| **`REQ-C02`** | Vận tốc bò chậm (*Creep speed*) | **$v_{\text{creep}} \in [0.030;\ 0.036]\text{ m/s}$** ($1.8 \div 2.16\text{ m/phút}$) giữ $100\%\ T_{\text{đm}}$ | `[S]` Simulink | `Need #7, #8` |
| **`REQ-C03`** | Độ cứng đặc tính cơ tĩnh $\beta$ | Vùng làm việc kín có phản hồi tốc độ: **$\Delta\omega_{\text{ss}} \le 0.5\%\ \omega_{\text{đm}}$** dưới $100\%\ T_L$ | `[A]`, `[S]` | `Need #7, #10` |
| **`REQ-C04`** | Khả năng điền đầy đặc tính cơ | Vận hành liên tục toàn vùng từ $\omega_{\min}$ đến $\omega_{\text{đm}}$ với mô-men định mức $T_{\text{đm}}$ | `[A]`, `[S]` | `Need #7` |
| **`REQ-D01`** | Sai số xác lập vận tốc $e_{\omega,\text{ss}}$ | **$|e_{\omega,\text{ss}}| \le 0.5\%$** tại $\omega_{\text{đm}}$ và **$\le 1.0\%$** tại $\omega_{\min}$ (dải bò chậm) | `[S]` Simulink | `Need #10` |
| **`REQ-D02`** | Sai số dừng chính xác vị trí $\delta s_{\text{ss}}$ | **$|\delta s_{\text{ss}}| \le 2.0\text{ mm}$** (biên độ tuyệt đối $\le 3.0\text{ mm}$ cả Không tải & Đầy tải) | `[S]` Simulink | `Need #8` |
| **`REQ-D03`** | Độ quá điều chỉnh tốc độ & vị trí | **$\sigma_\omega\% \le 5.0\%$** (bám quỹ đạo S-curve); **$\sigma_s\% = 0\%$** (dừng êm không vọt lố) | `[S]` Simulink | `Need #8, #10` |

  - **Hộp Lý giải Kỹ thuật (`pos=(0.34", 5.70"), size=(12.65" x 1.10")`, nền `#E8F5E9`, viền `#107C41`):**
    - **Vì sao nâng $D$ từ $2:1$ (sách cũ) lên $D \ge 10:1$ ($15:1$)?** Nếu chỉ chạy ở $0.25\text{ m/s}$ ($D=2:1$), chỉ cần trễ đóng phanh cơ khí $\Delta t_{\text{brake}} = 50\text{ ms}$ sẽ gây trôi vị trí $\Delta s = 0.25 \times 0.05 = \mathbf{12.5\text{ mm}} \gg 2.0\text{ mm}$. Hạ tốc độ xuống vùng `Creep` $v_{\text{creep}} = 0.033\text{ m/s}$ ($D=15:1$) kết hợp *Zero-Speed Servo Lock* giúp triệt tiêu hoàn toàn sai số trôi phanh ($\delta s_{\text{ss}} \le 2.0\text{ mm}$).
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng đặc tả `REQ-C`, `REQ-D` + Hộp lý giải toán học `Creep Speed`.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 06 giải quyết mâu thuẫn kỹ thuật lớn nhất của bài toán định vị cầu trục: làm sao dừng khối tải hơn 14 tấn chính xác trong phạm vi cộng trừ 2 mm? Phép tính ở hộp xanh bên dưới chỉ rõ: nếu chỉ giảm tốc 2:1 xuống 0.25 m/s, riêng độ trễ nhả má phanh cơ khí 50 ms đã làm xe trôi mất 12.5 mm. Do đó, REQ-C01 và REQ-C02 bắt buộc mở rộng dải điều chỉnh lên 10:1 đến 15:1 để đưa xe về vùng bò chậm Creep Speed 0.030–0.036 m/s trước khi khóa vị trí."*

---

### SLIDE 07: ĐẶC TẢ YÊU CẦU HỆ THỐNG (`SRS` PHẦN 3) — VẬN HÀNH 4 GÓC PHẦN TƯ (`4Q`), QUÁ TẢI & CHẾ ĐỘ LÀM VIỆC (`REQ-E`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `III. ĐẶC TẢ YÊU CẦU KỸ THUẬT (SRS) — NHÓM E (4Q & QUÁ TẢI)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Nhóm yêu cầu `REQ-E` khóa chặt vận hành 4 góc phần tư (`4Q`), trần dòng quá tải $I_{\text{max}} \le 1.5\cdot I_{\text{đm}}$ và chế độ ngắn hạn lặp lại `S3-40%`**
- **Bố cục Hình ảnh / Bảng biểu (Bảng 5 Yêu cầu `REQ-E01..E05` + 4 Thẻ Góc phần tư `Q1..Q4`):**
  - **Bảng Đặc tả `REQ-E` (`pos=(0.34", 1.65"), size=(12.65" x 3.55")`, Header `15pt Bold`, Body `14pt`):**

| Mã `REQ` | Tên Yêu cầu Kỹ thuật | Giá trị Định lượng & Dung sai Khóa chặt | Phương pháp Xác minh | Truy xuất Nguồn |
| :---: | :--- | :--- | :---: | :---: |
| **`REQ-E01`** | Chế độ vận hành 4 góc phần tư (`4Q`) | Chuyển tiếp trơn tru không gián đoạn mô-men qua **cả 4 góc phần tư `Q1, Q2, Q3, Q4`** | `[S]` Simulink | `Need #3, #4` |
| **`REQ-E02`** | Giới hạn quá tải mô-men & dòng điện | **$T_{\max} \le 1.5\cdot T_{\text{đm}}$** và **$I_{s,\max} \le 1.5\cdot I_{\text{đm}}$** trong mọi quá độ khởi động/hãm/đảo chiều | `[A]`, `[S]` | `Need #5, #6` |
| **`REQ-E03`** | Bảo vệ quá áp `DC-Link` khi hãm tái sinh | Kích hoạt `Braking Chopper` tại **$V_{\text{on}} = 680\text{ VDC}$**, ngắt tại $650\text{ VDC}$, giữ **$V_{dc,\max} < 750\text{ VDC}$** | `[A]`, `[S]` | `Need #4, #14` |
| **`REQ-E04`** | Chế độ làm việc chuẩn IEC (`Duty Cycle`) | **Chế độ `S3 - ED 40%`**, tần suất đóng cắt $120 \div 150\text{ lần/giờ}$, nhiệt độ môi trường $40^\circ\text{C}$ | `[A]` Giải tích | `Need #6` |
| **`REQ-E05`** | Kiểm nghiệm phát nhiệt đẳng trị $T_{\text{rms}}$ | **$T_{\text{rms}} = \sqrt{\frac{\sum T_i^2 t_i}{\sum t_{\text{chạy}} + k_{\text{nhiệt}}\sum t_{\text{nghỉ}}}} \le T_{\text{đm}}$** và **$I_{\text{rms}} \le I_{\text{đm}}$** | `[A]`, `[S]` | `Need #6` |

  - **4 Hộp Trạng thái `Q1..Q4` (`pos=(0.34", 5.35"), size=(12.65" x 1.40")`, chia 4 cột ngang):**
    - **`Q1` ($\omega > 0, T_e > 0$):** Kéo tiến ($\text{Lưới} \to \text{Động cơ}$).
    - **`Q2` ($\omega > 0, T_e < 0$):** Hãm tái sinh chiều tiến ($\text{Động cơ} \to \text{DC-Link} \to R_{\text{brake}}$).
    - **`Q3` ($\omega < 0, T_e < 0$):** Kéo lùi ($\text{Lưới} \to \text{Động cơ}$).
    - **`Q4` ($\omega < 0, T_e > 0$):** Hãm tái sinh chiều lùi ($\text{Động cơ} \to \text{DC-Link} \to R_{\text{brake}}$).
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài ở slide này** (Biểu đồ 4Q `Hinh_3_3_Dac_tinh_4_goc_phan_tu.jpg` sẽ được chèn trực tiếp ở **Slide 12** cùng kịch bản kiểm thử).
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 07 khóa chặt các yêu cầu về chế độ năng lượng và nhiệt (Nhóm REQ-E). Khác với truyền động bơm quạt chỉ chạy ở góc phần tư thứ nhất, xe con cầu trục đảo chiều liên tục và hãm dừng khối tải 14.2 tấn có quán tính lớn, nên bắt buộc vận hành đủ 4 góc phần tư. Đặc biệt, REQ-E02 và REQ-E03 đặt hai bức tường bảo vệ phần cứng: dòng stato không bao giờ vượt 1.5 lần dòng định mức và điện áp DC-Link luôn được kẹp dưới 750 VDC nhờ mạch Braking Chopper."*

---

### SLIDE 08: ĐẶC TẢ YÊU CẦU HỆ THỐNG (`SRS` PHẦN 4) — AN TOÀN Tích HỢP, BỀN VỮNG NHIỄU & GIAO DIỆN (`REQ-F`, `REQ-G`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `III. ĐẶC TẢ YÊU CẦU KỸ THUẬT (SRS) — NHÓM F & NHÓM G`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Nhóm yêu cầu An toàn (`REQ-F`) & Giao diện (`REQ-G`) bảo đảm chống trôi tải khi đóng/nhả phanh và chịu sụt áp lưới $-15\%$**
- **Bố cục Hình ảnh / Bảng biểu (Bảng 7 Yêu cầu `REQ-F01..F04` & `REQ-G01..G03` + Sơ đồ Chuỗi Phối hợp Phanh Zero-Speed):**
  - **Bảng Đặc tả `REQ-F` & `REQ-G` (`pos=(0.34", 1.65"), size=(12.65" x 3.80")`, Header `15pt Bold`, Body `14pt`):**

| Mã `REQ` | Tên Yêu cầu Kỹ thuật | Giá trị Định lượng & Dung sai Khóa chặt | Phương pháp Xác minh | Truy xuất Nguồn |
| :---: | :--- | :--- | :---: | :---: |
| **`REQ-F01`** | Phối hợp Phanh cơ khí tại tốc độ 0 (*Zero-Speed*) | Giữ mô-men điện từ $T_e = T_{L0}$ trong **$\Delta t_{\text{hold}} = 100 \div 200\text{ ms}$** khi đóng/nhả phanh cơ | `[S]` Simulink | `Need #8, #14` |
| **`REQ-F02`** | Giới hạn góc lắc tải $\theta_{\max}$ | **$\theta_{\max} \le 1.5^\circ$** ($0.026\text{ rad}$) trong suốt quá trình tăng tốc/hãm dừng S-curve | `[S]` Simulink | `Need #11` |
| **`REQ-F03`** | Bền vững trước sụt áp lưới & biến thiên $R_r$ | Hoạt động ổn định khi **sụt áp lưới $-15\%$** và khi **$R_r$ tăng $+35\%$** do phát nhiệt | `[S]` Simulink | `Need #13, #14` |
| **`REQ-F04`** | Chuỗi bảo vệ liên động đa tầng | Quá dòng $>180\%$, Quá áp $>750\text{ V}$, Thấp áp $<310\text{ V}$, Đứt xung Encoder, Giới hạn hành trình | `[I]`, `[S]` | `Need #14` |
| **`REQ-G01`** | Chuẩn giao tiếp Nguồn & Tủ điện | $3\text{ pha } 380\text{ VAC} \pm 10\%, 50\text{ Hz}$, cấp bảo vệ vỏ tủ **$\ge \text{IP54}$** (môi trường bụi xưởng) | `[I]` Kiểm tra | `Need #6, #14` |
| **`REQ-G02`** | Chuẩn ghép nối Cơ khí (Động cơ - HGT - Bánh xe) | Khớp nối đàn hồi giảm chấn, tỷ số truyền $i_{\text{HGT}}$, bánh xe thép $D_{\text{bx}} = 250 \div 300\text{ mm}$ | `[A]`, `[I]` | `Need #1, #2` |
| **`REQ-G03`** | Chuẩn giao tiếp Cảm biến & Điều khiển | Encoder vi sai `A/B/Z` ($\ge 1024\text{ PPR}$), ngõ vào số `24 VDC` cách ly quang | `[I]` Kiểm tra | `Need #8, #9` |

  - **Sơ đồ Phối hợp Phanh `REQ-F01` (`pos=(0.34", 5.60"), size=(12.65" x 1.20")`, nền `#F2F4F8`, viền `#0E2841`):**
    $$\text{Giảm tốc S-curve về } |\omega| \le 0.5\%\ \omega_{\text{đm}} \longrightarrow \text{Kích hoạt \textbf{Zero-Speed Servo Lock} } (T_e = T_{\text{cản}}) \longrightarrow \text{Đóng má phanh cơ khí } (\Delta t_{\text{brake}} \approx 100\text{ ms}) \longrightarrow \text{Ngắt xung IGBT an toàn (0 mm trôi tải)}$$
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng 7 yêu cầu `REQ-F`, `REQ-G` + Thanh quy trình khóa phanh `Zero-Speed`. (Toàn bộ bảng 26 yêu cầu đầy đủ nằm ở `Backup Slide B1-1 & B1-2`).
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 08 hoàn tất 26 mã yêu cầu SRS với Nhóm F (An toàn & Bền vững) và Nhóm G (Giao diện). Điểm nhấn quan trọng ở đây là REQ-F01: quy trình phối hợp giữa phanh điện từ và biến tần tại tốc độ không. Thay vì ngắt xung biến tần ngay khi phát lệnh đóng phanh cơ, biến tần phải duy trì trạng thái khóa servo giữ nguyên mô-men trong 100 đến 200 ms chờ má phanh cơ khí ép chặt hoàn toàn, nhờ đó triệt tiêu 100% hiện tượng giật hoặc trôi xe."*

---

### SLIDE 09: SƠ ĐỒ THAM SỐ HỆ THỐNG (`P-DIAGRAM` — PARAMETER DIAGRAM 5 KHỐI)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `IV. PHÂN TÍCH BỀN VỮNG — SƠ ĐỒ THAM SỐ (P-DIAGRAM)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Sơ đồ `P-Diagram` nhận diện toàn diện 5 nhóm biến số tác động lên Hệ truyền động để thiết kế cấu trúc điều khiển bền vững (*Robust Design*)**
- **Bố cục Hình ảnh / Bảng biểu (1 Hình trung tâm lớn lấy từ Slide 9 của `SRS-diagram.pptx` + Chú giải 5 Khối):**
  - **Khung Hình Trung tâm (`pos=(0.34", 1.60"), size=(12.65" x 4.40")`):** Hiển thị Sơ đồ `P-Diagram` 5 khối chuẩn DFSS (`Noise Factors` ở trên $\to$ `Input Signals` bên trái $\to$ `Control Factors` ở dưới $\to$ `Ideal Responses` & `Error States` bên phải).
  - **Thanh Tóm tắt 5 Khối (`pos=(0.34", 6.10"), size=(12.65" x 0.80")`, chia 5 ô ngang):**
    1. **Tín hiệu vào (`M`):** $x_{\text{ref}}, v_{\text{ref}}, v_{\text{creep}}, \text{E-Stop}$.
    2. **Nhiễu (`N1..N6`):** Biến thiên tải $7\times$, $\mu=0.12$, $\Delta R_r +35\%$, sụt áp $-15\%$.
    3. **Tham số Điều khiển (`C1..C6`):** Quỹ đạo S-curve, FOC có lọc $N$, Chopper $680\text{ V}$.
    4. **Đáp ứng Lý tưởng (`Y`):** $v = 0.5\text{ m/s}$, $\delta s \le 2\text{ mm}$, $\sigma\% \le 5\%$.
    5. **Trạng thái Lỗi (`E`):** Trượt bánh, Quá dòng $>1.5 I_{\text{đm}}$, Quá áp $>750\text{ V}$.
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Nguồn lấy ảnh có sẵn:** Mở file [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx) tại thư mục `Báo cáo hàng tuần\`, vào **Slide 9** (tổ hợp 5 khung ảnh cắt từ `image8.png`: `Picture 2`, `Picture 4`, `Picture 5`, `Picture 6`, `Picture 8`).
  - **Vị trí & Kích thước chèn:** Copy toàn bộ cụm 5 hình trên **Slide 9 của `SRS-diagram.pptx`** (hoặc ảnh gốc `image8.png`) dán vào khung `pos=(0.50", 1.62"), size=(12.30" x 4.35")`.
  - **Chú thích dưới ảnh (`12pt Italic`, `#595959`):** `Hình 4.1. Sơ đồ Tham số Hệ thống (P-Diagram) theo chuẩn Robust Systems Engineering cho Cơ cấu di chuyển xe con cầu trục.`
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Thưa thầy, nếu Sơ đồ Ranh giới ở Slide 03 cho biết hệ thống giao tiếp với ai, thì Sơ đồ Tham số P-Diagram trên Slide 09 trả lời câu hỏi: điều gì sẽ làm hệ thống chạy sai trong thực tế nhà máy? Nhóm đã mô hình hóa đầy đủ 5 nhóm biến số: tín hiệu đặt đầu vào ở bên trái, 6 nguồn nhiễu bất định ở phía trên, 6 tham số điều khiển chủ động ở phía dưới nhằm ép hệ thống luôn đi vào vùng Đáp ứng lý tưởng và triệt tiêu các Trạng thái lỗi ở bên phải."*

---

### SLIDE 10: MA TRẬN ĐỐI KHÁNG NHIỄU CỰC ĐOAN (`N1..N6` $\leftrightarrow$ `C1..C6` TRÊN `P-DIAGRAM`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `IV. PHÂN TÍCH BỀN VỮNG — MA TRẬN ĐỐI KHÁNG NHIỄU (ROBUSTNESS MATRIX)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Mỗi kịch bản nhiễu cực đoan (`N1..N6`) đều bị khóa chặt bởi một cơ chế điều khiển đối kháng định lượng (`C1..C6`)**
- **Bố cục Hình ảnh / Bảng biểu (Bảng Đối kháng 6 Hàng $\times$ 4 Cột):**
  - **Bảng Ma trận Đối kháng `N1..N6` $\leftrightarrow$ `C1..C6` (`pos=(0.34", 1.65"), size=(12.65" x 5.10")`, Header `15pt Bold #0E2841`, Body `14pt`):**

| Mã Nhiễu | Yếu tố Nhiễu Cực đoan (`Noise Factor`) | Hậu quả nếu không có Rào chắn (`Error State`) | Tham số Điều khiển Đối kháng (`Control Factor` Khóa chặt) |
| :---: | :--- | :--- | :--- |
| **`N1`** | **Biến thiên khối lượng tải $7.04\text{ lần}$** ($2,022\text{ kg} \leftrightarrow 14,244\text{ kg}$) | Thay đổi hằng số thời gian cơ học, gây vọt lố hoặc hụt tốc độ | **`C1`:** Vòng điều chỉnh tốc độ `PI/PID` kín qua Encoder + Bù tiền馈 mô-men cản |
| **`N2`** | **Suy giảm hệ số bám mặt ray ướt/dầu** ($\mu: 0.20 \to 0.12$) | Trượt quay bánh xe chủ động ($F_{\text{kéo}} > F_{\text{bám}}$), mất kiểm soát quãng đường | **`C2`:** Khóa trần gia tốc $a_{\max} \le 0.15\text{ m/s}^2$ & khâu bão hòa mô-men $T_{\text{lim}} \le 1.5\cdot T_{\text{đm}}$ |
| **`N3`** | **Dao động con lắc của cáp treo tải** ($\theta(t)$, chiều dài cáp $L_{\text{cáp}}$ đổi) | Phản lực ngang chu kỳ truyền ngược về trục gây giật cơ khí và lệch vị trí | **`C3`:** Bộ lập quỹ đạo **S-curve 7 phân đoạn** giới hạn độ giật $j_{\max} \le 0.30\text{ m/s}^3$ |
| **`N4`** | **Tăng điện trở rô-to $\Delta R_r \approx +35\%$** (khi nhiệt độ cuộn dây tăng lên $115^\circ\text{C}$) | Trượt hệ tọa độ từ thông rô-to ($\hat{\psi}_r$), suy giảm mô-men điện từ thực tế | **`C4`:** Phản hồi tốc độ thực từ Encoder `1024 PPR` + Khâu tích phân vòng ngoài bù sai lệch |
| **`N5`** | **Sụt áp lưới $-15\%$** ($380\text{ V} \to 323\text{ V}$) & **Hãm tái sinh** | Quá dòng khi sụt áp; nổ tụ `DC-Link` khi năng lượng cơ dội ngược về biến tần | **`C5`:** Dự trữ công suất biến tần + Mạch **`Braking Chopper` + $R_{\text{brake}}$** đóng tại $680\text{ VDC}$ |
| **`N6`** | **Nhiễu xung lượng tử hóa Encoder** & **Trễ phanh cơ khí** ($50\text{–}150\text{ ms}$) | Khâu đạo hàm $Kd\cdot s$ khuếch đại gai dòng điện; xe bị trôi khi đóng phanh | **`C6`:** **Lọc đạo hàm `Derivative Filter` $N/(1+N/s)$** + Khóa **`Zero-Speed Servo Lock`** |

- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng ma trận đối kháng 6 dòng chuẩn mực.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 10 là bảng đối chiếu trực tiếp giữa 6 nhiễu cực đoan N1..N6 và 6 giải pháp điều khiển đối kháng C1..C6. Chẳng hạn với nhiễu N4 khi động cơ làm việc nặng làm điện trở rô-to tăng 35% gây lệch góc định hướng từ thông FOC, vòng phản hồi tốc độ kín từ Encoder kết hợp khâu tích phân sẽ tự động bù lại dòng đặt i_sq. Hay với nhiễu N6 từ xung lượng tử hóa của Encoder, nhóm bắt buộc sử dụng bộ lọc đạo hàm thực tế N/(1+N/s) thay cho đạo hàm thuần túy."*

---

### SLIDE 11: MA TRẬN TRUY XUẤT NGUỒN GỐC 2 CHIỀU (`BI-DIRECTIONAL RTM` — 100% COVERAGE)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `V. MA TRẬN TRUY XUẤT NGUỒN GỐC 2 CHIỀU (BI-DIRECTIONAL RTM)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Ma trận `RTM` đạt độ phủ truy xuất 2 chiều `100%` (`Zero Orphan` & `Zero Gold-Plating`) xuyên suốt từ Khối 0 sang Khối 1**
- **Bố cục Hình ảnh / Bảng biểu (Trái 45%: Sơ đồ Phễu Truy xuất 4 Tầng + 4 Thẻ KPI `100%` | Phải 55%: Bảng Mẫu 6 Tuyến Truy xuất Xương sống):**
  - **Cột Trái (`pos=(0.34", 1.65"), size=(5.40" x 5.05")`):**
    - **Sơ đồ Phễu Truy xuất 2 Chiều (4 tầng khối nối dây 2 đầu):**
      $$\mathbf{14\text{ Needs (Khối 0)}} \Longleftrightarrow \mathbf{26\text{ SRS REQs (Khối 1)}} \Longleftrightarrow \mathbf{21\text{ Target Specs (Khối 0/2)}} \Longleftrightarrow \mathbf{14\text{ DV Tests (DVP\&R)}}$$
    - **4 Hộp Chỉ số Kiểm toán `RTM` (Nền xanh lá `#E8F5E9`, chữ `#107C41` Bold):**
      - `Forward Traceability (Need -> REQ):` **14/14 = 100%**
      - `Backward Traceability (REQ -> Need):` **26/26 = 100%**
      - `Verification Coverage (REQ -> DV):` **26/26 = 100%**
      - `Orphan / Gold-Plated Requirements:` **0 / 26 = 0%**
  - **Cột Phải (`pos=(5.95", 1.65"), size=(7.04" x 5.05")`):** Bảng 6 Tuyến Truy xuất Xương sống (`Header 14pt Bold`, `Body 13.5pt`):

| Nguồn `Need` (Khối 0) | Mã `SRS REQ` (Khối 1) | Thông số Đích (`Target Spec`) | Phân hệ Đảm nhiệm (Khối 2–4) | Mã Kiểm chứng (`DVP&R`) |
| :---: | :---: | :---: | :--- | :---: |
| **`Need #1, #2`** | `REQ-A01`, `REQ-B02` | $M_\Sigma = 14,244\text{ kg}$, $P_{\text{tĩnh}} = 1.158\text{ kW}$ | Động cơ KĐB + Hộp giảm tốc | `DV-01`, `DV-02` (`[A]`) |
| **`Need #5, #12`** | `REQ-A03`, `REQ-A05` | $a_{\max} \le 0.15\text{ m/s}^2$, $K_{\text{bám}} \ge 1.20$ | Bộ tạo quỹ đạo + Bánh xe | `DV-03`, `DV-04` (`TS-01`) |
| **`Need #7, #8`** | `REQ-C01`, `REQ-D02` | $D \ge 10:1$, $\delta s_{\text{ss}} \le 2.0\text{ mm}$ | Vòng vị trí/tốc độ + Encoder | `DV-05`, `DV-06` (`TS-01`) |
| **`Need #3, #4`** | `REQ-E01`, `REQ-E03` | Vận hành `4Q`, $V_{dc,\max} < 750\text{ VDC}$ | Biến tần 4Q + Chopper $R_{\text{brake}}$ | `DV-08`, `DV-09` (`TS-02`) |
| **`Need #11`** | `REQ-A04`, `REQ-F02` | $j_{\max} \le 0.3\text{ m/s}^3$, $\theta_{\max} \le 1.5^\circ$ | Bộ lập quỹ đạo S-curve 7 đoạn | `DV-07`, `DV-11` (`TS-01`) |
| **`Need #13, #14`** | `REQ-F01`, `REQ-F03` | $\Delta t_{\text{hold}} = 100\text{–}200\text{ ms}$, $\Delta R_r +35\%$ | Logic Phanh + Cấu trúc FOC kín | `DV-10`, `DV-12` (`TS-03, 04`) |

- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Sơ đồ Phễu 4 tầng + Bảng 6 tuyến truy xuất tiêu biểu. (Bảng đầy đủ 26 dòng `RTM` đặt tại `Backup Slide B1-5`).
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 11 trình bày kết quả kiểm toán Ma trận Truy xuất Nguồn gốc 2 chiều (RTM). Thay vì chiếu một bảng 26 dòng chữ nhỏ li ti, nhóm tổng hợp thành sơ đồ phễu 4 tầng ở bên trái và 6 tuyến truy xuất xương sống ở bên phải. Kết quả kiểm toán đạt 100% ở cả chiều xuôi lẫn chiều ngược: không có bất kỳ nhu cầu nào của khách hàng bị bỏ quên (Zero Orphan) và không có yêu cầu kỹ thuật nào tự bịa thêm gây lãng phí (Zero Gold-Plating)."*

---

### SLIDE 12: KẾ HOẠCH KIỂM CHỨNG (`DVP&R` PHẦN 1) — 4 KỊCH BẢN MÔ PHỎNG CHUẨN HÓA (`TS-01` ĐẾN `TS-04`)
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `VI. KẾ HOẠCH KIỂM CHỨNG (DVP&R) — 4 KỊCH BẢN MÔ PHỎNG (TS-01..TS-04)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Mọi thông số `SRS` đều được sát hạch qua 4 kịch bản mô phỏng chuẩn hóa (`TS-01..TS-04`) bao phủ toàn bộ chu trình làm việc thực tế**
- **Bố cục Hình ảnh / Bảng biểu (Trái 56%: Bảng 4 Kịch bản `TS-01..TS-04` | Phải 44%: 2 Khung Hình Đồ thị Quỹ đạo S-Curve & 4 Góc phần tư):**
  - **Cột Trái (`pos=(0.34", 1.65"), size=(7.15" x 5.05")`):** Bảng 4 Kịch bản Mô phỏng Chuẩn hóa (`Header 14.5pt Bold`, `Body 13.5pt`):

| Mã Kịch bản | Tên Kịch bản & Thời lượng Mô phỏng | Hồ sơ Tải & Lệnh Đặt | Yêu cầu `SRS` Kiểm chứng |
| :---: | :--- | :--- | :---: |
| **`TS-01`** | **Chu trình Định vị Chuẩn + Bò chậm `Creep`** ($T_{\text{sim}} = 25\text{ s}$) | Đầy tải $14,244\text{ kg}$ vs Không tải $2,022\text{ kg}$; Tăng tốc S-curve $\to 0.5\text{ m/s} \to \text{Creep } 0.033\text{ m/s} \to \text{Dừng}$ | `REQ-A02..05`, `REQ-C01..02`, `REQ-D01..03`, `REQ-F02` |
| **`TS-02`** | **Đảo chiều Liên속 4 Góc phần tư (`4Q`) & Hãm tái sinh** ($T_{\text{sim}} = 30\text{ s}$) | Đầy tải $14,244\text{ kg}$; Chạy tiến $+0.5\text{ m/s}$ (`Q1`) $\to$ Hãm (`Q2`) $\to$ Chạy lùi $-0.5\text{ m/s}$ (`Q3`) $\to$ Hãm (`Q4`) | `REQ-E01..03`, `REQ-E05` |
| **`TS-03`** | **Khảo sát Bền vững Nhiễu tham số & Sụt áp lưới** ($T_{\text{sim}} = 20\text{ s}$) | Tăng $R_r +35\%$, sụt áp lưới $-15\%$, đóng tải bậc thang + nhiễu lượng tử hóa Encoder | `REQ-C03`, `REQ-F03` |
| **`TS-04`** | **Phối hợp Phanh cơ khí `Zero-Speed` & Dừng khẩn `E-Stop`** ($T_{\text{sim}} = 10\text{ s}$) | Kiểm tra giữ mô-men $100\text{–}200\text{ ms}$ khi đóng/nhả phanh cơ và ngắt khẩn `E-Stop` | `REQ-F01`, `REQ-F04` |

  - **Cột Phải (`pos=(7.65", 1.65"), size=(5.34" x 5.05")`):** 2 Khung Hình minh họa trực quan cho `TS-01` (Quỹ đạo S-curve) và `TS-02` (Vận hành 4 góc phần tư).
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Nguồn lấy ảnh có sẵn:** Thư mục [`D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\Báo cáo hàng tuần`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n):
    1. Chèn file [`Hinh_3_2_Quy_dao_S_curve.jpg`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/Hinh_3_2_Quy_dao_S_curve.jpg) vào nửa trên cột phải: `pos=(7.65", 1.65"), size=(5.30" x 2.35")`. Chú thích: `Hình 6.1. Quỹ đạo S-curve & Vùng bò chậm Creep (Kịch bản TS-01).`
    2. Chèn file [`Hinh_3_3_Dac_tinh_4_goc_phan_tu.jpg`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/Hinh_3_3_Dac_tinh_4_goc_phan_tu.jpg) vào nửa dưới cột phải: `pos=(7.65", 4.25"), size=(5.30" x 2.35")`. Chú thích: `Hình 6.2. Đồ thị vận hành 4 góc phần tư Q1–Q4 (Kịch bản TS-02).`
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 12 cụ thể hóa Kế hoạch Kiểm chứng Thiết kế (DVP&R) bằng 4 kịch bản mô phỏng chuẩn hóa TS-01 đến TS-04. Bên phải là hai đồ thị tham chiếu cho kịch bản TS-01 (chu trình tăng tốc S-curve, chạy định mức, hạ xuống vùng bò chậm Creep Speed và dừng chính xác) và kịch bản TS-02 (đảo chiều liên tục qua 4 góc phần tư kèm xả năng lượng tái sinh). Nhờ định nghĩa trước 4 kịch bản này ở Khối 1, sang Khối 4 nhóm chỉ việc nạp thông số vào Simulink để chấm điểm Đạt/Không đạt."*

---

### SLIDE 13: KẾ HOẠCH KIỂM CHỨNG (`DVP&R` PHẦN 2) — TIÊU CHÍ ĐẠT/KHÔNG ĐẠT (`PASS/FAIL CRITERIA`) CHO 6 BÀI TEST TRỌNG TÂM
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `VI. KẾ HOẠCH KIỂM CHỨNG (DVP&R) — TIÊU CHÍ ĐẠT / KHÔNG ĐẠT (PASS/FAIL)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Mỗi bài kiểm thử `DV-01..DV-14` đều quy định ngưỡng `Pass/Fail` tuyệt đối để nghiệm thu kết quả tính toán và mô phỏng**
- **Bố cục Hình ảnh / Bảng biểu (Bảng 7 Bài Kiểm thử Sát hạch Gắt nhất trong 14 Bài `DVP&R`):**
  - **Bảng Tiêu chí Nghiệm thu `DVP&R` (`pos=(0.34", 1.65"), size=(12.65" x 5.05")`, Header `15pt Bold #0E2841`, Body `14pt`):**

| Mã `DV` | Hạng mục Kiểm chứng | Kịch bản / Phương pháp | Ngưỡng Đạt (`PASS Criteria` Khóa cứng) | Ngưỡng Bác bỏ (`FAIL Criteria` — Phải thiết kế lại) |
| :---: | :--- | :---: | :--- | :--- |
| **`DV-02`** | Kiểm nghiệm Công suất & Phát nhiệt `S3-40%` | Giải tích `[A]` + `TS-02` | **$P_{\text{đm}} \ge 1.25\cdot P_{\text{tĩnh}}$** và **$T_{\text{rms}} \le T_{\text{đm}}$**, $I_{\text{rms}} \le I_{\text{đm}}$ | $T_{\text{rms}} > T_{\text{đm}}$ hoặc thiếu dự trữ công suất khi sụt áp |
| **`DV-03`** | Kiểm nghiệm Chống trượt bánh xe trên ray ướt | Giải tích `[A]` + `TS-01` | **$F_{\text{kéo,max}} \le 6,987\text{ N}$** ($K_{\text{bám}} \ge 1.20$ tại $\mu = 0.12$) | $a_{\text{peak}} > 0.15\text{ m/s}^2$ hoặc $K_{\text{bám}} < 1.20$ gây trượt lết bánh |
| **`DV-05`** | Kiểm nghiệm Bò chậm `Creep` & Độ cứng $\beta$ | Simulink `[S]` (`TS-01`) | Vận hành êm tại **$0.030\text{–}0.036\text{ m/s}$** ($D \ge 10:1$), $\Delta\omega_{\text{ss}} \le 0.5\%$ | Dao động tốc độ tần số thấp hoặc sụt tốc $> 1\%$ khi đóng tải |
| **`DV-06`** | Kiểm nghiệm Dừng chính xác vị trí $\delta s_{\text{ss}}$ | Simulink `[S]` (`TS-01`) | **$|\delta s_{\text{ss}}| \le 2.0\text{ mm}$** (cả đầy tải $14.2\text{ t}$ và không tải $2.0\text{ t}$), $\sigma_s\% = 0\%$ | Sai số dừng $> 3.0\text{ mm}$ hoặc vọt lố phải lùi lại vị trí đích |
| **`DV-08`** | Kiểm nghiệm Trần quá dòng & Quá tải `4Q` | Simulink `[S]` (`TS-01, 02`) | **$I_{s,\text{peak}} \le 1.5\cdot I_{\text{đm}}$** và **$T_{e,\text{peak}} \le 1.5\cdot T_{\text{đm}}$** ở mọi thời điểm | Xuất hiện gai dòng $I_{s,\text{peak}} > 1.5\cdot I_{\text{đm}}$ (dù chỉ trong $1\text{ ms}$) |
| **`DV-09`** | Kiểm nghiệm Kẹp áp `DC-Link` khi hãm tái sinh | Simulink `[S]` (`TS-02`) | Chopper đóng tại $680\text{ V}$, giữ **$V_{dc,\max} < 750\text{ VDC}$** | $V_{dc,\max} \ge 750\text{ VDC}$ gây trip lỗi quá áp biến tần (`OV Fault`) |
| **`DV-12`** | Kiểm nghiệm Bền vững khi $R_r +35\%$ & Sụt áp $-15\%$ | Simulink `[S]` (`TS-03`) | Hệ thống giữ ổn định, **$\sigma_\omega\% \le 5\%$**, $|\delta s_{\text{ss}}| \le 2.0\text{ mm}$ | Mất đồng bộ từ thông FOC, dao động tự kích hoặc sai số vượt ngưỡng |

- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng tiêu chí `Pass/Fail` rõ ràng. (Danh mục đủ 14 bài `DV-01..DV-14` nằm ở `Backup Slide B1-6`).
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 13 trình bày bảng tiêu chí Pass/Fail của 7 bài kiểm thử quan trọng nhất trong kế hoạch DVP&R. Xin lưu ý cột ngoài cùng bên phải (Ngưỡng Bác bỏ - FAIL): chỉ cần xuất hiện một gai dòng điện vượt quá 1.5 lần dòng định mức dù trong 1 mili-giây ở bài DV-08, hoặc điện áp DC-Link chạm ngưỡng 750 VDC ở bài DV-09, thiết kế sẽ bị tính là FAIL và bắt buộc phải hiệu chỉnh lại trước khi nghiệm thu."*

---

### SLIDE 14: TIỀN KIỂM TOÁN MÔ PHỎNG SIMULINK (`SIMULINK PRE-AUDIT`) — RÀO CHẮN TOÁN HỌC LỌC ĐẠO HÀM `DERIVATIVE FILTER`
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `VII. TIỀN KIỂM TOÁN MÔ PHỎNG SIMULINK (SIMULINK PRE-AUDIT)`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Tiền kiểm toán Toán học chứng minh bắt buộc dùng Lọc Đạo hàm `Derivative Filter` $N/(1+N/s)$ và Quỹ đạo S-Curve để tránh phá vỡ trần dòng $1.5\cdot I_{\text{đm}}$**
- **Bố cục Hình ảnh / Bảng biểu (Cột Trái 50%: Phân tích Lỗi nếu dùng Đạo hàm lý tưởng & Hàm bước nhảy | Cột Phải 50%: Kiến trúc Toán học Khóa cứng cho Simulink Khối 3–4):**
  - **Cột Trái (`pos=(0.34", 1.65"), size=(6.15" x 5.05")`, Khung Cảnh báo Viền Đỏ `#C00000`, nền `#FFF5F5`):**
    - **Cạm bẫy Mô phỏng #1 — Đạo hàm lý tưởng $K_d \cdot s$:**
      - Khi tín hiệu tốc độ từ Encoder có nhiễu lượng tử hóa $\delta\omega_q$ ở chu kỳ trích mẫu $T_s = 10^{-4}\text{ s}$:
        $$u_D(k) = K_d \frac{\delta\omega_q}{T_s} \xrightarrow{T_s \to 0} \infty$$
      - **Hậu quả:** Khuếch đại nhiễu tần số cao thành **gai mô-men đặt $T_e^*$ và gai dòng $I_{s,\text{peak}} \gg 1.5\cdot I_{\text{đm}}$**, vi phạm trực tiếp `REQ-E02` (`DV-08 FAIL`).
    - **Cạm bẫy Mô phỏng #2 — Lệnh tốc độ Bước nhảy (`Step Input`):**
      - Đạo hàm gia tốc bằng $\infty$ tại $t=0$ đẩy bộ điều khiển vào bão hòa sâu (*Integrator Windup*), gây vọt lố $\sigma\% > 15\%$ và trượt bánh xe.
  - **Cột Phải (`pos=(6.80", 1.65"), size=(6.19" x 5.05")`, Khung Giải pháp Viền Xanh Lá `#107C41`, nền `#E8F5E9`):**
    - **Rào chắn Bắt buộc #1 — Bộ lọc Đạo hàm Thực tế (`Filtered PID`) + `Anti-Windup`:**
      $$G_c(s) = K_p + \frac{K_i}{s} + K_d \frac{N}{1 + \frac{N}{s}}, \quad N \in [20;\ 100]\text{ rad/s}$$
      - Giới hạn độ lợi tần số cao ở $K_d \cdot N < \infty$, triệt tiêu hoàn toàn gai dòng điện lượng tử hóa.
    - **Rào chắn Bắt buộc #2 — Tiền lọc Quỹ đạo S-Curve + Khâu Bão hòa Kép:**
      $$|a(t)| \le 0.15\text{ m/s}^2, \quad |j(t)| \le 0.30\text{ m/s}^3, \quad |i_{sq}^*| \le 1.5\cdot I_{sq,\text{đm}}$$
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Tùy chọn chèn sơ đồ khối Simulink:** Có thể giữ nguyên bố cục 2 hộp Toán học đối lập cực kỳ sắc nét trên, hoặc sau khi dựng sơ đồ khối PID có `Filter coefficient N` trong MATLAB/Simulink, chụp màn hình khối `PID Controller (Filtered Derivative)` dán vào góc dưới cột phải `pos=(7.00", 4.65"), size=(5.80" x 1.85")`.
- **Ghi chú Thuyết trình (Speaker Notes — ~60s):**
  > *"Slide 14 là điểm sáng tạo đặc biệt của nhóm ở Khối 1: báo cáo Tiền kiểm toán Mô phỏng Simulink (Simulink Pre-Audit). Thay vì đợi đến Khối 4 chạy mô phỏng thấy đồ thị dòng điện bị gai nhọn mới đi sửa mò, nhóm đã chứng minh bằng giải tích ngay tại đây: nếu dùng khâu đạo hàm lý tưởng Kd*s kết hợp với phản hồi Encoder rời rạc ở chu kỳ lấy mẫu 0.1 ms, độ lợi tần số cao sẽ vọt lên vô cùng và đánh thủng trần dòng 1.5 I_đm. Do đó, biên bản SRR bắt buộc khóa cứng cấu trúc PID có lọc đạo hàm N/(1+N/s) kèm Anti-Windup và tiền lọc S-curve."*

---

### SLIDE 15: BIÊN BẢN RÀO CHẮN KỸ THUẬT (`GATE SRR-EVT REVIEW`) & BÀN GIAO SANG KHỐI 2
- **Top Navy Banner (`0.30", 0.10"`, `26pt Bold`, `#FFFFFF`):**
  `VIII. KIỂM ĐỊNH CỔNG SRR-EVT (EXIT CRITERIA) & BÀN GIAO SANG KHỐI 2`
- **Action Title (`0.34", 0.88"`, `20pt Bold`, `#C00000`):**
  **Khối 1 hoàn thành `11/11` tiêu chí cổng `SRR-EVT` (`7 SRR + 4 EVT`), đủ điều kiện khóa `SRS Baseline` và mở khóa Khối 2**
- **Bố cục Hình ảnh / Bảng biểu (Bảng Kiểm định 7 Tiêu chí `SRR` + 4 Tiêu chí `EVT` + Hộp Quyết định `PASS`):**
  - **Bảng Kiểm định Cổng `SRR-EVT` (`pos=(0.34", 1.62"), size=(12.65" x 4.35")`, Header `14.5pt Bold #0E2841`, Body `13.5pt`):**

| Mã Tiêu chí | Nội dung Kiểm định Cổng `SRR-EVT` (Theo NASA SP-2016-6105 & `flow review.md`) | Minh chứng Đạt Chuẩn trong Hồ sơ Khối 1 | Kết quả |
| :---: | :--- | :--- | :---: |
| **`SRR-01`** | Toàn bộ `26 REQ` trong `SRS` định lượng 100%, không mâu thuẫn nội tại | `SRS_Tam_ung_Yeu_cau_Ky_thuat.md` (7 nhóm `REQ-A..G`) | **ĐẠT (`PASS`)** |
| **`SRR-02`** | Ranh giới hệ thống & 12 luồng giao diện `ICD` được khóa chặt định lượng | `So_do_Ranh_gioi_He_thong_Boundary_Diagram.md` + `SRS-diagram.pptx` | **ĐẠT (`PASS`)** |
| **`SRR-03`** | Sơ đồ `P-Diagram` nhận diện đủ 6 nhiễu `N1..N6` và 6 cơ chế đối kháng `C1..C6` | `So_do_Tham_so_P_Diagram.md` + Slide 9 `SRS-diagram.pptx` | **ĐẠT (`PASS`)** |
| **`SRR-04`** | Ma trận `RTM` đạt độ phủ truy xuất 2 chiều `100%` (`0 Orphan / 0 Gold-Plating`) | `Ma_tran_Truy_xuat_RTM.md` (`14 Need <-> 26 REQ <-> 14 DV`) | **ĐẠT (`PASS`)** |
| **`SRR-05`** | Kế hoạch `DVP&R` định nghĩa rõ 14 bài test `DV` và 4 kịch bản `TS-01..TS-04` | `Ke_hoach_Kiem_chung_DVPR.md` + Ngưỡng `Pass/Fail` tuyệt đối | **ĐẠT (`PASS`)** |
| **`EVT-01..04`** | Tiền kiểm toán Toán học Simulink (`Derivative Filter`, `S-Curve`, `4Q Chopper`, `Zero-Speed`) | `Tien_Kiem_toan_Mô_phong_Simulink_Block1.md` (`4/4 PASS`) | **ĐẠT (`PASS`)** |

  - **Hộp Quyết định Bàn giao sang Khối 2 (`pos=(0.34", 6.08"), size=(12.65" x 0.80")`, nền `#107C41`, chữ Trắng `#FFFFFF`, `15pt Bold`):**
    `QUYẾT ĐỊNH HỘI ĐỒNG: CHẤP THUẬN ĐÓNG BĂNG ĐƯỜNG CƠ SỞ YÊU CẦU (SRS BASELINE) — BÀN GIAO THÔNG SỐ ĐẦU VÀO SANG KHỐI 2 (TÍNH CHỌN ĐỘNG CƠ KĐB, HỘP GIẢM TỐC, BIẾN TẦN 4Q & ĐIỆN TRỞ HÃM)`
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh ngoài:** Bảng nghiệm thu Gate Review + Thanh quyết định màu xanh lá.
- **Ghi chú Thuyết trình (Speaker Notes — ~45s):**
  > *"Thưa thầy và Hội đồng, Slide 15 tổng kết biên bản kiểm định cổng SRR-EVT: toàn bộ 7 tiêu chí SRR và 4 tiêu chí tiền kiểm toán EVT đều đạt 100%. Nhóm xin phép đóng băng đường cơ sở yêu cầu kỹ thuật (SRS Baseline) tại đây để làm đầu vào pháp lý cho Khối 2: Tính toán phụ tải, kiểm nghiệm phát nhiệt và lựa chọn động cơ, biến tần, điện trở hãm."*

---

### SLIDE 16: TÀI LIỆU THAM KHẢO & SLIDE KẾT THÚC `THANK YOU !` (LAYOUT 4 TEMPLATE HUST)
- **Layout & Tọa độ Khung chuẩn HUST:**
  - Sử dụng **`slideLayout4`** của [`Mô tả nguyên lý công nghệ.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/M%C3%B4%20t%E1%BA%A3%20nguy%C3%AAn%20l%C3%BD%20c%C3%B4ng%20ngh%E1%BB%87.pptx) (hoặc **Slide 10** tương ứng trong [`SRS-diagram.pptx`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/B%C3%A1o%20c%C3%A1o%20h%C3%A0ng%20tu%E1%BA%A7n/SRS-diagram.pptx) có mảng Xanh Navy ĐHBK bên trái `image4.png`, nền trắng bên phải).
  - **Khung Tài liệu tham khảo phía trên bên phải (`pos=(5.20", 0.65"), size=(7.70" x 2.35")`, `13.5pt Regular`, `#1F1F1F`):**
    1. Bùi Quốc Khánh, Nguyễn Văn Liễn, Nguyễn Thị Hiền (2019), *Cơ sở Truyền động điện*, NXB Khoa học và Kỹ thuật.
    2. Bùi Quốc Khánh, Nguyễn Văn Liễn, Phạm Quốc Hải, Dương Văn Nghi (2020), *Điều chỉnh tự động truyền động điện*, NXB Khoa học và Kỹ thuật.
    3. NASA (2016), *NASA Systems Engineering Handbook*, `NASA/SP-2016-6105 Rev2` & `ISO/IEC/IEEE 29148:2018` (*Systems and software engineering — Life cycle processes — Requirements engineering*).
    4. TCVN 4244:2005 & FEM 1.001 / ISO 4301-1 — *Thiết bị nâng: Thiết kế, chế tạo và kiểm tra an toàn*.
  - **Chữ `THANK YOU !` chính giữa bên phải (`pos=(5.72", 3.12"), size=(6.83" x 1.24")`):**
    - Font `Arial` hoặc `Segoe UI`, **54–60pt Bold**, Màu Đỏ Bách Khoa `#C00000`: **`THANK YOU !`**
  - **Dòng mời Hội đồng đặt câu hỏi (`pos=(5.20", 4.55"), size=(7.70" x 0.85")`, `18pt Bold`, `#0E2841`):**
    - `NHÓM 8.5-EMG XIN TRÂN TRỌNG CẢM ƠN & MONG NHẬN ĐƯỢC Ý KIẾN ĐÓNG GÓP CỦA THẦY VÀ HỘI ĐỒNG!`
    - *(6 Slide Phụ lục Bảo vệ `Backup B1-1 .. B1-6` sẵn sàng phía sau)*
- 🖼️ **[GHI CHÚ CHÈN HÌNH ẢNH CHO NGƯỜI DÙNG]:**
  - **Không cần chèn ảnh mới:** Nhân bản trực tiếp từ **Slide 10 của `SRS-diagram.pptx`** (hoặc **Slide 18 của `Mô tả nguyên lý công nghệ.pptx`**) và thêm hộp Tài liệu tham khảo ở góc trên bên phải.
- **Ghi chú Thuyết trình (Speaker Notes — ~20s):**
  > *"Trên đây là toàn bộ nội dung Báo cáo Tiến độ Khối 1 (Gate SRR-EVT) của Nhóm 8.5-EMG. Toàn bộ bảng đặc tả 26 yêu cầu SRS nguyên bản, bảng 12 giao diện ICD và ma trận RTM 26 dòng đã được nhóm chuẩn bị sẵn tại 6 Slide Phụ lục (Backup Deck B1-1 đến B1-6) ngay phía sau. Nhóm xin trân trọng cảm ơn thầy và rất mong nhận được các câu hỏi phản biện ạ!"*

---

## III. BỘ SLIDE PHỤ LỤC BẢO VỆ HỘI ĐỒNG — BACKUP / APPENDIX DECK (`B1-1` ĐẾN `B1-6`)

> [!TIP]
> **Mục đích của Backup Deck (`B1-1..B1-6`):** Đặt ngay sau Slide 16 (`THANK YOU !`), sử dụng `slideLayout2` của Template HUST. Khi Hội đồng hỏi sâu vào bất kỳ mã `REQ`, luồng `ICD`, hay dòng truy xuất `RTM` nào, người trình bày bấm phím mũi tên sang phải để mở đúng bảng tra cứu chi tiết (`Font 12–13.5pt`).

### BACKUP SLIDE `B1-1`: BẢNG ĐẦY ĐỦ ĐẶC TẢ YÊU CẦU `SRS` — PHẦN 1 (`REQ-A01` ĐẾN `REQ-D03`, 15 MÃ ĐẦU)
- **Top Navy Banner:** `PHỤ LỤC B1-1 — BẢNG ĐẶC TẢ YÊU CẦU KỸ THUẬT SRS ĐẦY ĐỦ (PHẦN 1: REQ-A ĐẾN REQ-D)`
- **Action Title:** **Tra cứu nguyên bản 15 mã yêu cầu `REQ-A01..REQ-D03` (Động lực học, Công suất, Dải điều chỉnh & Chất lượng điều khiển)**
- **Nội dung Bảng:** Trích xuất nguyên văn 15 dòng đầu (`REQ-A01..A05`, `REQ-B01..B03`, `REQ-C01..C04`, `REQ-D01..D03`) từ [`SRS_Tam_ung_Yeu_cau_Ky_thuat.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/SRS_Tam_ung_Yeu_cau_Ky_thuat.md) (`pos=(0.34", 1.55"), size=(12.65" x 5.25")`, Font `12.5pt`).

### BACKUP SLIDE `B1-2`: BẢNG ĐẦY ĐỦ ĐẶC TẢ YÊU CẦU `SRS` — PHẦN 2 (`REQ-E01` ĐẾN `REQ-G03`, 11 MÃ CUỐI)
- **Top Navy Banner:** `PHỤ LỤC B1-2 — BẢNG ĐẶC TẢ YÊU CẦU KỸ THUẬT SRS ĐẦY ĐỦ (PHẦN 2: REQ-E ĐẾN REQ-G)`
- **Action Title:** **Tra cứu nguyên bản 11 mã yêu cầu `REQ-E01..REQ-G03` (Chế độ 4 góc phần tư, Quá tải, Phát nhiệt, An toàn & Giao diện)**
- **Nội dung Bảng:** Trích xuất nguyên văn 11 dòng cuối (`REQ-E01..E05`, `REQ-F01..F04`, `REQ-G01..G03`) từ [`SRS_Tam_ung_Yeu_cau_Ky_thuat.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/SRS_Tam_ung_Yeu_cau_Ky_thuat.md) (`pos=(0.34", 1.55"), size=(12.65" x 5.25")`, Font `13pt`).

### BACKUP SLIDE `B1-3`: BẢNG ĐẶC TẢ ĐẦY ĐỦ 12 LUỒNG GIAO DIỆN VẬT LÝ (`ICD` — INTERFACE CONTROL DOCUMENT)
- **Top Navy Banner:** `PHỤ LỤC B1-3 — BẢNG ĐẶC TẢ 12 LUỒNG GIAO DIỆN VẬT LÝ (ICD) TRÊN BOUNDARY DIAGRAM`
- **Action Title:** **Định nghĩa toàn bộ 12 luồng trao đổi Năng lượng (`IF-E`), Cơ học (`IF-M`), Tín hiệu (`IF-S`) và Môi trường (`IF-ENV`)**
- **Nội dung Bảng:** Bảng đầy đủ 12 luồng giao diện từ [`So_do_Ranh_gioi_He_thong_Boundary_Diagram.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/So_do_Ranh_gioi_He_thong_Boundary_Diagram.md) kèm 3 ảnh phóng to từ **Slide 6, 7, 8 của `SRS-diagram.pptx`**.

### BACKUP SLIDE `B1-4`: PHÂN TÍCH ĐỊNH LƯỢNG SÂU 6 YẾU TỐ NHIỄU `N1..N6` TRÊN `P-DIAGRAM`
- **Top Navy Banner:** `PHỤ LỤC B1-4 — PHÂN TÍCH ĐỊNH LƯỢNG 6 YẾU TỐ NHIỄU BẤT ĐỊNH (P-DIAGRAM DEEP-DIVE)`
- **Action Title:** **Phương trình vật lý của 6 nguồn nhiễu (`N1..N6`) và biên độ dao động thông số trong mô hình đối tượng**
- **Nội dung:** Công thức biến thiên hằng số thời gian cơ học khi tải đổi $7.04\text{ lần}$ (`N1`), phương trình con lắc tải $\ddot{\theta} + (g/L)\theta = -a(t)/L$ (`N3`), và sự dịch chuyển hằng số thời gian rô-to $T_r = L_r / R_r$ khi $R_r$ tăng $+35\%$ (`N4`) từ [`So_do_Tham_so_P_Diagram.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/So_do_Tham_so_P_Diagram.md).

### BACKUP SLIDE `B1-5`: MA TRẬN TRUY XUẤT NGUỒN GỐC `RTM` ĐẦY ĐỦ 26 DÒNG (`FULL 26-ROW RTM`)
- **Top Navy Banner:** `PHỤ LỤC B1-5 — MA TRẬN TRUY XUẤT NGUỒN GỐC 2 CHIỀU ĐẦY ĐỦ (26 DÒNG REQ)`
- **Action Title:** **Bảng tra cứu ánh xạ `14 Customer Needs` $\leftrightarrow$ `26 SRS REQs` $\leftrightarrow$ `21 Target Specs` $\leftrightarrow$ `14 DVP&R Tests`**
- **Nội dung:** Bảng 2 cột ghép song song (`REQ-A01..D03` bên trái, `REQ-E01..G03` bên phải) hiển thị toàn bộ 26 dòng từ [`Ma_tran_Truy_xuat_RTM.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Ma_tran_Truy_xuat_RTM.md) (`Font 11.5pt`).

### BACKUP SLIDE `B1-6`: DANH MỤC ĐẦY ĐỦ 14 BÀI KIỂM THỬ `DV-01` ĐẾN `DV-14` (`FULL DVP&R TABLE`)
- **Top Navy Banner:** `PHỤ LỤC B1-6 — DANH MỤC ĐẦY ĐỦ 14 BÀI KIỂM THỬ DVP&R (DV-01 ĐẾN DV-14)`
- **Action Title:** **Chi tiết Phương pháp kiểm chứng (`[A]/[S]/[I]`), Kịch bản (`TS-01..04`) và Tiêu chí nghiệm thu cho toàn bộ 14 bài test**
- **Nội dung:** Bảng tổng hợp 14 dòng `DV-01..DV-14` trích từ [`Ke_hoach_Kiem_chung_DVPR.md`](file:///d:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/K%E1%BB%B3%202026.1/Thi%E1%BA%BFt%20K%E1%BA%BF%20T%C4%90%C4%90/Project/SE_Hoc/Gehihi_4_argon/Block%201/Ke_hoach_Kiem_chung_DVPR.md) (`Font 12pt`).

### BACKUP SLIDE `B1-7`: SƠ ĐỒ 10 GIAO DIỆN VẬT LÝ (`IF-01÷10`) & CHUỖI TRUY VẾT `V-MODEL` (`DRAW.IO 06 & 02 — 300 DPI`)
- **Top Navy Banner:** `[BACKUP B1-7] SƠ ĐỒ 10 GIAO DIỆN VẬT LÝ (IF-01÷10) & V-MODEL TRUY VẾT DỰ ÁN`
- **Action Title:** **Bản vẽ chuẩn `Draw.io (300 DPI)` mô tả `10 luồng Giao diện Vật lý` và vị trí `Khối 1 (Gate 2: SRR-EVT)` trong `V-Model`**
- **Nội dung Hình ảnh (`2 cột song song`):**
  - **Cột trái (`pos=(0.34", 1.35"), size=(6.20" x 5.43")`):** Nhúng ảnh `drawio_06_boundary_10_interfaces.png` (`300 DPI`, kết xuất từ `06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.drawio`).
  - **Cột phải (`pos=(6.75", 1.35"), size=(6.24" x 5.43")`):** Nhúng ảnh `drawio_02_vmodel_full.png` (`300 DPI`, kết xuất từ `02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model.drawio`).
- **Tổng hợp Đồng bộ Sơ đồ `Draw.io 300 DPI` trên Bộ Slide Khối 1 (`23 Slides = 16 Main + 7 Backup`):**
  - **Slide 03, Slide 04, Slide 05:** Đã thay thế hoàn toàn 5 ảnh cắt màn hình cũ từ `SRS-diagram.pptx` (vốn bị sai số liệu $Q=10\text{ tấn}$, $v=0.5\text{ m/s}$, $a=0.15\text{ m/s}^2$, `E-Stop`) bằng ảnh `300 DPI` kết xuất từ `05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS.drawio`, `06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.drawio` và `07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS.drawio` (khớp 100% bộ số $x=2$: $Q=12,222\text{ kg}$, $M_\Sigma=14,244\text{ kg}$, $v_{\max}=0.12\text{ m/s}$, $|a|\le 0.50\text{ m/s}^2$, $|\rho|\le 2.00\text{ m/s}^3$, `Stop Cat. 1`).
  - **Slide 08, Slide 10, Slide 14:** Đã nâng cấp các hộp sơ đồ đơn giản thành ảnh sơ đồ kỹ thuật `300 DPI` kết xuất từ `09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM.drawio` (`drawio_09_part1_steps_only.png`, `drawio_09_rtm_funnel_vertical.png`) và `10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink.drawio` (`drawio_10_simulink_block_only.png`).

