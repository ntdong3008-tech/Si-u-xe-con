# SRS BASELINE A – BẢNG YÊU CẦU KỸ THUẬT HỆ THỐNG
# Đề tài: Thiết Kế Hệ Truyền Động Cơ Cấu Xe Con Cầu Trục
# Nhóm: 8.5-EMG | Giảng viên: TS. Nguyễn Duy Đỉnh
# Phiên bản: v0.1 (Baseline A) | Ngày: 05/10/2026
# Người soạn (R): Nguyễn Hải Trung (Doc Lead)
# Người phê duyệt (A): Nghiêm Trọng Đông (PM/SE)
# Tham chiếu: PRD v3.0 (Frozen), SOW v1.0

---

## 1. GIỚI THIỆU

### 1.1 Mục đích tài liệu
Tài liệu này chuyển đổi toàn bộ yêu cầu người dùng trong PRD thành các **câu yêu cầu kỹ thuật đo được** (Shall Statements) làm cơ sở cho:
- Thiết kế chi tiết (Tuần 7–9)
- Lập kế hoạch kiểm thử DVP&R (WP6.4)
- Lập ma trận truy xuất RTM (WP6.5)

### 1.2 Nguồn tham chiếu
- `PRD v3.0 (Frozen)` – Bản đóng băng ngày 05/10/2026
- `SOW v1.0` – Phạm vi công việc
- `TCVN 4244:2005` – Tiêu chuẩn thiết bị nâng hạ Việt Nam

### 1.3 Từ viết tắt
| Ký hiệu | Ý nghĩa |
|---------|---------|
| SRS | Software/System Requirements Specification |
| PRD | Product Requirements Document |
| CTQ | Critical to Quality |
| VFD | Variable Frequency Drive (Biến tần) |
| FOC | Field Oriented Control (Điều khiển tựa từ thông) |
| KĐB | Động cơ không đồng bộ xoay chiều 3 pha |
| E-stop | Emergency Stop (Dừng khẩn cấp) |

---

## 2. BẢNG SHALL STATEMENTS – YÊU CẦU KỸ THUẬT

### 2.1 Yêu cầu Chức năng (Functional Requirements)

| SRS-ID | Hạng mục | Shall Statement (Câu yêu cầu đo được) | Nguồn PRD | Ưu tiên |
|--------|----------|---------------------------------------|-----------|---------|
| **SRS-F01** | Di chuyển cơ bản | Hệ thống **phải** cho phép xe con di chuyển theo **2 chiều** (Tiến và Lùi) trên đường ray dầm chính. | PRD Mục III | Phải có |
| **SRS-F02** | Vận tốc tối đa | Hệ thống **phải** di chuyển xe con với vận tốc tối đa **v_max = 0.12 m/s** (= 7.2 m/phút). | PRD Mục II | Phải có |
| **SRS-F03** | Gia tốc | Hệ thống **phải** giới hạn gia tốc trong toàn bộ quá trình chuyển trạng thái sao cho **a ≤ 0.5 m/s²**. | PRD Mục II, IV | Phải có |
| **SRS-F04** | Độ giật | Hệ thống **phải** giới hạn độ giật (tốc độ thay đổi gia tốc) sao cho **ρ ≤ 2 m/s³** trong toàn bộ quá trình vận hành. | PRD Mục II, IV | Phải có |
| **SRS-F05** | Khởi động mượt | Hệ thống **phải** khởi động từ trạng thái đứng yên lên v_max theo quỹ đạo tốc độ có kiểm soát gia tốc và độ giật (không giật cục). | PRD Kịch bản 1 | Phải có |
| **SRS-F06** | Hãm dừng mượt | Hệ thống **phải** hãm dừng từ v_max về 0 theo quỹ đạo tốc độ có kiểm soát gia tốc và độ giật, không gây va đập cơ khí. | PRD Kịch bản 3 | Phải có |
| **SRS-F07** | Dừng khẩn cấp | Hệ thống **phải** dừng tất cả chuyển động và giữ phanh trong vòng **≤ 2 giây** khi nhận lệnh E-stop. | PRD Mục 4.6 | Phải có |
| **SRS-F08** | Giới hạn hành trình | Hệ thống **phải** dừng chuyển động về phía giới hạn khi Limit Switch tương ứng được kích hoạt, và không cho phép tiếp tục di chuyển theo hướng đó. | PRD Mục 4.5 | Phải có |

### 2.2 Yêu cầu Tải trọng & Nguồn cấp (Load & Power Requirements)

| SRS-ID | Hạng mục | Shall Statement | Nguồn PRD | Ưu tiên |
|--------|----------|-----------------|-----------|---------|
| **SRS-L01** | Tải trọng định mức | Hệ thống **phải** vận hành đầy đủ chức năng khi mang tải trọng định mức **12,222 kg** (tải trọng nâng) cộng với **222 kg** (khối lượng cơ cấu nâng hạ). | PRD Mục II | Phải có |
| **SRS-L02** | Nguồn điện | Hệ thống **phải** sử dụng nguồn điện lưới **3 pha – 380V / 50Hz**. | SOW Mục II | Phải có |
| **SRS-L03** | Chế độ không tải | Hệ thống **phải** vận hành bình thường ở chế độ không tải (0 kg), vẫn đảm bảo giới hạn gia tốc và độ giật. | PRD Mục IV | Phải có |

### 2.3 Yêu cầu An toàn & Bảo vệ (Safety & Protection Requirements)

| SRS-ID | Hạng mục | Shall Statement | Nguồn PRD | Ưu tiên |
|--------|----------|-----------------|-----------|---------|
| **SRS-S01** | Bảo vệ quá dòng | Hệ thống **phải** phát hiện và ngắt nguồn khi dòng điện động cơ vượt quá **150% dòng định mức (I_đm)**. | PRD Mục III | Phải có |
| **SRS-S02** | Bảo vệ quá áp DC Bus | Hệ thống **phải** kích hoạt Braking Chopper khi điện áp DC Bus vượt ngưỡng cho phép của biến tần (thường ≥ 800V DC với lưới 380V). | SOW Mục 3 | Phải có |
| **SRS-S03** | Không chạy khi lỗi | Hệ thống **phải** không cho phép khởi động hoặc tiếp tục vận hành khi đang có cảnh báo lỗi nghiêm trọng (Fault). | PRD Mục III | Phải có |
| **SRS-S04** | Phanh an toàn | Hệ thống **phải** giữ phanh cơ khí ở trạng thái kẹp (fail-safe) khi mất nguồn điện, và chỉ mở phanh khi biến tần đã sẵn sàng sinh mô-men. | SOW Mục 3.3 | Phải có |

### 2.4 Yêu cầu Hiệu năng Điều khiển (Control Performance Requirements)

| SRS-ID | Hạng mục | Shall Statement | Nguồn PRD | Ưu tiên |
|--------|----------|-----------------|-----------|---------|
| **SRS-P01** | Bám tốc độ | Hệ thống **phải** đạt sai lệch tốc độ xác lập **≤ 5%** so với tốc độ đặt trong chế độ chạy đều mang tải định mức. | PRD Mục IV | Phải có |
| **SRS-P02** | Độ quá điều chỉnh | Hệ thống **phải** có độ quá điều chỉnh tốc độ **≤ 10%** trong quá trình tăng tốc lên v_max. | PRD Mục IV | Nên có |
| **SRS-P03** | Mô-men ở tốc độ thấp | Hệ thống **phải** duy trì mô-men đủ để kéo tải định mức (12,444 kg) ngay khi khởi động từ 0 Hz (tốc độ bằng 0). | Case Study KPI 2024 | Phải có |

### 2.5 Yêu cầu Môi trường & Cơ khí (Environment Requirements)

| SRS-ID | Hạng mục | Shall Statement | Nguồn | Ưu tiên |
|--------|----------|-----------------|-------|---------|
| **SRS-E01** | Nhiệt độ | Hệ thống **phải** hoạt động bình thường trong môi trường nhiệt độ từ **0°C đến 45°C**. | SOW Mục II | Phải có |
| **SRS-E02** | Độ ẩm | Hệ thống **phải** hoạt động bình thường trong môi trường độ ẩm **≤ 85%** (không đọng sương). | SOW Mục II | Phải có |
| **SRS-E03** | Cấp bảo vệ | Tủ điện chứa biến tần **phải** có cấp bảo vệ **IP54** trở lên để chống bụi công nghiệp và tia nước. | SOW Mục II | Phải có |
| **SRS-E04** | Tiêu chuẩn | Toàn bộ tính toán và lựa chọn thiết bị **phải** tuân thủ **TCVN 4244:2005** (Thiết bị nâng – Thiết kế, chế tạo và kiểm tra kỹ thuật). | SOW Mục 5 | Phải có |

### 2.6 Tính năng KHÔNG thuộc phạm vi đồ án (Explicitly Out-of-Scope)

Các tính năng sau đây được **ghi nhận rõ ràng là KHÔNG thực hiện** trong đồ án này:

| STT | Tính năng | Lý do loại trừ |
|-----|-----------|----------------|
| 1 | Chống lắc tải chủ động vòng kín (Camera / Fuzzy Logic) | Quá phức tạp, nằm ngoài cấu trúc môn học; nhóm đã đọc IEEE 2024 và SM2693 |
| 2 | Phát hiện vật cản | Nằm ngoài phạm vi môn học |
| 3 | Cảnh báo xe lùi (buzzer/đèn) | Tính năng HMI/ngoại vi, không phải hệ truyền động |
| 4 | Giám sát IoT / SCADA | Tính năng mở rộng nâng cao |
| 5 | Điều khiển cơ cấu nâng hạ | Là cơ cấu độc lập, không thiết kế trong đồ án này |
| 6 | Tính toán kết cấu cơ khí (dầm, bánh xe, ổ bi) | Không thuộc môn Truyền động điện |

---

## 3. TRẠNG THÁI CÁC YÊU CẦU

| Tổng số SRS | Loại "Phải có" | Loại "Nên có" | Trạng thái |
|-------------|----------------|----------------|-----------|
| 18 yêu cầu | 17 | 1 | ✅ Baseline A – Chờ phê duyệt |

---

## 4. LỊCH SỬ PHIÊN BẢN

| Phiên bản | Ngày | Thay đổi | Người thực hiện |
|-----------|------|----------|-----------------|
| v0.1 (Baseline A) | 05/10/2026 | Tạo mới – Chuyển đổi từ PRD v3.0 | Nguyễn Hải Trung |

> **Hướng dẫn sử dụng tài liệu:**
> - File này là đầu vào cho **WP6.4** (DVP&R: mỗi SRS-ID sẽ có ít nhất 1 Test-ID)
> - File này là đầu vào cho **WP6.5** (RTM: nối PRD-ID ↔ SRS-ID ↔ Test-ID)
> - Sau khi Đông phê duyệt (ký A), tài liệu này được đóng băng (Frozen) — không chỉnh sửa nội dung, chỉ tạo phiên bản mới nếu cần thay đổi.
