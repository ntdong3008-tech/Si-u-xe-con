# 📄 Bài Báo 1: Điều Khiển Tối Ưu Cầu Trục (Nhật Bản, 1979)

> **Tên gốc:** "トロリーの最大速度に注目したクレーンの最適運転法"  
> **Tên tiếng Anh:** "Optimal Control of the Crane System Using the Maximum Speed of the Trolley"  
> **Tác giả:** Tsutomu MITA & Takashi KANAI — Đại học Chiba, Nhật Bản  
> **Năm:** 1979  

---

## 🎯 Vấn Đề Bài Báo Giải Quyết

### Tình huống thực tế

Bạn là kỹ sư vận hành cầu trục ở cảng biển. Xe trolley cần chạy từ điểm A đến điểm B cách nhau 50 mét, bên dưới là hàng treo bằng dây cáp dài 3 mét.

**Bạn muốn 2 điều cùng một lúc:**
1. ⏱️ **Nhanh nhất có thể** — hàng hóa đang chờ, thời gian là tiền bạc
2. 🎯 **Không bị đung đưa** — khi đến điểm B, tải phải đứng yên ngay để móc xuống

**Vấn đề:** Hai yêu cầu này **mâu thuẫn nhau**!
- Nếu chạy thật nhanh và phanh đột ngột → tải sẽ đung đưa dữ dội
- Nếu chạy chậm và cẩn thận → mất nhiều thời gian

→ **Câu hỏi của bài báo:** *Làm thế nào để đi từ A đến B nhanh nhất CÓ THỂ trong khi tải không đung đưa ở điểm B?*

---

## 🔍 Hiểu Rõ Hơn: Tại Sao Tải Đung Đưa?

### Hiện tượng con lắc

Hãy nghĩ đến **con lắc đồng hồ**. Khi con lắc đang đứng yên, bạn đẩy điểm treo sang ngang → đầu con lắc sẽ dao động qua lại.

Trong cầu trục:
- **Điểm treo** = Xe trolley (di chuyển theo chiều ngang)
- **Con lắc** = Dây cáp + tải trọng

Khi trolley tăng tốc hoặc giảm tốc → tải bị "kéo" theo quán tính → dao động!

### Công thức con lắc

Góc dao động θ (theta) của tải tuân theo phương trình:

$$\ddot{\theta} + \frac{g}{l}\theta = \frac{\ddot{X}}{l}$$

**Đọc hiểu phương trình này:**
- $\theta$ = góc dao động của dây cáp (độ hoặc radian)
- $\ddot{\theta}$ = gia tốc góc (tải đang thay đổi dao động nhanh thế nào)
- $g/l$ = tần số dao động tự nhiên (con lắc ngắn thì dao động nhanh hơn)
- $\ddot{X}/l$ = gia tốc xe tác động lên tải (đây là "thủ phạm" gây ra đung đưa)

**Ý nghĩa:** Khi xe tăng tốc ($\ddot{X} > 0$), nó "kéo" điểm treo về phía trước, còn tải bị tụt lại sau → dây nghiêng → dao động.

---

## 💡 Ý Tưởng Giải Pháp Của Bài Báo

### Chia hành trình thành 3 giai đoạn

Thay vì chạy tùy tiện, tác giả chia hành trình thành **3 giai đoạn rõ ràng**:

```
Tốc độ
   ↑
Xm-┤   ___________________
   │  /                   \
   │ /                     \
   │/                       \
   └─────────────────────────→ Thời gian
   |← Tăng tốc →|← Tốc độ đều →|← Giảm tốc →|
   (Accelerating) (Constant speed) (Decelerating)
```

| Giai đoạn | Mô tả | Mục tiêu |
|-----------|-------|---------|
| **Tăng tốc** | Từ đứng yên → tốc độ tối đa Xm | Thời gian **ngắn nhất** + tải **không đung đưa** khi kết thúc giai đoạn |
| **Tốc độ đều** | Chạy ở tốc độ tối đa Xm | Tải **không đung đưa** trong lúc chạy |
| **Giảm tốc** | Từ tốc độ tối đa → đứng hẳn | Thời gian **ngắn nhất** + tải **không đung đưa** khi dừng |

**Tại sao chia 3 giai đoạn lại hay?**
- Giai đoạn tốc độ đều: xe không gia tốc → không tạo thêm đung đưa → tải yên bình!
- Chỉ cần giải quyết bài toán ở giai đoạn tăng tốc và giảm tốc

---

## 🧮 Toán Học Đằng Sau (Giải Thích Đơn Giản)

### Bài toán điều khiển tối ưu

**Mục tiêu:** Tìm cách điều khiển gia tốc xe $u_\alpha(t)$ sao cho:
- Thời gian di chuyển $t_f$ là **tối thiểu**
- Xe đạt tốc độ $X_m$ (tối đa) khi kết thúc giai đoạn tăng tốc
- Tải **không đung đưa** (θ = 0) khi kết thúc giai đoạn tăng tốc
- Giới hạn gia tốc: $|u_\alpha| \leq \alpha_m$ (xe không thể tăng tốc vô hạn)

### Kết quả: Điều Khiển Bang-Bang

Thay vì điều khiển liên tục mượt mà, kết quả tối ưu là điều khiển **Bang-Bang** (bật/tắt):

```
Gia tốc
+αm ─┤▓▓▓│   │▓▓▓│   │▓▓▓│
     │   │   │   │   │   │
   0-┼───┼───┼───┼───┼───┼───→ Thời gian
     │   │░░░│   │░░░│   │
-αm ─┤   │░░░│   │░░░│   │
```

**Điều này có nghĩa là:** Gia tốc chỉ có 2 giá trị: **+αm** (tăng tốc hết mức) hoặc **-αm** (phanh hết mức). Không có trạng thái "giữa".

Nghe có vẻ thô, nhưng **toán học chứng minh đây là cách tối ưu nhất!**

### Điểm chuyển đổi (Switching Time)

Câu hỏi còn lại: **Chuyển từ +αm sang -αm lúc nào?**

Đây là điều bài báo giải quyết. Tác giả tìm ra công thức và vẽ thành **bảng tra**:

**Tham số Km:**
$$K_m = \frac{X_m \cdot \omega}{\alpha_m} = \frac{X_m \sqrt{g/l}}{\alpha_m}$$

Trong đó:
- $X_m$ = tốc độ tối đa của xe
- $\alpha_m$ = gia tốc tối đa cho phép
- $l$ = chiều dài dây cáp
- $g$ = gia tốc trọng lực

**Ý nghĩa của Km:** Km là tỷ số giữa "quán tính chuyển động xe" và "khả năng kiểm soát dao động". Km càng lớn → cần nhiều lần chuyển đổi ± hơn.

### Ví dụ số cụ thể trong bài báo

Bài báo lấy ví dụ với cầu trục cảng biển:
- $X_m = 15$ m/s (tốc độ tối đa)
- $\alpha_m = 3$ m/s² (gia tốc tối đa)
- $l = 3$ m (chiều dài dây cáp)

Tính: $K_m = 15 \times \sqrt{9.81/3} / 3 = 15 \times 1.808 / 3 = 9$

→ Tra bảng (Fig. 6 trong bài báo): Cần chuyển tốc ở thời điểm **1.09, 1.32, 4.56, 4.79 giây**, và giai đoạn tăng tốc kết thúc sau **5.88 giây**.

---

## 🔬 Thí Nghiệm Xác Nhận

### Mô hình thực nghiệm

Tác giả xây dựng mô hình thu nhỏ:
- Trolley thực tế, dây dài 1m
- Tải 2.1 kg
- Khoảng cách 2-2.5 m
- Điều khiển bằng máy tính 12-bit (Toshiba TLCS-12A)

### Kết quả

Thí nghiệm chạy với Km = 5.0 và Km = 9.0:
- Cả hai trường hợp, tải **không đung đưa** sau khi dừng
- Dao động còn lại: **nhỏ hơn ±0.2°** (cực kỳ tốt!)
- Chứng minh phương pháp hoạt động trong thực tế

---

## 📋 Tóm Tắt Bài Báo 1

| Khía cạnh | Chi tiết |
|-----------|---------|
| **Vấn đề** | Tải dao động khi cầu trục di chuyển, khó dừng chính xác |
| **Giải pháp** | Chia 3 giai đoạn + điều khiển Bang-Bang tối ưu |
| **Đóng góp mới** | Bảng tra thời gian chuyển tốc tối ưu (dựa vào Km) |
| **Ưu điểm** | Thời gian ngắn nhất + không còn dao động khi dừng |
| **Hạn chế** | Chỉ hoạt động tốt khi không có nhiễu bên ngoài (gió, va chạm) |
| **Ứng dụng** | Cầu trục cảng biển, kho hàng, nhà máy công nghiệp |

---

## 🔑 Thuật Ngữ Quan Trọng Trong Bài

| Thuật ngữ | Tiếng Nhật | Nghĩa |
|-----------|-----------|-------|
| Trolley | トロリー | Xe con chạy trên dầm ngang |
| Swing | 振れ (fure) | Sự dao động của tải |
| Bang-bang control | バン・バン制御 | Điều khiển bật/tắt (chỉ 2 giá trị) |
| Minimum time | 最短時間 | Thời gian ngắn nhất |
| Switching time | 切換え時刻 | Thời điểm chuyển từ + sang - |
| Rope | ロープ | Dây cáp treo tải |

---

> 📌 **Tiếp theo:** Đọc [Bài 2 — Indonesia](./02_bai2_indonesia.md) về thiết kế các bộ phận cơ khí cụ thể.
