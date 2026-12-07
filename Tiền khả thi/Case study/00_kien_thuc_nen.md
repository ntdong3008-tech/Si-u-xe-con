# 📚 Kiến Thức Nền — Hiểu Cầu Trục Từ Số Không

> Tài liệu này dành cho bạn **chưa biết gì** về truyền động điện hay vật lý. Hãy đọc phần này trước khi đọc bất kỳ bài báo nào.

---

## 🏗️ Phần 1: Cầu Trục Là Gì?

### 1.1 Hình dung đơn giản

Hãy tưởng tượng bạn đang ở trong một nhà máy lớn. Trên trần nhà có hai **đường ray** chạy dọc theo nhà (hướng Bắc-Nam). Trên hai đường ray đó có một **dầm ngang** (chạy Đông-Tây). Trên dầm ngang đó lại có một **xe nhỏ** (trolley) chạy qua lại. Và trên xe nhỏ đó có một **móc câu** có thể kéo lên kéo xuống.

```
               ← Nhà máy →
    ╔══════════════════════════════╗
    ║  ray ray ray ray ray ray ray ║  ← Đường ray trên tường (2 bên)
    ║     ┌────────────────┐       ║
    ║     │   DẦM NGANG    │       ║  ← Bridge/Girder (chạy ngang)
    ║     │    [TROLLEY]   │       ║  ← Trolley (xe nhỏ, chạy trên dầm)
    ║     └────────────────┘       ║
    ║              │               ║
    ║           [MÓC]              ║  ← Hook (kéo hàng lên/xuống)
    ║           [HÀNG]             ║
    ╚══════════════════════════════╝
```

### 1.2 Ba chuyển động cơ bản

Một cầu trục có **3 hướng chuyển động**:

| Chuyển động | Tên kỹ thuật | Ví dụ |
|------------|-------------|-------|
| Lên/Xuống | **Hoisting** (nâng hạ) | Kéo hàng từ sàn lên cao |
| Ngang (Đông-Tây) | **Traversing / Trolley travel** | Xe nhỏ chạy dọc trên dầm |
| Dọc (Bắc-Nam) | **Travelling / Bridge travel** | Dầm ngang chạy dọc nhà máy |

Nhờ 3 chuyển động này, cầu trục có thể đưa hàng từ **bất kỳ điểm nào đến bất kỳ điểm nào** trong không gian 3D của nhà máy!

### 1.3 Tại sao cầu trục quan trọng?

- Nâng được hàng **hàng chục tấn** mà con người không thể tự làm
- Di chuyển nhanh, tiết kiệm thời gian sản xuất
- An toàn hơn dùng xe nâng (forklift) ở những nơi chật hẹp
- Dùng khắp nơi: xưởng thép, cảng biển, hàng không, xây dựng

---

## ⚡ Phần 2: Điện và Động Cơ — Giải Thích Từ Đầu

### 2.1 Động cơ điện là gì?

Động cơ điện là thiết bị **biến điện năng thành chuyển động quay**. Giống như bạn cắm máy khoan vào điện, khi có điện thì đầu mũi khoan quay.

**Nguyên lý đơn giản:** Khi dòng điện chạy qua dây dẫn đặt trong từ trường, dây dẫn sẽ bị lực từ trường đẩy — đó chính là lực làm quay động cơ.

### 2.2 Các thông số cơ bản của động cơ

Khi bạn đọc bài báo thấy thông số động cơ, hãy hiểu như sau:

| Thông số | Ký hiệu | Đơn vị | Nghĩa thực tế |
|---------|---------|--------|--------------|
| **Công suất** | P | kW | "Sức mạnh" của động cơ. 1 kW ≈ sức của 1.36 con ngựa. Motor 30 kW rất mạnh. |
| **Tốc độ quay** | n | rpm (vòng/phút) | Trục động cơ quay bao nhiêu vòng mỗi phút |
| **Mô-men xoắn** | T | N·m hoặc kg·cm | Lực xoắn tạo ra. Giống như khi bạn vặn nắp chai — lực x khoảng cách. |

**Mối quan hệ quan trọng:**
$$P = \frac{T \times n}{9550}$$

> Ví dụ: Động cơ 30 kW, 970 rpm → Mô-men xoắn T = 30×9550/970 ≈ 295 N·m

### 2.3 Tại sao phải có hộp số (Transmission/Gear)?

Vấn đề: Động cơ điện quay **rất nhanh** (970 rpm = ~16 vòng/giây) nhưng bánh xe cầu trục cần quay **rất chậm** (chỉ 9-10 rpm).

→ Hộp số **giảm tốc** (gearbox) có nhiệm vụ:
- Giảm tốc độ quay
- **Tăng mô-men xoắn** (theo tỷ lệ nghịch với tốc độ)

**Hình ảnh trực quan:**

```
Động cơ         Bánh răng nhỏ  →  Bánh răng lớn  →  Bánh xe
(970 rpm)       (20 răng)         (93 răng)         (9.55 rpm)
                 ↓ nhanh           ↑ chậm nhưng
                                     mạnh hơn
```

**Tỷ số truyền (i):** i = n_vào / n_ra = 970 / 9.55 ≈ 101.6

Trong bài báo Indonesia, họ chia làm 3 cấp giảm tốc, mỗi cấp i ≈ 4.66 (vì 4.66³ ≈ 101)

---

## 🔧 Phần 3: Các Bộ Phận Cơ Khí Cần Biết

### 3.1 Poros (Trục / Shaft)

Trục là thanh kim loại hình trụ dùng để **truyền chuyển động quay**. Giống như trục bánh xe đạp.

Khi chịu lực xoắn, trục bị ứng suất. Nếu ứng suất vượt ngưỡng → trục gãy → tai nạn.

**Công thức tính đường kính trục tối thiểu:**
$$d = \sqrt[3]{\frac{16 T_e}{\pi \tau_{max}}}$$

Trong đó:
- $T_e$ = mô-men xoắn tương đương (kết hợp uốn + xoắn)
- $\tau_{max}$ = ứng suất cắt cho phép của vật liệu

### 3.2 Roda Gigi (Bánh Răng / Gear)

Bánh răng là bánh hình tròn có các răng để ăn khớp với nhau. Dùng để truyền chuyển động và thay đổi tốc độ.

**Thông số chính:**
- **Z (số răng):** càng nhiều răng, bánh càng lớn
- **m (modun):** kích thước của mỗi răng
- **Đường kính:** d = m × Z

### 3.3 Kopling (Khớp nối / Coupling)

Khớp nối **kết nối hai trục** với nhau. Có nhiều loại. Bài báo Indonesia dùng **Kopling Flens** (khớp bích) — hai đĩa tròn bắt vít với nhau.

### 3.4 Rem (Phanh / Brake)

Trong cầu trục, phanh cực kỳ quan trọng vì phải giữ tải ở lơ lửng khi dừng. Phanh dùng lực ma sát để hãm chuyển động.

### 3.5 Bantalan (Ổ lăn / Bearing)

Ổ lăn đỡ trục quay, giảm ma sát. Giống như bánh xe trong trục bánh xe đạp.

---

## 📐 Phần 4: Vật Lý Cơ Bản Cần Thiết

### 4.1 Lực và Gia Tốc (Newton)

**Định luật 2 Newton:** $F = m \times a$

- $F$ = Lực (Newton, N)
- $m$ = Khối lượng (kg)
- $a$ = Gia tốc (m/s²)

> Ví dụ: Muốn tăng tốc Trolley nặng 100 kg lên 3 m/s², cần lực F = 100 × 3 = 300 N

### 4.2 Con Lắc — Tại Sao Tải Bị Dao Động?

Khi Trolley di chuyển rồi dừng đột ngột, tải (hàng treo dưới móc) tiếp tục chuyển động theo quán tính — **dao động như con lắc đồng hồ**.

**Chu kỳ con lắc:**
$$T = 2\pi\sqrt{\frac{l}{g}}$$

Trong đó:
- $l$ = chiều dài dây (ropy/cáp)
- $g$ = gia tốc trọng lực = 9.81 m/s²

> Ví dụ: Dây dài 3m → T = 2π√(3/9.81) ≈ 3.47 giây. Tải dao động qua lại mỗi 3.47 giây.

**Đây là vấn đề lớn trong cầu trục:** Nếu không kiểm soát, tải sẽ còn đung đưa nguy hiểm ngay cả khi xe đã dừng!

### 4.3 Ứng Suất và Biến Dạng

**Ứng suất (Stress)** là "áp lực nội bộ" của vật liệu khi chịu lực:
$$\sigma = \frac{F}{A}$$

- $F$ = lực tác dụng
- $A$ = diện tích mặt cắt ngang

**Biến dạng (Strain/Deformation):** Vật bị uốn cong, kéo dài hay nén lại dưới tác dụng của lực.

**Giới hạn an toàn:**
- **Yield Strength (giới hạn chảy):** Ứng suất mà nếu vượt qua, vật liệu bị biến dạng vĩnh viễn
- **Tensile Strength (giới hạn bền kéo):** Ứng suất mà nếu vượt qua, vật liệu bị phá hủy/đứt

> Thiết kế cần đảm bảo ứng suất thực tế **luôn nhỏ hơn** giới hạn an toàn!

### 4.4 Hệ Số An Toàn (Safety Factor / Sf)

$$\text{Safety Factor} = \frac{\text{Giới hạn bền của vật liệu}}{\text{Ứng suất thực tế}}$$

Thông thường Sf ≥ 2-3 (nghĩa là vật liệu có thể chịu được gấp 2-3 lần tải thực tế). Càng cao càng an toàn nhưng sẽ nặng và tốn kém hơn.

---

## 🎯 Phần 5: Tổng Quan 3 Bài Báo — Mỗi Bài Giải Quyết Vấn Đề Gì?

| | Bài 1 (Nhật, 1979) | Bài 2 (Indonesia, 2025) | Bài 3 (Thổ Nhĩ Kỳ, 2023) |
|--|---------------------|------------------------|--------------------------|
| **Vấn đề trọng tâm** | Tải bị đung đưa khi xe di chuyển | Thiết kế từng bộ phận cơ khí | Kiểm tra độ bền toàn bộ kết cấu |
| **Góc nhìn** | Điều khiển / Toán học | Cơ khí / Tính toán thiết kế | Kỹ thuật số / Mô phỏng máy tính |
| **Công cụ** | Lý thuyết điều khiển tối ưu | Công thức cơ khí truyền thống | SolidWorks + ANSYS |
| **Kết quả** | Bảng tra thời gian chuyển tối ưu | Bản thiết kế + bản vẽ 2D/3D | Xác nhận kết cấu an toàn |

→ **Đọc file tiếp theo:**
- [`01_bai1_nhat_ban.md`](./01_bai1_nhat_ban.md) — Bài báo Nhật (điều khiển tối ưu)
- [`02_bai2_indonesia.md`](./02_bai2_indonesia.md) — Bài báo Indonesia (thiết kế cơ khí)
- [`03_bai3_tho_nhi_ky.md`](./03_bai3_tho_nhi_ky.md) — Bài báo Thổ Nhĩ Kỳ (phân tích FEM)
- [`04_tong_hop_so_sanh.md`](./04_tong_hop_so_sanh.md) — Tổng hợp & so sánh
