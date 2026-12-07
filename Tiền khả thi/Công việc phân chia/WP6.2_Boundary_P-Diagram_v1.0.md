# BÁO CÁO TUẦN 6 – WP6.2
# Sơ đồ Ranh giới (Boundary Diagram) & Sơ đồ Tham số (P-Diagram)
# Người thực hiện: Nghiêm Trọng Đông (PM/SE)
# Phiên bản: v1.0 | Ngày: 05/10/2026

---

## 1. SƠ ĐỒ RANH GIỚI HỆ THỐNG (BOUNDARY DIAGRAM v1.0)

### 1.1 Mục đích
Xác định rõ ranh giới của hệ thống cần thiết kế trong đồ án:
- **In-Scope:** Các thành phần mà nhóm chịu trách nhiệm tính toán, thiết kế, mô phỏng.
- **Out-of-Scope:** Các thành phần tồn tại nhưng nhóm KHÔNG thiết kế, chỉ tương tác với hệ thống.

### 1.2 Sơ đồ Ranh giới

```
╔══════════════════════════════════════════════════════════════════════════════════╗
║           MÔTRƯỜNG NGOÀI (OUT-OF-SCOPE — Có sẵn, nhóm không thiết kế)          ║
║                                                                                  ║
║   ┌─────────────────┐       ┌────────────────────┐       ┌───────────────────┐  ║
║   │ LƯỚI ĐIỆN NHÀ  │       │   NGƯỜI VẬN HÀNH   │       │  ĐƯỜNG RAY /      │  ║
║   │ MÁY (3pha/380V │       │ (Cấp lệnh tiến/lùi,│       │  DẦM CHÍNH        │  ║
║   │ /50Hz)          │       │  tốc độ, E-stop)   │       │  CẦU TRỤC         │  ║
║   └────────┬────────┘       └─────────┬──────────┘       └────────┬──────────┘  ║
║            │ Nguồn P        │ Lệnh điều khiển              │ Lực phản lực ray   ║
╚════════════╪════════════════╪══════════════════════════════╪════════════════════╝
             │                │                              │
╔════════════╪════════════════╪══════════════════════════════╪════════════════════╗
║   IN-SCOPE — HỆ THỐNG TRUYỀN ĐỘNG XE CON CẦU TRỤC (Nhóm thiết kế)            ║
║            │                │                              │                    ║
║   ┌────────▼────────┐  ┌────▼──────────────────────┐       │                    ║
║   │  BIẾN TẦN VFD   │  │  BỘ TẠO QUỸ ĐẠO          │       │                    ║
║   │  (FOC Control)  │◄─┤  CHUYỂN ĐỘNG              │       │                    ║
║   │  - Clarke/Park  │  │  (Giới hạn a ≤ 0.5 m/s²  │       │                    ║
║   │  - PWM          │  │   và ρ ≤ 2 m/s³)          │       │                    ║
║   └────────┬────────┘  └───────────────────────────┘       │                    ║
║            │ U_3pha điều chế                                │                    ║
║   ┌────────▼────────┐                                       │                    ║
║   │  ĐỘNG CƠ KĐB    │                                       │                    ║
║   │  3 PHA (Motor)  │                                       │                    ║
║   └────────┬────────┘                                       │                    ║
║            │ Mô-men quay M                                  │                    ║
║   ┌────────▼────────┐                                       │                    ║
║   │  HỘP GIẢM TỐC   │                                       │                    ║
║   │  (i ≈ 100,       │                                       │                    ║
║   │   η = 0.85)      │                                       │                    ║
║   └────────┬────────┘                                       │                    ║
║            │ Mô-men M_bánh                                  │                    ║
║   ┌────────▼────────┐                                       │                    ║
║   │  CỤM BÁNH XE    ├───────────────────────────────────────┤ Lực kéo F_kéo     ║
║   │  (d=0.25m)       │ → chuyển mô-men quay                 │                    ║
║   └─────────────────┘   thành lực đẩy tịnh tiến             │                    ║
║                                                              │                    ║
║   ┌─────────────────────────────────────────────────┐       │                    ║
║   │           VÒNG PHẢN HỒI & BẢO VỆ               │       │                    ║
║   │  ┌───────────┐  ┌───────────┐  ┌─────────────┐ │       │                    ║
║   │  │  ENCODER  │  │ CẢM BIẾN │  │ ĐIỆN TRỞ    │ │       │                    ║
║   │  │ (Phản hồi │  │ DÒNG     │  │ XẢ HÃM      │ │       │                    ║
║   │  │  tốc độ ω)│  │ (ia, ib) │  │ (Brake Res.)│ │       │                    ║
║   │  └───────────┘  └───────────┘  └─────────────┘ │       │                    ║
║   │  ┌──────────────────────────────────────────┐  │       │                    ║
║   │  │ LOGIC BẢO VỆ: Limit Switch, E-Stop,     │  │       │                    ║
║   │  │ Quá dòng, Quá áp, Quá nhiệt             │  │       │                    ║
║   │  └──────────────────────────────────────────┘  │       │                    ║
║   └─────────────────────────────────────────────────┘       │                    ║
╚════════════════════════════════════════════════════════════╪════════════════════╝
                                                              │
╔═════════════════════════════════════════════════════════════╪════════════════════╗
║           PHẦN TẢI (OUT-OF-SCOPE — Nhóm không thiết kế)    │                    ║
║                                                              │                    ║
║   ┌──────────────────────┐     ┌───────────────────────────▼──────────────────┐  ║
║   │ CƠ CẤU NÂNG HẠ       │     │  KHUNG XE CON (Xe con di chuyển trên ray)    │  ║
║   │ (Tời, cáp, móc)      │     │  Toàn bộ khối lượng M_xe + M_tải = 13,444kg │  ║
║   └──────────────────────┘     └──────────────────────────────────────────────┘  ║
║                                                                                  ║
║   ┌──────────────────────────────────────────────────────────────────────────┐   ║
║   │ HÀNG HÓA / TẢI TRỌNG: 12,222 kg (móc treo dưới cơ cấu nâng hạ)        │   ║
║   └──────────────────────────────────────────────────────────────────────────┘   ║
╚══════════════════════════════════════════════════════════════════════════════════╝
```

### 1.3 Bảng phân định In-Scope / Out-of-Scope

| STT | Thành phần | Vai trò | Phân loại |
|-----|------------|---------|-----------|
| 1 | Bộ tạo quỹ đạo chuyển động (giới hạn a, ρ) | Tạo tín hiệu đặt tốc độ mượt mà | **IN-SCOPE** |
| 2 | Biến tần VFD (FOC – Clarke/Park – PWM) | Điều khiển biên độ và tần số điện áp cấp cho động cơ | **IN-SCOPE** |
| 3 | Mạch vòng PI dòng điện (2 vòng: id, iq) | Bộ điều chỉnh dòng điện trong tọa độ dq | **IN-SCOPE** |
| 4 | Mạch vòng PI tốc độ (1 vòng) | Bộ điều chỉnh tốc độ quay động cơ | **IN-SCOPE** |
| 5 | Động cơ không đồng bộ 3 pha (KĐB) | Nguồn mô-men quay | **IN-SCOPE** |
| 6 | Hộp giảm tốc (i ≈ 100, η = 0.85) | Biến đổi tốc độ và nhân mô-men | **IN-SCOPE** |
| 7 | Cụm bánh xe (d = 0.25 m) | Chuyển mô-men quay → lực tịnh tiến | **IN-SCOPE** |
| 8 | Encoder (phản hồi tốc độ ω) | Đo tốc độ quay thực tế | **IN-SCOPE** |
| 9 | Cảm biến dòng điện (ia, ib) | Phản hồi dòng stator về biến tần | **IN-SCOPE** |
| 10 | Điện trở xả hãm (Brake Resistor + Chopper) | Tiêu tán năng lượng hãm tái sinh | **IN-SCOPE** |
| 11 | Logic bảo vệ (Limit switch, E-stop, OC, OV, OT) | Dừng an toàn khi sự cố | **IN-SCOPE** |
| 12 | Phanh cơ khí (Electromagnetic Brake) | Giữ xe con khi dừng hẳn | **IN-SCOPE** |
| – | – | – | – |
| 13 | Lưới điện nhà máy (3 pha 380V/50Hz) | Nguồn cấp (đầu vào hệ thống) | **OUT-OF-SCOPE** |
| 14 | Người vận hành (cấp lệnh qua remote/HMI) | Giao diện người dùng | **OUT-OF-SCOPE** |
| 15 | Đường ray và dầm chính cầu trục | Kết cấu cơ khí đỡ xe con | **OUT-OF-SCOPE** |
| 16 | Cơ cấu nâng hạ (tời, cáp, móc, tang) | Cơ cấu nâng (đồ án khác) | **OUT-OF-SCOPE** |
| 17 | Hàng hóa / Tải trọng (12,222 kg) | Đối tượng vận chuyển | **OUT-OF-SCOPE** |
| 18 | Chống lắc tải chủ động (Anti-sway dùng Camera/Fuzzy) | Tính năng nâng cao, nằm ngoài phạm vi đồ án | **OUT-OF-SCOPE** |
| 19 | Phát hiện vật cản | Tính năng nâng cao, nằm ngoài phạm vi đồ án | **OUT-OF-SCOPE** |

> **Ghi chú về chống lắc:** Hệ thống CÓ kiểm soát gia tốc (a ≤ 0.5 m/s²) và độ giật (ρ ≤ 2 m/s³) thông qua bộ tạo quỹ đạo — điều này giúp GIẢM LẮC THỤ ĐỘNG. Tuy nhiên, hệ thống chống lắc chủ động vòng kín (dùng Camera đo góc lắc, Fuzzy Logic) là OUT-OF-SCOPE.

---

## 2. SƠ ĐỒ THAM SỐ P-DIAGRAM (P-Diagram v1.0 — chuẩn Six Sigma)

### 2.1 Mục đích
P-Diagram (Parameter Diagram) giúp xác định rõ:
- **Signal (Tín hiệu vào):** Đầu vào mà người vận hành/hệ thống cấp cho hệ thống.
- **Noise (Yếu tố nhiễu):** Các yếu tố không kiểm soát được ảnh hưởng đến đầu ra.
- **Control (Yếu tố điều khiển):** Các thông số mà nhóm thiết kế và có thể điều chỉnh.
- **CTQ Output (Đầu ra Chất lượng Trọng yếu):** Chỉ tiêu mà hệ thống phải đạt.

### 2.2 P-Diagram

```
                    ┌─────────────────────────────────────────┐
                    │         YẾU TỐ NHIỄU (NOISE)           │
                    │                                         │
                    │  N1. Tải thay đổi 0 ÷ 12,222 kg        │
                    │  N2. Hệ số ma sát ray thay đổi          │
                    │      (μ = 0.15 ÷ 0.25, khi bẩn/khô)    │
                    │  N3. Điện áp lưới dao động ±10%         │
                    │      (380V ± 38V)                        │
                    │  N4. Nhiệt độ môi trường 10÷40°C        │
                    │      → Điện trở stator/rotor thay đổi   │
                    │  N5. Mài mòn bánh xe theo tuổi thọ      │
                    └──────────────────┬──────────────────────┘
                                       │
                                       ▼
┌────────────────────┐    ┌────────────────────────────────┐    ┌──────────────────────────────┐
│   TÍN HIỆU VÀO     │    │                                │    │   ĐẦU RA CTQ (Critical to    │
│   (SIGNAL)         │    │  HỆ THỐNG TRUYỀN ĐỘNG XE CON  │    │    Quality)                  │
│                    │───►│  CẦU TRỤC (FOC + Encoder)      │───►│                              │
│  S1. Lệnh vận tốc  │    │                                │    │  CTQ-1: Gia tốc              │
│  đặt v_ref         │    │  • Bộ tạo quỹ đạo (a, ρ)       │    │  a ≤ 0.5 m/s²               │
│  (0 ÷ 0.12 m/s)    │    │  • Biến tần VFD (FOC)          │    │                              │
│                    │    │  • Mạch vòng PI tốc độ          │    │  CTQ-2: Độ giật              │
│  S2. Lệnh chiều    │    │  • Mạch vòng PI dòng id, iq     │    │  ρ ≤ 2 m/s³                 │
│  di chuyển         │    │  • Motor KĐB 3 pha              │    │                              │
│  (Tiến / Lùi)      │    │  • Hộp giảm tốc i ≈ 100         │    │  CTQ-3: Sai lệch tốc độ     │
│                    │    │  • Cụm bánh xe d = 0.25m        │    │  xác lập ≤ 5%               │
│  S3. Lệnh E-stop   │    │  • Encoder phản hồi ω           │    │                              │
│  (Dừng khẩn cấp)   │    │  • Cảm biến dòng ia, ib         │    │  CTQ-4: Hệ thống phải dừng  │
│                    │    │  • Logic bảo vệ & Limit switch  │    │  an toàn khi E-stop          │
│  S4. Nguồn điện    │    │  • Điện trở xả hãm             │    │  trong ≤ 2 giây              │
│  3 pha 380V/50Hz   │    │                                │    │                              │
└────────────────────┘    └────────────────────────────────┘    └──────────────────────────────┘
                                       ▲
                                       │
                    ┌──────────────────┴──────────────────────┐
                    │       YẾU TỐ ĐIỀU KHIỂN (CONTROL)      │
                    │                                         │
                    │  C1. Hệ số PI tốc độ: Kp_ω, Ki_ω       │
                    │  C2. Hệ số PI dòng: Kp_i, Ki_i          │
                    │  C3. Profile quỹ đạo: giá trị a, ρ đặt │
                    │  C4. Tỷ số truyền hộp giảm tốc i       │
                    │  C5. Công suất điện trở hãm R_h         │
                    │  C6. Ngưỡng bảo vệ: I_max, U_max, T_max│
                    │  C7. Ngưỡng Limit switch (mm)           │
                    └─────────────────────────────────────────┘
```

### 2.3 Bảng chi tiết các tham số

#### Yếu tố Nhiễu (Noise Factors)
| Mã | Yếu tố nhiễu | Mức dao động | Ảnh hưởng đến CTQ |
|----|-------------|--------------|-------------------|
| N1 | Tải trọng thay đổi | 0 ÷ 12,222 kg (thay đổi giữa các chu kỳ) | CTQ-1, CTQ-2, CTQ-3 |
| N2 | Hệ số ma sát ray | μ = 0.15 ÷ 0.25 (khi ray khô/bẩn/có dầu) | CTQ-1, CTQ-3 |
| N3 | Điện áp lưới dao động | 380V ± 10% (342V ÷ 418V) | CTQ-1, CTQ-2 |
| N4 | Nhiệt độ môi trường | 10°C ÷ 40°C → điện trở động cơ thay đổi ±15% | CTQ-3 |
| N5 | Mài mòn bánh xe | Đường kính bánh xe giảm theo thời gian | CTQ-3 |

#### Yếu tố Điều khiển (Control Factors) — Thông số nhóm thiết kế
| Mã | Thông số điều khiển | Phương pháp xác định | WP liên quan |
|----|---------------------|----------------------|--------------|
| C1 | Kp_ω, Ki_ω (PI tốc độ) | Tiêu chuẩn Tối ưu Đối xứng | WP7: Đỗ Khải |
| C2 | Kp_i, Ki_i (PI dòng điện) | Tiêu chuẩn Tối ưu Module | WP7: Đỗ Khải |
| C3 | Giá trị a_đặt, ρ_đặt cho bộ tạo quỹ đạo | Lấy từ PRD: a≤0.5, ρ≤2 | WP7: Đỗ Khải |
| C4 | Tỷ số truyền i | Tính chọn từ tốc độ motor/bánh xe | WP6.3: Nguyên Bình |
| C5 | Điện trở hãm R_h | Tính từ năng lượng hãm | WP7: Nguyên Bình |
| C6 | Ngưỡng bảo vệ I_max, U_max, T_max | Theo catalog biến tần chọn | WP7: Bá Hưng |
| C7 | Vị trí Limit switch | Theo chiều dài dầm cầu | WP7: Bá Hưng |

#### Đầu ra CTQ (Critical to Quality)
| Mã | Chỉ tiêu | Giá trị yêu cầu | SRS liên kết | Test liên kết |
|----|----------|-----------------|--------------|---------------|
| CTQ-1 | Gia tốc cực đại | a ≤ 0.5 m/s² | SRS-03 | T-01 |
| CTQ-2 | Độ giật cực đại | ρ ≤ 2 m/s³ | SRS-04 | T-02 |
| CTQ-3 | Sai lệch tốc độ xác lập | ≤ 5% | SRS-01 | T-03 |
| CTQ-4 | Thời gian dừng khi E-stop | ≤ 2 giây | SRS-05 | T-04 |

---

## 3. THÔNG TIN TÀI LIỆU

| Trường | Nội dung |
|--------|---------|
| Tên tài liệu | Boundary Diagram v1.0 & P-Diagram CTQ v1.0 |
| Mã tài liệu | WP6.2-BD-PD-v1.0 |
| Người thực hiện (R) | Nghiêm Trọng Đông (PM/SE) |
| Người chịu trách nhiệm (A) | Nghiêm Trọng Đông (PM/SE) |
| Tư vấn (C) | Nguyễn Bá Hưng, Phạm Văn Hưng |
| Nhận tin (I) | Nguyễn Hải Trung |
| Ngày tạo | 05/10/2026 |
| Dựa trên | PRD v3.0, SOW v1.0 |
| Trạng thái | ✅ Hoàn thành – chờ review |
