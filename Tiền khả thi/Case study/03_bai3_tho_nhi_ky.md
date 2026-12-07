# 📄 Bài Báo 3: Thiết Kế & Phân Tích Cầu Trục Dầm Đôi (Thổ Nhĩ Kỳ, 2023)

> **Tên gốc:** "Design and Analysis of Double Girder Overhead Crane System"  
> **Tác giả:** Serap Özhan Doğan — Đại học Beykent, Istanbul, Thổ Nhĩ Kỳ  
> **Năm:** 2023  
> **Tạp chí:** Journal of Radiation Research and Applied Sciences (Elsevier)  
> **Ngôn ngữ:** Tiếng Anh  

---

## 🎯 Bài Báo Này Làm Gì?

Bài báo này trả lời câu hỏi: **"Kết cấu thép của cầu trục có đủ bền khi chịu tải không?"**

**Phương pháp:** Không chỉ tính bằng công thức tay — mà dùng **phần mềm máy tính** (SolidWorks + ANSYS) để mô phỏng vật lý chính xác hơn.

**Ứng dụng cụ thể:** Thiết kế cầu trục để vận chuyển **cuộn tôn mạ kẽm** trong nhà máy thép.

---

## 🏭 Bối Cảnh Ứng Dụng

Trong ngành thép, người ta sản xuất những cuộn tôn mạ kẽm (galvanized coil) rất nặng:
- Trọng lượng: **2 đến 6 tấn** mỗi cuộn
- Đường kính: **lên đến 1500 mm**
- Độ dày tôn: 0.20 - 5 mm

Cần cầu trục để nâng, di chuyển các cuộn này trong nhà máy.

---

## 🔧 Phần 1: Thông Số Thiết Kế

### Dữ liệu đầu vào

| Thông số | Giá trị |
|---------|--------|
| Tải nâng | 10,000 kg (10 tấn) |
| Tốc độ nâng | 0–15 m/phút (điều chỉnh vô cấp) |
| Chiều cao nâng | 5 m |
| Chiều dài nhịp bridge | 6 m |
| Hệ thống puli | 8/4 (reeving) |

### Thông số hệ thống

| Hệ thống | Motor | Tốc độ |
|---------|-------|--------|
| Nâng hạ (Hoist) | 65 kW, 1000 rpm | 4 m/phút |
| Di chuyển xe (Car) | 4 kW, 1000 rpm | 16 rpm |
| Di chuyển bridge | 10 kW, 1000 rpm | 147.7 rpm |

---

## 🖥️ Phần 2: Phương Pháp Phần Tử Hữu Hạn (FEM) — Giải Thích Đơn Giản

### FEM là gì?

FEM (Finite Element Method) = **Phương pháp Phần Tử Hữu Hạn** là cách dùng máy tính để tính ứng suất và biến dạng của vật thể phức tạp.

### Nguyên lý cơ bản (rất đơn giản)

**Vấn đề:** Tính toán ứng suất trong một dầm thép phức tạp bằng tay rất khó — quá nhiều biến.

**Giải pháp của FEM:**
1. Chia vật thể lớn thành **hàng nghìn mảnh nhỏ** (gọi là "phần tử" hay "element")
2. Tính ứng suất trong từng mảnh nhỏ đơn giản
3. Ghép lại → có bức tranh toàn bộ

**Hình ảnh trực quan:**

```
Dầm thép thực tế:       Dầm sau khi chia phần tử (FEM mesh):
                        ┌─┬─┬─┬─┬─┬─┬─┬─┬─┬─┬─┐
╔══════════════╗  →     ├─┼─┼─┼─┼─┼─┼─┼─┼─┼─┼─┤
║              ║        ├─┼─┼─┼─┼─┼─┼─┼─┼─┼─┼─┤
╚══════════════╝        └─┴─┴─┴─┴─┴─┴─┴─┴─┴─┴─┘
                          Mỗi ô nhỏ = 1 phần tử
```

Máy tính tính cho từng ô nhỏ → biết ô nào bị căng nhiều nhất → tìm điểm nguy hiểm!

### Phần mềm sử dụng

| Phần mềm | Chức năng |
|---------|----------|
| **SolidWorks** | Vẽ mô hình 3D của cầu trục |
| **ANSYS Workbench** | Phân tích FEM — tính ứng suất, biến dạng |

---

## 📐 Phần 3: Tính Toán Lý Thuyết (Trước Khi Mô Phỏng)

### Tải trọng tác dụng lên dầm

Bài báo tính các loại tải trọng phân bố:

**SG (trọng lượng bản thân kết cấu):**
$$SG = 186 \text{ tấn} \times 9.81 \text{ m/s}^2 \times 1.14 = 2,080,112 \text{ N}$$

**SL (tải trọng nâng):**
$$SL = 10 \text{ tấn} \times 9.81 \times 1.15 \times 1.14 = 128,609 \text{ N}$$

> 💡 **Hệ số 1.14 và 1.15 là gì?** Đây là **hệ số tải trọng động** — khi cầu trục hoạt động, va đập, rung động làm tải thực tế lớn hơn tải tĩnh. Nhân thêm hệ số này để thiết kế an toàn hơn.

**SH (tải trọng ngang — do quán tính khi tăng/giảm tốc):**
$$SH = 55,917 \text{ N}$$

**SW (tải trọng gió):**
$$SW = 147,233 \text{ N}$$

> 💡 **Chú ý:** Vì cầu trục hoạt động **trong nhà**, bài báo bỏ qua tải gió (SW)!

---

## 🔬 Phần 4: Hai Trường Hợp Phân Tích (Load Cases)

Bài báo phân tích **2 tình huống tải trọng quan trọng nhất**:

### Trường hợp 1: Xe + Tải Ở Đầu Dầm (Bridgehead)

```
     Dầm ngang
  ↓↓↓↓↓↓↓↓↓↓↓↓
[TROLCAR][============================]
         ↑ Xe + tải nằm ở đây
         (gần điểm tựa)
```

Khi xe ở đầu dầm → **phản lực tại gối tựa** lớn nhất → kiểm tra điểm tựa (gối đỡ).

### Trường hợp 2: Xe + Tải Ở Giữa Dầm (Mid-bridge)

```
     Dầm ngang
  ↓↓↓↓↓↓↓↓↓↓↓↓
[========[TROLLEY]===================]
              ↑ Xe + tải nằm ở đây
              (giữa nhịp)
```

Khi xe ở giữa dầm → **mô-men uốn** lớn nhất → dầm bị võng nhiều nhất → đây là tình huống nguy hiểm nhất cho dầm!

### Và mỗi trường hợp được phân tích **có/không có khung đỡ** (carrier frame):

Tổng cộng 4 phân tích:
1. Xe đầu dầm + Có khung đỡ
2. Xe đầu dầm + Không có khung đỡ
3. Xe giữa dầm + Có khung đỡ
4. Xe giữa dầm + Không có khung đỡ

---

## 📊 Phần 5: Kết Quả Phân Tích

### Thông số vật liệu (Thép ST37)

| Đại lượng | Yêu cầu (tiêu chuẩn) | Kết quả phân tích | Đánh giá |
|----------|---------------------|-------------------|---------|
| **Yield Strength** (giới hạn chảy) | Min. 235–340 MPa | **334 MPa** | ⚠️ Gần giới hạn |
| **Tensile Strength** (giới hạn bền) | 360–510 MPa | **513.39 MPa** | ✅ Trong giới hạn |

### Kết quả cáp thép (Wire Rope)

| Đại lượng | Giới hạn cho phép | Kết quả | Đánh giá |
|----------|------------------|---------|---------|
| Ứng suất tối đa | Max. 333.92 kg/cm² | **329.87 kg/cm²** | ✅ An toàn |

### Vị trí nguy hiểm nhất

**→ Điểm giữa dầm khi xe ở giữa và KHÔNG có khung đỡ** cho ứng suất cao nhất.

---

## 🔑 Giải Thích Các Khái Niệm Mới Trong Bài

### Yield Strength vs Tensile Strength

Hãy tưởng tượng bạn kéo giãn một lò xo thép:

```
Lực tăng dần ↓

Giai đoạn đàn hồi:
└─── Kéo ra → Thả tay → Trở về hình dạng cũ [Dưới Yield Strength]

Giai đoạn chảy dẻo:
└─── Kéo ra → Thả tay → Bị biến dạng vĩnh viễn! [Vượt Yield Strength]

Giai đoạn phá hủy:
└─── Kéo tiếp → ĐỨT! [Vượt Tensile Strength]
```

**Trong thiết kế cầu trục:** Ứng suất thực tế phải **dưới Yield Strength** để kết cấu không bị biến dạng vĩnh viễn.

### Deflection (Độ Võng)

Khi tải đặt lên dầm, dầm bị **cong xuống** một chút — đó là độ võng.

```
Trước khi tải:  ════════════════
Sau khi tải:    ════╗═══╗═══╗═══
                    ↓ võng ↓
```

Độ võng quá lớn → cầu trục không hoạt động chính xác + nguy hiểm.

**Tiêu chuẩn thường dùng:** Độ võng ≤ L/500 đến L/750 (L = chiều dài nhịp)

### Tiêu Chuẩn Thiết Kế

Bài báo dùng tiêu chuẩn **TS EN 13001-3-2 (2014)** — đây là tiêu chuẩn Châu Âu cho thiết kế cầu trục.

Tiêu chuẩn quy định:
- Hệ số tải trọng phải dùng
- Giới hạn ứng suất cho phép
- Phương pháp kiểm tra

---

## 📐 Phần 6: So Sánh Thiết Kế Có/Không Có Khung Đỡ

**Khung đỡ (Carrier Frame)** là kết cấu phụ gắn với trolley, giúp phân bố tải lên dầm đều hơn.

| | Không có khung đỡ | Có khung đỡ |
|--|------------------|-----------| 
| Ứng suất tại tâm | Cao hơn | Thấp hơn |
| Phân bố tải | Tập trung tại một điểm | Phân bổ rộng hơn |
| Độ võng | Lớn hơn | Nhỏ hơn |
| Trọng lượng hệ thống | Nhẹ hơn | Nặng hơn |

**Kết luận của bài báo:** Dù không có khung đỡ, ứng suất vẫn nằm trong giới hạn an toàn → Thiết kế hợp lệ!

---

## 🏁 Kết Luận Bài Báo 3

1. **Tất cả ứng suất đều dưới ngưỡng cho phép** → Kết cấu an toàn có thể sản xuất được
2. Vị trí nguy hiểm nhất là **giữa nhịp, không có khung đỡ**
3. Có thể **tăng độ bền bằng cách tăng quán tính mặt cắt dầm** (dùng thép dày hơn hoặc thêm thép gia cường)
4. Phương pháp kết hợp SolidWorks + ANSYS cho phép kiểm tra nhiều kịch bản tải trọng nhanh chóng

---

## 📋 Tóm Tắt Bài Báo 3

| Khía cạnh | Chi tiết |
|-----------|---------|
| **Loại cầu trục** | Dầm đôi (Double Girder) |
| **Ứng dụng** | Vận chuyển cuộn tôn trong nhà máy thép |
| **Tải trọng** | 2–6 tấn (thiết kế cho 10 tấn) |
| **Công cụ** | SolidWorks (thiết kế 3D) + ANSYS (phân tích FEM) |
| **Tiêu chuẩn** | TS EN 13001-3-2 (Châu Âu) |
| **Kết quả** | Ứng suất < giới hạn → thiết kế hợp lệ |
| **Đóng góp** | Quy trình thiết kế có/không khung đỡ, so sánh định lượng |

---

> 📌 **Tiếp theo:** Đọc [Tổng Hợp & So Sánh 3 Bài](./04_tong_hop_so_sanh.md) để thấy bức tranh toàn cảnh.
