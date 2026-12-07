# BTL THIẾT KẾ HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN — XE CON CẦU TRỤC ($x = 2$)

- **Học phần:** Thiết kế Hệ thống Truyền động điện — ĐH Bách khoa Hà Nội
- **Giảng viên hướng dẫn:** TS. Nguyễn Duy Đỉnh (Trường Điện - Điện tử)
- **Nhóm thực hiện:** Nhóm 8.5-EMG (STT 22, $x = 2$)
- **Đề tài:** Đề 0~9 — Thiết kế hệ truyền động cơ cấu di chuyển xe con cầu trục (Động cơ KĐB 3 pha + Biến tần + RFOC + Quỹ đạo S-curve)

> **Bắt đầu phiên làm việc mới:** Đọc [context.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/context.md) và [AGENT.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/AGENT.md) tại thư mục gốc trước tiên.

---

## 1. BỘ TÀI LIỆU CHUẨN HIỆN HÀNH

| Vai trò | Tệp chuẩn hiện tại | Ghi chú |
| :--- | :--- | :--- |
| **Luật điều phối AI** | [AGENT.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/AGENT.md) | Quy định đọc SSoT, báo `[ĐIỂM MỚI]`, vùng tạm khóa & quy trình làm MATLAB/Simulink |
| **SSoT & Năng lực** | [context.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/context.md) | Thông số đề bài đóng băng, baseline thiết bị/PI, bản đồ Mức 1–3 |
| **Đề bài gốc** | [De bai tap dai 2023.1 1.pdf](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Tài%20liệu%20tham%20khảo/De%20bai%20tap%20dai%202023.1%201.pdf) | Trang 1 (Đề 0~9, $x = 2$, 6 yêu cầu kỹ thuật + Slide + Báo cáo cuối kỳ) |
| **Excel tính toán chuẩn** | [00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Huong_dan_doc_Excel_xe_con/00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx) | Phụ tải, chọn thiết bị, S-curve $a^* = 0.40\text{ m/s}^2$, 14 tham số & Solver (19/19 ĐẠT) |
| **Slide đang làm** | [Siêu-xe-con.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Siêu-xe-con.pptx) | 43 slide (đã xong phần tính chọn, PSIM kiểm chứng tải & khởi động RFOC S-curve) |
| **Slide tham chiếu ĐC & FOC** | [Bản sao của [NHÓM 2] Thiết kế truyền động xe con cầu trục 2.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Các%20ac/Tài%20liệu%20của%20ac/Bản%20sao%20của%20[NHÓM%202]%20Thiết%20kế%20truyền%20động%20xe%20con%20cầu%20trục%202.pptx) | Tham chiếu phương pháp tính tham số động cơ (Slide 14) & PI FOC (Slide 19–28) |

---

## 2. TÓM TẮT THÔNG SỐ & CẤU HÌNH HIỆN HÀNH

- **Thông số đề bài ($x = 2$ — Đóng băng):** $Q = 12,222\text{ kg}$, $m_{nh} = 222\text{ kg}$, $h = 12\text{ m}$, $v_{\max} = 0.12\text{ m/s}$, $a_{\max} \le 0.5\text{ m/s}^2$, $\rho_{\max} \le 2\text{ m/s}^3$.
- **Khối lượng & Chế độ làm việc:** $m_{xc} = 1,800\text{ kg}$, $M_\Sigma = 14,244\text{ kg}$ (đầy tải), $m_0 = 2,022\text{ kg}$ (không tải), $D_{bx} = 0.25\text{ m}$, $w_0 = 0.015$, $\eta = 0.90$, $S3 - 40\%$ ($T_{ck} = 600\text{ s}$).
- **Hệ truyền động đang chọn (`v2.1_a040.xlsx`):**
  - Động cơ: **SEW DRN80M4** ($0.75\text{ kW}, 400\text{ V Y}, 50\text{ Hz}, 1.75\text{ A}, 1440\text{ vg/ph}, M_N = 4.95\text{ N}\cdot\text{m}, \lambda_K = 3.4$)
  - Hộp giảm tốc: **SEW R87** ($i = 155.34$)
  - Biến tần: **ABB ACS380-04xS-03A3-4** ($I_{Hd} = 2.6\text{ A}$)
  - Phanh cơ & Điện trở hãm: **SEW BE1** ($M_B = 7\text{ N}\cdot\text{m}$) + **Danotherm CBH 360 C T 406 210R** ($R_h = 210\,\Omega$)

*(Chi tiết phụ tải quy đổi, 2 bộ tham số động cơ Cột D/Cột G, thông số PI và các điểm lệch mở xem tại [context.md](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/context.md)).*

---

## 3. CẤU TRÚC THƯ MỤC WORKSPACE

```text
Project/
├── AGENT.md                         # Quy tắc làm việc bắt buộc cho AI
├── context.md                       # SSoT thông số, bản đồ năng lực & lộ trình
├── README.md                        # Mục lục tổng quan workspace
│
├── Mô phỏng đáp ứng động cơ/        # [ĐANG LÀM VIỆC]
│   ├── Siêu-xe-con.pptx             # Sản phẩm slide 43 trang hiện hành
│   ├── Huong_dan_doc_Excel_xe_con/  # Excel v2.1_a040.xlsx (chuẩn) + PDF giải thích công thức
│   ├── Tài liệu tham khảo/          # Đề bài gốc, bài giảng thầy Đỉnh, TCVN/IEC, tài liệu S-curve
│   ├── Workspace/                   # Sơ đồ Draw.io Slide 12-13, báo cáo họp (lưu ý: file .m/.slx DRN71M4 là bản cũ)
│   └── context.md                   # [LEGACY] Bản cũ 16/11/2026 (dùng DRN71M4) — giữ nguyên để đối chiếu
│
├── Các ac/                          # [THAM KHẢO] Tài liệu khóa trước, có slide [NHÓM 2] tham chiếu ĐC & FOC
├── Hình thức/                       # [THAM KHẢO] Hướng dẫn trình bày IMRaD, Assertion-Evidence, kịch bản slide
├── Mô phỏng/                        # [THAM KHẢO] Mẫu Simulink FOC sưu tầm
│
├── Lưu đồ dự án/                    # [LEGACY] Hồ sơ Systems Engineering cũ (tháng 10/2026) — giữ nguyên lưu trữ
├── Tiền khả thi/                    # [LEGACY] Hồ sơ tiền khả thi Block 0-1 cũ — giữ nguyên lưu trữ
└── extracted_imgs/                  # [LEGACY] Ảnh tách từ slide cũ
```

---

## 4. TRẠNG THÁI HIỆN TẠI & BƯỚC TIẾP THEO

- **Đã có trên `Siêu-xe-con.pptx` & `v2.1_a040.xlsx`:** Nguyên lý công nghệ, yêu cầu TĐĐ, cấu trúc hệ thống, tính chọn thiết bị (19/19 tiêu chí ĐẠT), kiểm chứng tham số & kéo tải trên PSIM, thiết kế PI RFOC sơ bộ và mô phỏng khởi động đầy tải S-curve.
- **Đang thiếu & ưu tiên làm ngay:**
  1. Thiết kế **Logic hoạt động hệ thống** (FSM vận hành, phối hợp phanh cơ, liên động an toàn).
  2. Viết **Bộ Test cases mô phỏng** bàn giao cho thành viên chạy **PSIM** + kiểm chứng độc lập trên **MATLAB/Simulink**.
  3. Rà soát/hiệu chỉnh công thức (nếu cần) và nắm chắc từng con số phục vụ bảo vệ.
- **Tạm khóa:** Viết báo cáo đồ án chi tiết cuối kỳ và mô hình con lắc chống lắc cáp treo.
