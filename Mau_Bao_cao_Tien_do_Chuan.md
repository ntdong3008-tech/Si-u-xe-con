# MẪU BÁO CÁO TIẾN ĐỘ CHUẨN

> **Mục đích:** Chuẩn hóa cấu trúc và ranh giới nội dung cho các kỳ báo cáo tiến độ (BTL Truyền động điện — Nhóm 8.5-EMG), đảm bảo nhất quán giữa cam kết, kết quả nghiệm thu, xử lý vướng mắc và kế hoạch vòng tiếp theo.

---

## PHẦN 1. NGUYÊN TẮC & RANH GIỚI 5 PHẦN

### 1.1. Quy tắc viết cốt lõi
- **Mục tiêu theo SMART + động từ Bloom:** Mỗi mục tiêu phải gắn với một **sản phẩm đầu ra kiểm chứng được** (*deliverable*). Cấu trúc: `Động từ hành động (Bloom)` + `Đối tượng` + `Tiêu chí định lượng`. Tránh các động từ mơ hồ như *"tìm hiểu", "nghiên cứu", "hoàn thiện", "đồng bộ"*.
- **Khớp 1–1 Mục tiêu ↔ Hiện trạng:** Mỗi mục tiêu ở Mục 1 phải tương ứng trực tiếp với ít nhất 1 dòng ở cột **Kỳ vọng** (Mục 2). Không viết một đằng, báo cáo kết quả một nẻo.
- **Định lượng, cùng thứ nguyên, rõ điều kiện (*condition*):** Không dùng tính từ mơ hồ ở cột Kỳ vọng/Kết quả; mọi thông số phải đi kèm đơn vị, điều kiện chạy/đo và so sánh trên **cùng thứ nguyên**.
- **Kết quả là sản phẩm/chỉ số, không phải hoạt động:** Cột `Kết quả` ghi sản phẩm cụ thể hoặc số đo thu được (không ghi *"đang tiếp tục mô phỏng"* làm kết quả; các chỉ số thuộc cùng 1 lần chạy mô phỏng thì gộp chung thay vì tách gán nhầm sang mục khác).
- **Mọi bảng đều phải có `STT`; bảng xử lý/kế hoạch phải có `Owner` và `Due`.**

### 1.2. Ranh giới nội dung giữa 5 phần
| Mục | Vai trò | Đưa vào | KHÔNG đưa vào |
| :--- | :--- | :--- | :--- |
| **1. Mục tiêu** | Cam kết đầu vào | Mục tiêu lớn (cấp dự án) & Mục tiêu nhỏ (kỳ này) theo SMART + Bloom. | Quá trình thực hiện, lý do chi tiết. |
| **2. Hiện trạng** | Nghiệm thu kết quả | Kỳ vọng định lượng, kết quả đo/sản phẩm thực tế, đánh giá (`Pass` / `Fail` / `Pass condition`), bằng chứng ngắn gọn. | Giải thích nguyên nhân lỗi dài dòng; chi tiết phương pháp IADT hay bảng Test Case. |
| **3. Vướng mắc** | Lỗi kỹ thuật (**NC**) & Đề xuất phạm vi | (a) Mọi mục **`Fail` / `Pass condition`** chảy từ Mục 2 xuống; (b) Nút thắt kỹ thuật hoặc **Đề xuất giả thiết / thay đổi phạm vi** cần phê duyệt. | Biến cố ngoại lai về lịch thi, nhân sự, thay đổi từ bên ngoài. |
| **4. Phát sinh** | Biến cố **ngoài kế hoạch** | Sự kiện ngoại lai mới nảy sinh (bận thi, đổi yêu cầu đề bài, lỗi công cụ...) + lý do thuyết phục & cách điều phối. | Lỗi kỹ thuật do bài làm sai/chưa đạt (đã thuộc Mục 3). |
| **5. Kế hoạch tiếp theo** | Cam kết vòng sau | Toàn bộ hành động từ Mục 3, Mục 4 + các mục chưa `Pass` ở Mục 2 + đầu việc chặng mới viết lại theo SMART + Bloom. | Việc đã `Pass` hoàn toàn; ghi chung chung không có `Owner` / `Due`. |

### 1.3. Lớp công cụ hậu trường *(không đưa vào bảng báo cáo)*
- **IADT (`Inspect` – `Analysis` – `Demo` – `Test`) & Bộ Test Case (`Normal` / `WCA` / `SFC`):** Dùng ở hậu trường để có căn cứ kết luận cột `Đánh giá` (`Pass` / `Fail` / `Pass condition`) tại Mục 2.
- **P-Diagram & 4 mức căn cứ (`Kinh nghiệm` → `Thông lệ` → `Tiêu chuẩn` → `Phân tích`):** Dùng để bảo vệ con số ngưỡng ở cột `Kỳ vọng` khi giảng viên hỏi vặn.
- **Xương cá 4M (`Manpower`, `Method`, `Machines`, `Materials`) / 5 Whys / 8D:** Dùng để truy ra **nguyên nhân gốc** và **3 tầng hành động** (*Ngăn chặn – Khắc phục – Phòng ngừa*) trước khi tóm tắt ngắn gọn vào Mục 3.

---

## PHẦN 2. MẪU TRỐNG SẴN DÙNG (COPY-PASTE)

# BÁO CÁO TIẾN ĐỘ — TUẦN [XX] / CHẶNG [XX]
- **Đề tài:** Thiết kế hệ truyền động cơ cấu xe con cầu trục ($x = 2$)
- **Nhóm / Người báo cáo:** [Nhóm 8.5-EMG / Tên thành viên]
- **Ngày báo cáo:** [DD/MM/YYYY]

### 1. Mục tiêu
- **Mục tiêu lớn (dự án):** [Nêu ngắn gọn sản phẩm cuối cùng cần đạt của đồ án]
- **Mục tiêu kỳ này:**
  - **MT1:** **[Động từ Bloom]** + [Đối tượng] + [Tiêu chí nghiệm thu định lượng & điều kiện].
  - **MT2:** **[Động từ Bloom]** + [Đối tượng] + [Tiêu chí nghiệm thu định lượng & điều kiện].

### 2. Hiện trạng
| STT | Kỳ vọng | Kết quả | Đánh giá | Bằng chứng |
| :-: | :--- | :--- | :-: | :--- |
| 1 | [Ngưỡng định lượng + thứ nguyên + điều kiện (*condition*), khớp MT1] | [Sản phẩm / chỉ số thực tế cùng thứ nguyên] | `Pass` / `Fail` / `Pass condition` | [Tên slide, file, đồ thị] |
| 2 | [Ngưỡng định lượng + thứ nguyên + điều kiện (*condition*), khớp MT2] | [Sản phẩm / chỉ số thực tế cùng thứ nguyên] | `Pass` / `Fail` / `Pass condition` | [Tên slide, file, đồ thị] |

### 3. Vướng mắc *(gồm lỗi kỹ thuật NC & Đề xuất cần phê duyệt)*
| STT | Vấn đề | Ảnh hưởng | Hành động khắc phục | Owner | Due |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | **[Mẫu NC]** [Mô tả ngắn lỗi `Fail` từ Mục 2] — **Nguyên nhân gốc:** [Kết luận sau 4M/5 Whys] | [Tác động tới kỹ thuật, sai số hoặc tiến độ] | - **Ngăn chặn:** [Xử lý tạm thời]<br>- **Khắc phục:** [Sửa dứt điểm nguyên nhân gốc]<br>- **Phòng ngừa:** [Quy tắc/kiểm tra để không lặp lại] | [Tên] | [Ngày] |
| 2 | **[Mẫu Đề xuất]** [Nút thắt] — **Đề xuất giả thiết:** [Nội dung giả thiết/bỏ phạm vi] *(Lý do: [ngắn gọn])* | - **Nếu được duyệt:** [Lợi ích/tác động tích cực]<br>- **Nếu không được duyệt:** [Tác động lịch/khối lượng]<br>- **Rủi ro kỹ thuật:** [Điều gì có thể hỏng nếu bỏ qua] | - **Kiểm soát giả thiết:** [Biện pháp kỹ thuật giữ giả thiết hợp lệ]<br>- **Trạng thái:** **Cần GVHD phê duyệt** | [Tên] | [Ngày] |

### 4. Phát sinh *(biến cố ngoài kế hoạch ban đầu)*
| STT | Vấn đề | Ảnh hưởng | Hành động | Owner | Due |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | [Sự kiện ngoại lai + lý do thuyết phục] | [Tác động nhân lực / lịch trình / phạm vi] | [Phương án ứng phó / điều phối lại] | [Tên] | [Ngày] |

*(Nếu không có biến cố ngoài kế hoạch, thay bằng 1 dòng: "Không có phát sinh trong kỳ báo cáo".)*

### 5. Kế hoạch tiếp theo
| STT | Đầu việc (SMART + sản phẩm đầu ra) | Owner | Due |
| :-: | :--- | :-: | :-: |
| 1 | **[Động từ Bloom]** + [Đối tượng từ Mục 3/4/mục mở] + [Tiêu chí hoàn thành] | [Tên] | [Ngày] |
| 2 | **[Động từ Bloom]** + [Đầu việc chặng tiếp theo] + [Tiêu chí hoàn thành] | [Tên] | [Ngày] |

---

## PHẦN 3. CHECKLIST TỰ KIỂM TRƯỚC KHI NỘP

1. [ ] **Khớp 1–1:** Mọi mục tiêu ở Mục 1 đều có mặt ở cột `Kỳ vọng` (Mục 2) và không dùng động từ mơ hồ.
2. [ ] **Đủ thứ nguyên & điều kiện:** Mọi con số ở `Kỳ vọng` và `Kết quả` đều ghi rõ đơn vị, cùng thứ nguyên, rõ điều kiện chạy (`condition`), không dùng tính từ cảm tính.
3. [ ] **Kết quả sạch:** Cột `Kết quả` chỉ ghi sản phẩm/số đo thực tế (không ghi hoạt động); cột `Đánh giá` chỉ dùng `Pass` / `Fail` / `Pass condition`; cột `Bằng chứng` ghi ngắn gọn.
4. [ ] **Đủ cột quản lý:** Cả 4 bảng (Mục 2–5) đều có `STT`; các bảng Mục 3, 4, 5 đều có đủ `Owner` và `Due`.
5. [ ] **Đúng ranh giới Vướng mắc / Phát sinh:** Mọi `Fail` đều đã chảy xuống Mục 3 kèm nguyên nhân gốc + 3 tầng hành động (*Ngăn chặn / Khắc phục / Phòng ngừa*); mọi Đề xuất đều tách đủ 2 nhánh (*Được duyệt / Không được duyệt*) + rủi ro + kiểm soát giả thiết; Mục 4 chỉ chứa sự kiện ngoài kế hoạch.
6. [ ] **Kế thừa vòng sau:** Mục 5 đã gom hết hành động của Mục 3, Mục 4 và các mục chưa `Pass` để kỳ sau đưa thẳng lên Mục 1.

---

## PHẦN 4. VÍ DỤ THAM KHẢO (MINH HỌA VỚI LOGIC FSM & GIẢ THIẾT LẮC TẢI)

### 1. Mục tiêu
- **MT1:** **Thiết kế** máy trạng thái (FSM) logic hoạt động hệ truyền động xe con và **mô phỏng kiểm chứng** độc lập trên MATLAB/Simulink Stateflow đạt đúng 100% trình tự chuyển trạng thái (khởi động – nhả phanh cơ BE1 – chạy S-curve – dừng kẹp phanh, cấm đảo chiều khi $v \ne 0$, và dừng sự cố khi quá dòng / quá áp DC-link / lỗi cảm biến).
- **MT2:** **Xây dựng** hồ sơ đề xuất giả thiết coi tải gắn cứng (bỏ qua dao động con lắc cáp treo $h = 12\text{ m}$) gồm đủ: lý do, đánh giá tác động–rủi ro theo 2 nhánh (được duyệt / không được duyệt) và biện pháp kiểm soát giả thiết để trình GVHD phê duyệt.

### 2. Hiện trạng
| STT | Kỳ vọng | Kết quả | Đánh giá | Bằng chứng |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Sơ đồ FSM & mô hình Stateflow chạy đúng đủ các trình tự: mở/đóng phanh BE1 theo ngưỡng mô-men & tốc độ ($v = 0\text{ m/s}$ mới kẹp phanh/đảo chiều), chuyển về `Emergency Stop` ngay khi có tín hiệu lỗi *(điều kiện: mô phỏng logic độc lập trên Stateflow, chưa ghép mạch lực PSIM)*. | Đã có sơ đồ FSM (4 trạng thái: `Idle`, `Run`, `Normal Stop`, `Emergency Stop`) và file mô phỏng Stateflow chạy đúng 100% các điều kiện chuyển trạng thái và khóa liên động đã đặt ra. | `Pass` | File `FSM_XeCon.slx`, ảnh sơ đồ trạng thái & đồ thị tín hiệu chuyển trạng thái (Slide `[XX]`) |
| 2 | Hồ sơ đề xuất giả thiết bỏ dao động con lắc ($h = 12\text{ m}$) có đủ 4 nội dung: giả thiết, lý do, tác động–rủi ro (2 nhánh được duyệt / không được duyệt), và biện pháp kiểm soát giả thiết *(điều kiện đóng hoàn toàn: được GVHD phê duyệt)*. | Đã hoàn thiện đủ 4 nội dung đề xuất trong slide báo cáo; **chưa có quyết định phê duyệt của GVHD**. | `Pass condition` | Slide đề xuất giả thiết bỏ lắc tải (Slide `[XX]`) |

### 3. Vướng mắc
| STT | Vấn đề | Ảnh hưởng | Hành động khắc phục | Owner | Due |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | **Đề xuất giả thiết cần phê duyệt:** Với chiều cao nâng $h = 12\text{ m}$, tải treo cáp có dao động con lắc; nhóm đề xuất **giả thiết tải gắn cứng vào xe con** *(lý do: phạm vi môn học tập trung vào thiết kế truyền động, bộ điều khiển RFOC và logic vận hành; mô hình phi tuyến chống lắc vượt quá quỹ thời gian và độ phức tạp yêu cầu cơ bản)*. | - **Nếu được duyệt:** Giữ nguyên mô hình phụ tải quy đổi hiện tại, tập trung hoàn thiện đồng bộ logic FSM + bộ Test Case đúng tiến độ.<br>- **Nếu không được duyệt:** Phải dựng lại mô hình con lắc phi tuyến và thiết kế thêm vòng chống lắc → trễ tiến độ nộp giữa kỳ/cuối kỳ.<br>- **Rủi ro kỹ thuật nếu bỏ qua:** Thực tế tải nặng $12,222\text{ kg}$ sẽ lắc khi tăng/giảm tốc, gây mất an toàn hoặc trật ray nếu không khống chế gia tốc/độ giật. | - **Kiểm soát giả thiết:** Giới hạn quỹ đạo đặt dạng S-curve êm ($a^* = 0.40\text{ m/s}^2 \le 0.5\text{ m/s}^2$, $\rho^* = 1.6\text{ m/s}^3 \le 2\text{ m/s}^3$) và quy định điều kiện vận hành tốc độ thấp ($v_{\max} = 0.12\text{ m/s}$) / có cơ cấu dẫn hướng cơ khí nếu yêu cầu chống lắc cứng.<br>- **Trạng thái:** **Trình GVHD phê duyệt** tại buổi báo cáo tuần này. | Đông | `[Ngày báo cáo]` |

### 4. Phát sinh
| STT | Vấn đề | Ảnh hưởng | Hành động | Owner | Due |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | *(Ví dụ minh họa)* Thành viên phụ trách mô phỏng PSIM bận thi giữa kỳ trong tuần này. | Chưa thể ghép ngay logic FSM mới hoàn thiện sang file PSIM của nhóm (lùi 3 ngày). | Chuyển giao trước bảng logic & file Stateflow chuẩn; điều chỉnh lịch ghép mô hình PSIM sang đầu tuần sau. | `[Tên bạn PSIM]` | `[Ngày X]` |

### 5. Kế hoạch tiếp theo
| STT | Đầu việc (SMART + sản phẩm đầu ra) | Owner | Due |
| :-: | :--- | :-: | :-: |
| 1 | **Chốt** phạm vi mô hình phụ tải theo kết quả phê duyệt của GVHD đối với giả thiết bỏ lắc tải $h = 12\text{ m}$ và **cập nhật** vào tài liệu thông số chung của nhóm. | Đông | `[Ngày X]` |
| 2 | **Tích hợp** logic FSM đã kiểm chứng sang mô hình mạch lực PSIM và **chạy kiểm chứng** khởi động – dừng – đảo chiều đầy tải/không tải không xảy ra lỗi khóa liên động. | Đông & `[Bạn PSIM]` | `[Ngày Y]` |
