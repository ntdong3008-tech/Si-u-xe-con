# 📄 Bài Báo 2: Thiết Kế Cơ Khí Cầu Trục 10 Tấn (Indonesia, 2025)

> **Tên gốc:** "Perencanaan Sistem Trolley dan Bridge Pada Overhead Travelling Crane Beban Angkat 10 Ton"  
> **Tên tiếng Việt:** "Thiết Kế Hệ Thống Trolley và Bridge của Cầu Trục Treo 10 Tấn"  
> **Tác giả:** Petrus Gregorius Feto, Wartono, Sutrisna — Institut Teknologi Nasional Yogyakarta, Indonesia  
> **Năm:** 2025  
> **Ngôn ngữ gốc:** Tiếng Indonesia  

---

## 🎯 Bài Báo Này Làm Gì?

Nếu Bài 1 hỏi **"Điều khiển thế nào cho tối ưu?"**, thì Bài 2 hỏi **"Phải thiết kế các chi tiết cơ khí như thế nào?"**

Đây là bài thiết kế **kỹ thuật thực hành** — tác giả đi qua từng bộ phận, tính toán kích thước, chọn vật liệu, và kiểm tra an toàn.

**Nhiệm vụ thiết kế:** Cầu trục treo (Overhead Travelling Crane) với:
- Tải nâng: **10 tấn** (= 10,000 kg)
- Khoảng cách (span): **20 mét**
- Tốc độ di chuyển: **15 m/phút**

---

## 🏗️ Tổng Quan Cấu Trúc Cầu Trục Trong Bài

Overhead Travelling Crane (OTC) có **3 hệ thống chính**:

```
┌─────────────────────────────────────────────────┐
│                  NHÀ XƯỞNG                      │
│                                                 │
│  ──ray────────────────────────────────ray──      │
│    │         DẦM NGANG (Bridge)       │          │
│    │    ┌──────────────────────┐      │          │
│    │    │      TROLLEY         │      │          │
│    │    └──────────────────────┘      │          │
│    │              │ dây cáp           │          │
│    │           [MÓCHOOK]             │          │
│    │           [  HÀNG  ]            │          │
└─────────────────────────────────────────────────┘

HỆ THỐNG 1: Hoisting — Kéo hàng lên/xuống (dây cáp + motor nâng)
HỆ THỐNG 2: Trolley — Xe nhỏ chạy ngang trên dầm (BÀI NÀY TẬP TRUNG)
HỆ THỐNG 3: Bridge/Travelling — Dầm chạy dọc nhà xưởng (BÀI NÀY TẬP TRUNG)
```

---

## 🔩 Bước 1: Tính Toán Bánh Xe (Roda Jalan)

### Bối cảnh

Trolley (xe nhỏ) đứng trên 4 bánh xe, chạy trên đỉnh dầm ngang. Các bánh xe phải chịu toàn bộ trọng lượng của tải + bản thân trolley.

### Tính lực tác dụng lên mỗi bánh xe

**Dữ liệu đầu vào:**
- Q = Trọng lượng hàng + móc = **10,047 kg**
- Gt = Trọng lượng trolley + thiết bị = **4,000 kg**
- Số bánh xe = **4**

**Lực tối đa trên mỗi bánh:**
$$P_{max} = \frac{Q + G_t}{4} = \frac{10047 + 4000}{4} = 3511 \text{ kg}$$

> 💡 **Giải thích:** Chia đều cho 4 bánh. Giống như cái bàn 4 chân — mỗi chân chịu 1/4 trọng lượng.

### Kiểm tra ứng suất tiếp xúc

Khi bánh xe lăn trên ray, tại điểm tiếp xúc có ứng suất lớn (vì diện tích tiếp xúc rất nhỏ).

**Công thức kiểm tra:**
$$\sigma_{max} = 600\sqrt{\frac{P \cdot k}{b \cdot r}}$$

Trong đó:
- P = 3511 kg (lực trên mỗi bánh)
- b = 7 cm (bề rộng mặt ray)
- r = 0.35 cm (bán kính mặt tiếp xúc)
- k = 0.2 (hệ số vận tốc lăn)

**Kết quả:** $\sigma_{max} = 600\sqrt{\frac{3511 \times 0.2}{7 \times 4}} \approx 3004 \text{ kg/cm}^2$

**Kiểm tra:** Vật liệu dùng Hardened Steel 6 có giới hạn cho phép = **9,500 kg/cm²**

→ 3004 < 9500 ✅ → **Bánh xe an toàn!**

---

## ⚙️ Bước 2: Thiết Kế Hệ Thống Truyền Động (Transmisi)

### Vấn đề cần giải quyết

**Động cơ điện** quay nhanh (970 rpm) nhưng **bánh xe** cần quay chậm (9.55 rpm) để đảm bảo vận tốc trolley = 15 m/phút.

**Tỷ số cần giảm:** i_tổng = 970 / 9.55 ≈ 101.6

### Tại sao không làm một cấp giảm tốc?

Tỷ số i = 101.6 là quá lớn cho một cặp bánh răng. Bánh răng sẽ có kích thước cực kỳ lớn, nặng và khó chế tạo.

**Giải pháp:** Dùng **3 cấp giảm tốc** với i = 4.66 mỗi cấp:

$$i_{mỗi cấp} = \sqrt[3]{101.6} \approx 4.66$$

Vì $4.66 \times 4.66 \times 4.66 \approx 101.2 \approx 101.6$

### Sơ đồ truyền động

```
Motor      Cấp 1         Cấp 2         Cấp 3        Bánh xe
970 rpm  →[RG1-RG2]→ 208 rpm →[RG3-RG4]→ 45 rpm →[RG5-RG6]→ 9.55 rpm
         i = 4.66           i = 4.66           i = 4.66
```

**Giải thích từng cặp bánh răng (RG = Roda Gigi):**
- RG1 (20 răng, 970 rpm) → ăn khớp → RG2 (93 răng, 208 rpm)
  - Tỷ số: 93/20 = 4.65 ✓
- RG3 (20 răng, 208 rpm) → ăn khớp → RG4 (93 răng, 45 rpm)
- RG5 (30 răng, 45 rpm) → ăn khớp → RG6 (140 răng, 9.55 rpm)

### Thông số bánh răng

Bảng tóm tắt (từ Bảng 2 trong bài báo):

| Tên | Số răng Z | Modun m | Đường kính d₀ | Tốc độ n |
|-----|----------|---------|--------------|---------|
| RG1 | 20 | 6 | 120 mm | 970 rpm |
| RG2 | 93 | 6 | 558 mm | 208 rpm |
| RG3 | 20 | 6 | 120 mm | 208 rpm |
| RG4 | 93 | 6 | 588 mm | 45 rpm |
| RG5 | 30 | 6 | 180 mm | 45 rpm |
| RG6 | 140 | 6 | 840 mm | 9.55 rpm |

> 💡 **Đường kính = Modun × Số răng**: d = m × Z = 6 × 20 = 120 mm ✓

---

## 🔩 Bước 3: Tính Toán Trục (Poros)

### Tại sao cần tính trục?

Trục là thanh thép truyền mô-men xoắn từ bánh răng này sang bánh răng khác. Nếu trục quá nhỏ → bị gãy → tai nạn nguy hiểm!

### Phương pháp tính

**Vật liệu trục:** S45C (thép cacbon 0.45%)
- Giới hạn bền kéo: $\sigma_B = 58$ kg/mm²
- Hệ số an toàn: $S_{f1} = 6$, $S_{f2} = 3$

**Ứng suất xoắn cho phép:**
$$\tau_a = \frac{\sigma_B}{S_{f1} \times S_{f2}} = \frac{58}{6 \times 3} = 3.2 \text{ kg/mm}^2$$

**Đường kính trục tối thiểu** (Trục I):
$$d_0 = \sqrt[3]{\frac{16 T_e}{\pi \tau_{max}}} = \sqrt[3]{\frac{16\sqrt{M_b^2 + T_1^2}}{3.14 \times 3.2}}$$

$$d_0 = \sqrt[3]{\frac{16\sqrt{20547^2 + 42173^2}}{3.14 \times 3.2}} \approx 42.1 \text{ mm} \rightarrow \text{chọn } 45 \text{ mm}$$

> 💡 **Chú ý:** Họ chọn 45 mm (lớn hơn 42.1 mm) vì phải chọn kích thước **tiêu chuẩn** có bán sẵn trên thị trường!

### Tóm tắt 4 trục

| Trục | Đường kính tính | Đường kính chọn | Vật liệu |
|------|----------------|-----------------|---------|
| I | 42.1 mm | 45 mm | S45C |
| II | ~63 mm | 65 mm | S45C |
| III | ~118 mm | 120 mm | S45C |
| IV | ~138 mm | 140 mm | S45C |

Trục càng về sau (gần bánh xe) → mô-men càng lớn → đường kính trục càng lớn!

---

## 🔗 Bước 4: Thiết Kế Khớp Nối (Kopling Flens)

### Chức năng

Khớp bích (Flange Coupling) kết nối trục động cơ với hộp số. Có 4 bulong bắt hai đĩa lại với nhau.

### Tính toán

**Công suất thiết kế** (thêm hệ số va đập fc = 1.4):
$$P_d = f_c \times N = 1.4 \times 30 = 42 \text{ kW}$$

**Mô-men xoắn:**
$$T = 9.74 \times 10^5 \times \frac{P_d}{n_{motor}} = 9.74 \times 10^5 \times \frac{42}{970} = 42173 \text{ kg·mm}$$

**Kiểm tra ứng suất cắt bulong:**

Số bulong hiệu quả: $n_e = 0.5 \times 4 = 2$ bulong (hệ số hiệu quả 0.5)

$$\tau_{baut} = \frac{8T}{\pi d^2 n_e B} = \frac{8 \times 42173}{\pi \times 14^2 \times 2 \times 140} = 1.95 \text{ kg/mm}^2$$

Ứng suất cho phép: $\tau_{a,ijin} = \frac{50}{6 \times 2} = 4.16$ kg/mm²

→ 1.95 < 4.16 ✅ → **Bulong an toàn!**

---

## 🛑 Bước 5: Tính Toán Phanh (Rem)

### Tầm quan trọng

Phanh của cầu trục phải có khả năng **giữ tải lơ lửng** khi mất điện. Phanh hỏng = tải rơi tự do = tai nạn chết người.

### Tính toán mô-men phanh

$$M_{br} = v \times M \times \eta^2 = 3 \times 2215 \times 0.9^2 = 5980.6 \text{ kg·cm}$$

Trong đó:
- v = 3 (hệ số an toàn phanh, lấy từ tiêu chuẩn Rudenko)
- M = 2215 kg·cm (mô-men xoắn cần phanh)
- η = 0.9 (hiệu suất cơ cấu phanh)

### Kiểm tra áp suất tiếp xúc

$$P_{kiểm tra} = \frac{N}{F} = \frac{331.14}{1913.43} = 0.173 \text{ kg/cm}^2$$

**So với giới hạn cho phép:** $P_{an toàn} = 3 \div 6$ kg/cm²

→ 0.173 < 3 ✅ → **Phanh hoạt động an toàn!**

---

## 🏗️ Bước 6: Tính Toán Dầm Ngang (Bridge/Rangka Batang)

### Trọng lượng dầm ngang

$$G_{utama} = 10 \times Q_{ton} \times (L - 5) + 700$$
$$G_{utama} = 10 \times 10 \times (20 - 5) + 700 = 2200 \text{ kg}$$

### Lực tác dụng lên bánh xe Bridge

Khi trolley + tải nằm ở vị trí bất lợi nhất (lệch về một đầu):

$$P_{maks} = \frac{G}{4} + \frac{Q + G_0}{2} \times \frac{L - e}{L}$$

$$P_{maks} = \frac{4000}{4} + \frac{12047}{2} \times \frac{20 - 5}{5} = 7027 \text{ kg}$$

---

## 🔧 Bảo Dưỡng và Vận Hành

### Hai loại bảo dưỡng

| Loại | Tên | Mô tả |
|------|-----|-------|
| **Preventive Maintenance** | Bảo dưỡng phòng ngừa | Kiểm tra định kỳ, thay dầu, siết bulong — làm trước khi hỏng |
| **Breakdown Maintenance** | Bảo dưỡng sửa chữa | Sửa khi đã hỏng — đây là hậu quả của không làm Preventive |

### Quy trình vận hành an toàn

✅ Trước khi vận hành:
- Tất cả công tắc về vị trí trung tính/zero
- Không có người đứng dưới tải

⛔ Không được:
- Vận hành khi có dấu hiệu nguy hiểm
- Nâng tải vượt quá sức chịu tải (10 tấn trong trường hợp này)
- Bỏ rơi cầu trục khi đang vận hành

---

## 📋 Tóm Tắt Bài Báo 2

| Khía cạnh | Chi tiết |
|-----------|---------|
| **Loại** | Thiết kế kỹ thuật cơ khí truyền thống |
| **Tải trọng** | 10 tấn |
| **Span (nhịp)** | 20 mét |
| **Vận tốc trolley** | 15 m/phút |
| **Số cấp hộp số** | 3 cấp, i = 4.66/cấp |
| **Công suất motor** | 30 kW, 970 rpm |
| **Kết quả** | Bản vẽ 2D và 3D đầy đủ |

### Quy trình thiết kế theo thứ tự

```
1. Xác định yêu cầu kỹ thuật (10 tấn, 20m, 15m/phút)
        ↓
2. Chọn motor điện phù hợp
        ↓
3. Tính tỷ số truyền → thiết kế hộp số bánh răng
        ↓
4. Tính đường kính trục cho từng cấp
        ↓
5. Thiết kế khớp nối, phanh, ổ lăn
        ↓
6. Kiểm tra tất cả đều dưới giới hạn cho phép
        ↓
7. Vẽ bản vẽ 2D và 3D
```

---

> 📌 **Tiếp theo:** Đọc [Bài 3 — Thổ Nhĩ Kỳ](./03_bai3_tho_nhi_ky.md) về phân tích bằng máy tính.
