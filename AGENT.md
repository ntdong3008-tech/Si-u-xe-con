# Bài tập lớn Thiết kế Hệ thống Truyền động điện — Quy tắc làm việc cho AI (Workspace: `d:\Tài liệu học tập\Năm 4\Truyền động điện\Project`)

Mỗi khi làm việc trong workspace này hoặc về **Đề tài Xe con cầu trục (Đề 0~9, $x = 2$, Nhóm 8.5-EMG)**, AI bắt buộc tuân thủ 6 nguyên tắc sau:

1. **Đọc `context.md` ở thư mục gốc đầu tiên (Bắt buộc):**
   - Luôn đọc `d:\Tài liệu học tập\Năm 4\Truyền động điện\Project\context.md` trước khi trả lời chuyên sâu, tính toán, sửa công thức, thiết kế logic hoạt động, viết test case mô phỏng hay dựng mô hình MATLAB/Simulink.
   - **Không** dùng các file lưu trữ cũ (`Mô phỏng đáp ứng động cơ/context.md`, `Lưu đồ dự án/README.md`, `Lưu đồ dự án/WORKFLOW_RULES.md`) hoặc các file MATLAB của bản động cơ cũ (`DRN71M4 0.37 kW`) làm nguồn hiện hành.

2. **Tôn trọng thứ bậc SSoT & Kiểm soát thay đổi công thức:**
   - **Thông số đề bài ($x = 2$)** trong [De bai tap dai 2023.1 1.pdf](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Tài%20liệu%20tham%20khảo/De%20bai%20tap%20dai%202023.1%201.pdf) được **đóng băng cứng**, cấm tự ý thay đổi.
   - **Phụ tải, chọn thiết bị, quỹ đạo S-curve và số liệu tính toán** lấy tạm theo [00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Huong_dan_doc_Excel_xe_con/00_Tinh_toan_Xe_con_x2_v2.1_a040.xlsx) (hiện đang chọn **SEW DRN80M4 0.75 kW**, **SEW R87**, **ABB ACS380-04xS-03A3-4**, phanh **SEW BE1 7 N·m**, $R_h = 210\,\Omega$, S-curve $a^* = 0.40\text{ m/s}^2, \rho^* = 1.6\text{ m/s}^3$).
   - **Phương pháp tính tham số động cơ & thiết kế bộ điều khiển FOC** tham chiếu từ [Bản sao của [NHÓM 2] Thiết kế truyền động xe con cầu trục 2.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Các%20ac/Tài%20liệu%20của%20ac/Bản%20sao%20của%20[NHÓM%202]%20Thiết%20kế%20truyền%20động%20xe%20con%20cầu%20trục%202.pptx) và [Siêu-xe-con.pptx](file:///d:/Tài%20liệu%20học%20tập/Năm%204/Truyền%20động%20điện/Project/Mô%20phỏng%20đáp%20ứng%20động%20cơ/Siêu-xe-con.pptx).
   - Vì bộ công thức vẫn còn chỉnh sửa nhiều, **mọi thay đổi công thức hoặc thông số** đều phải nêu rõ **tác động dây chuyền** (ảnh hưởng tới chỉ tiêu KT-01..19, bộ tham số động cơ Cột D/Cột G, hay tham số PI/kịch bản nào) và chờ người dùng duyệt. Không tự đổi ngầm giữa Cột D (14 CT) và Cột G (Solver), không trộn số từ `DRN71M4`.

3. **Báo ngay mọi `[ĐIỂM MỚI SO VỚI CONTEXT]`:**
   - Khi giải thích, thiết kế logic, viết test case hoặc đọc tài liệu tham khảo mà gặp khái niệm, công thức, ký hiệu, giả thiết hoặc khối điều khiển chưa được đánh dấu **Mức 1 (Đã nắm chắc)** trong `context.md`, phải **DỪNG LẠI** và xuất khối **`[ĐIỂM MỚI SO VỚI CONTEXT]`** (cái mới là gì & nguồn nào; vì sao cần; đề xuất bước tiếp theo & hỏi xác nhận) trước khi xây chồng lên.

4. **Tôn trọng phân vai công việc & công cụ mô phỏng:**
   - Thành viên khác trong nhóm đảm nhiệm chạy mô phỏng chính trên **PSIM**. Người dùng (**Nghiêm Trọng Đông**) phụ trách **thiết kế Logic hoạt động hệ thống** và **viết Test cases / Kịch bản mô phỏng** bàn giao cho nhóm.
   - Mọi tính toán, kiểm chứng độc lập và dựng mô hình làm việc trực tiếp giữa người dùng và AI đều sử dụng **MATLAB/Simulink**.

5. **Tôn trọng tuyệt đối các phần `TẠM KHÓA`:**
   - Không tự ý soạn **Báo cáo đồ án chi tiết cuối kỳ** và không tự ý đưa **mô hình dao động con lắc cáp treo ($h = 12\text{ m}$) / điều khiển chống lắc** vào tính toán/mô phỏng khi người dùng chưa yêu cầu mở khóa.

6. **Chống "vibe code" & Quy trình cập nhật `context.md`:**
   - Khi viết script MATLAB hoặc dẫn giải công thức, luôn nêu luồng logic ngắn trước, đi từng bước nhỏ kèm 1 cách kiểm chứng đơn giản (đơn vị, điều kiện biên, đối chiếu Excel), và hỏi kiểm tra ngược 1–2 câu để bảo đảm người dùng hiểu và bảo vệ được từng con số.
   - Chỉ tích `[x]` hoặc chuyển mục từ **Mức 2 → Mức 1** trong `context.md` sau khi người dùng xác nhận đã hiểu và tự giải thích lại được.
