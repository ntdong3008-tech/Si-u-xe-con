# HƯỚNG DẪN CẦM TAY CHỈ VIỆC: SỬA LỖI MÔ PHỎNG PSIM 2026 & CHẠY 3 KỊCH BẢN KIỂM CHỨNG

> **Phạm vi áp dụng:**
> - Thư mục mô phỏng: `D:\Circuit design\PSIM\TKTDD\` (`main - Induction Motor Drive.psimsch`, `parameters-main.txt`, `block - Slip Calculation.psimsch`)
> - File tham số chuẩn đã soạn sẵn: [`parameters-main-chuan.txt`](file:///D:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/Truy%E1%BB%81n%20%C4%91%E1%BB%99ng%20%C4%91i%E1%BB%87n/Project/M%C3%B4%20ph%E1%BB%8Fng%20%C4%91%C3%A1p%20%E1%BB%A9ng%20%C4%91%E1%BB%99ng%20c%C6%A1/parameters-main-chuan.txt)
> - Đối tượng thiết bị: Động cơ **SEW DRN71M4** ($0.37\text{ kW}, 400\text{ V}, 50\text{ Hz}, 1415\text{ rpm}$), biến tần **ABB ACS380-04xS-01A8-4**, hộp số **SEW R87** ($i = 155.34, \eta = 0.90$), phanh **SEW BE1** ($5\text{ N}\cdot\text{m}$), xe con $M_\Sigma = 14,244\text{ kg}$ (đầy tải) / $m_0 = 2,022\text{ kg}$ (không tải).

---

## PHẦN 1: DANH MỤC 5 LỖI TRONG FILE PSIM HIỆN TẠI & CÁCH SỬA TỪNG BƯỚC

Qua giải mã trực tiếp file `main - Induction Motor Drive.psimsch` và `parameters-main.txt`, hệ thống mô phỏng hiện tại có **5 lỗi kỹ thuật** sau:

| STT | Vị trí trong PSIM / File tham số | Mô tả lỗi hiện tại | Hậu quả khi chạy |
| :---: | :--- | :--- | :--- |
| **1** | C-block `SSCB4` (`Tdc`) | Gán cứng `Mc = Fc * k_qd / eta = +1.87403 N·m`, **không có hàm dấu `sign(Wm)`** và không xử lý vùng đứng yên quanh $\omega_m = 0$. | Tại $t = 0$, khi từ thông rotor chưa kịp lên ($T_e < 1.874\text{ N}\cdot\text{m}$), tải hành xử như **tải thế năng chủ động**, kéo ngược động cơ về vận tốc âm ($\omega_m < 0$). |
| **2** | C-block `SSCB4` + khối `IM1` | `IM1` đã gán `J = 0.00262`, nhưng `SSCB4` lại cộng thêm `J_B * a / k_qd` vào `MLOAD2.Tc`. | **Nhân đôi quán tính rotor** ($2 \times J_B = 0.00524\text{ kg}\cdot\text{m}^2$) trong phương trình chuyển động. |
| **3** | Khối `MLOAD2` & C-block `SSCB3` | `MLOAD2` để `Moment of Inertia = 0`, thay vào đó dùng `SSCB3` lọc LPF (`TAU_V = 10 ms`, `TAU_A = 5 ms`) + đạo hàm số tính $M_{dg}$ nhét vào `MLOAD2.Tc`. | Gây trễ pha vòng cơ học, dễ nhiễu số khi đạo hàm tại lúc chuyển trạng thái thay vì để PSIM tự tích phân quán tính chuẩn. |
| **4** | `parameters-main.txt` dòng 22 & 102 | Dòng 22 đã tính đúng `J_load = 0.010607` (theo $J_{\text{load}} = \delta M_\Sigma k_{qd}^2$) nhưng **không gán vào `MLOAD2`**; dòng 102 tính `K_w` chỉ dùng `J = 0.00262` (chỉ có rotor, thiếu `J_load`). | Hệ số khuếch đại PI tốc độ `K_w` bị nhỏ hơn thực tế **5.05 lần** ($1.389$ thay vì $7.0124$), khiến vòng tốc độ đáp ứng chậm hoặc tụt tốc sâu khi có tải. |
| **5** | `parameters-main.txt` + nguồn đặt `C8`/`VGNL1` + thiếu probe | Thiếu biến `Vtri` (khối PWM `S10/S14/S15` tham chiếu); hai nguồn `C8` và `VGNL1` đấu chung vào nút `Wm_ref`; đường dẫn `FILE4` trỏ về `D:\PSIM_projects\...`; chưa gắn đầu đo `VP` tại nhãn `Id_sim`, `Iq_sim`, `Wm_sim`. | Có thể báo lỗi thiếu tham số/thiếu file khi chạy, xung đột lệnh tốc độ `VGNL1` với `C8`, và không tìm thấy `Id_sim, Iq_sim` trong Simview. |

---

### Bước 1.1 — Sửa file `parameters-main.txt`

**Cách làm nhanh nhất:** Mở file [`parameters-main-chuan.txt`](file:///D:/T%C3%A0i%20li%E1%BB%87u%20h%E1%BB%8Dc%20t%E1%BA%ADp/Truy%E1%BB%81n%20%C4%91%E1%BB%99ng%20%C4%91i%E1%BB%87n/Project/M%C3%B4%20ph%E1%BB%8Fng%20%C4%91%C3%A1p%20%E1%BB%A9ng%20%C4%91%E1%BB%99ng%20c%C6%A1/parameters-main-chuan.txt), bấm `Ctrl+A` → `Ctrl+C`, rồi mở `D:\Circuit design\PSIM\TKTDD\parameters-main.txt` bấm `Ctrl+A` → `Ctrl+V` → `Ctrl+S`.

**Chi tiết các dòng đã sửa so với file cũ (để kiểm tra/giải trình):**
1. **Thêm `Vtri = 1`** ngay dưới `Vdc = 600` (dòng 16 cũ) để các khối PWM không báo lỗi biến chưa định nghĩa.
2. **Giữ đúng công thức `J_load` theo Excel (`Phu_tai` dòng 21–22, KHÔNG chia $\eta$) và bổ sung `J_total`, `Mc_static`:**
   - Theo bảo toàn động năng quy đổi về trục động cơ (đồng bộ 100% với sheet `Phu_tai` trong `00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx`), mô-men quán tính tải là $J_{\text{load}} = \delta \cdot M \cdot k_{qd}^2$ (chỉ có mô-men cản tĩnh $M_c = F_c k_{qd}/\eta$ mới chia $\eta = 0.90$). Như vậy dòng 22 `J_load = 0.010607` trong `parameters-main.txt` cũ **đã tính đúng**; ta viết lại dạng biểu thức tham số để tự đổi theo `Q`:
   ```text
   k_qd = d / (2.0 * i)                         // = 8.046865e-4 m/rad
   J_load = delta * M_total * k_qd * k_qd       // Đầy tải = 0.010607 kg*m^2 | Không tải = 0.001506 kg*m^2
   J_total = J + J_load                         // Tổng quán tính = 0.013228 kg*m^2 (Không tải = 0.004126)
   Fc_static = M_total * g * w0                 // 2096.005 N (đầy tải) | 297.537 N (không tải)
   Mc_static = Fc_static * k_qd / eta           // 1.87403 N*m (đầy tải) | 0.26603 N*m (không tải)
   ```
3. **Sửa dòng 102 (`K_w`) dùng `J_total = J + J_load` thay cho `J`:**
   - **Bộ mặc định (Đa thức chuẩn bậc 2, $\xi = 0.7, T_{0\omega} = 5 n_i T_{\text{PWM}} = 1.25\text{ ms}$):**
     - $K_w = \frac{2 \xi J_{\text{total}}}{K_T T_{0\omega}} = \mathbf{7.0124\text{ A/(rad/s)}}$ (đầy tải, với $J_\Sigma = 0.0132275\text{ kg}\cdot\text{m}^2$) | $\mathbf{2.187\text{ A/(rad/s)}}$ (không tải, với $J_{\Sigma,0} = 0.0041258\text{ kg}\cdot\text{m}^2$)
     - $T_w = 2 \xi T_{0\omega} = \mathbf{0.00175\text{ s}}$ ($1.75\text{ ms}$)
   - **Bộ tùy chọn 2B (Tối ưu đối xứng — Symmetrical Optimum theo `Bài 2.2.pdf`, $\tau_{\Sigma\omega} = 1.25\text{ ms}$):**
     - $K_{p\omega} = \frac{J_{\text{total}}}{2 K_T \tau_{\Sigma\omega}} = \mathbf{2.505\text{ A/(rad/s)}}$ (đầy tải) | $\mathbf{0.781\text{ A/(rad/s)}}$ (không tải), $T_{i\omega} = 4 \tau_{\Sigma\omega} = \mathbf{0.0050\text{ s}}$ ($5\text{ ms}$). *(Đặt sẵn dạng comment `//` trong file chuẩn).*
4. **Giải thích 2 bộ thông số mạch vòng dòng điện (`K_d, T_d`):**
   - Trong `parameters-main.txt`, với $R_e = 32.0680\,\Omega$, $\sigma L_s = 0.140736\text{ H}$ (xấp xỉ $0.14597\text{ H}$), ta có $T_d = \frac{\sigma L_s}{R_e} = \mathbf{0.004389\text{ s}}$ (hoặc $0.004552\text{ s}$).
   - **Bộ 1A (Mặc định — Theo băng thông $n_i = 5$, đầu ra PI là điện áp $V_{d,q}^*$ đưa vào `SVPWM_copy` có chuẩn hóa theo `Vdc`):**
     $$K_d = \frac{\sigma L_s}{n_i T_{\text{PWM}}} = \mathbf{562.94\text{ V/A}} \quad (\text{nếu } L_e = 0.14597\text{ H thì } 583.89\text{ V/A})$$
     *(Nếu đầu ra PI là chỉ số điều chế $m \in [-1, +1]$ không chia `Vdc` ở ngoài, phải chia cho $V_{dc} = 600\text{ V} \Rightarrow K_{d,\text{mod}} = \mathbf{0.938\text{ A}^{-1}}$).*
   - **Bộ 1B (Theo điều kiện chống bão hòa trang 8 vở ghi 12/11: $u_{P,\max} = 0.5 U_M$, $U_M = V_{dc}/\sqrt{3} = 346.4\text{ V}$, $E_{\max} = I_{s,\max} = 1.874\text{ A}$):**
     $$K_d = \frac{0.5 \times 346.4}{1.874} = \mathbf{92.44\text{ V/A}} \quad (\text{hoặc } K_{d,\text{mod}} = \frac{0.5}{1.874} = \mathbf{0.267\text{ A}^{-1}})$$
     *(Dùng Bộ 1B nếu muốn kiểm chứng đáp ứng dòng êm tuyệt đối không bao giờ chạm bão hòa áp).*

---

### Bước 1.2 — Sửa khối tải cơ khí `MLOAD2`, `SSCB3`, `SSCB4` trong `main - Induction Motor Drive.psimsch`

Mở file `main - Induction Motor Drive.psimsch` trong **PSIM 2026** và thực hiện 3 thao tác sau:

1. **Điền biến `J_load` (đã tính sẵn trong `parameters-main.txt`) trực tiếp vào khối `MLOAD2`:**
   - Double-click vào khối **`MLOAD2`** (khối Mechanical Load bên phải động cơ `IM1`).
   - Giữ nguyên: `Tc = 0`, `K1 = 0`, `K2 = 0`, `K3 = 0` (`Tc` sẽ được `SSCB4` cập nhật động theo thời gian thực qua `SetRunTimeValue`).
   - Tại ô **`Moment of Inertia`**, xóa số `0` và nhập chữ: **`J_load`** *(tự nhận `0.010607 kg*m^2` khi đầy tải $Q = 12222$ hoặc `0.001506 kg*m^2` khi không tải $Q = 0$)*.
   - Kiểm tra khối động cơ **`IM1`**: đảm bảo `Moment of Inertia` vẫn là `J` (`= 0.00262`, tổng quán tính trục sẽ tự động bằng $J + J_{\text{load}} = \mathbf{0.013228\text{ kg}\cdot\text{m}^2}$) và **`Torque Flag = 1`** (để Simview xuất được biến mô-men điện từ `Tem_IM1` của động cơ).

2. **Đấu lại dây đầu vào `x1` của khối C-block `SSCB4` (cực kỳ quan trọng):**
   - Hiện tại trên sơ đồ (vùng phía dưới góc trái), dây đi vào chân trái `x1` của `SSCB4` đang lấy từ đầu ra `a_xe` của khối `SSCB3`.
   - **Thao tác:** Click chọn dây nối giữa `a_xe` (đầu ra `y1` của `SSCB3`) và chân vào `x1` của `SSCB4` → nhấn `Delete` để cắt bỏ.
   - Nối chân vào `x1` của `SSCB4` trực tiếp vào nhãn **`Wm`** (tốc độ góc cơ học của trục động cơ tính bằng **rad/s**, ngay phía trước `P51`!).
   - *(Lưu ý: vẫn giữ nguyên nhánh `Wm` → `P51` (`d/(i*2)`) → `v_xe` → `SSCB3` → `a_xe`, `do_giat` để dùng làm đầu đo gia tốc và độ giật xem trên Simview, chỉ không đưa `a_xe` vào `SSCB4` nữa).*

3. **Thay toàn bộ code trong C-block `SSCB4`:**
   - Double-click vào khối **`SSCB4`** → mở trình soạn thảo C code → xóa toàn bộ code cũ và dán đoạn code sau vào:

```c
// =====================================================================
// SSCB4: TÍNH MÔ-MEN CẢN TĨNH TÁC DỤNG LÊN TRỤC ĐỘNG CƠ (MLOAD2.Tc)
// Đã loại bỏ tính trùng J_B và M_dg (vì J_load đã đặt trong MLOAD2)
// Đầu vào x1: Tốc độ góc cơ học trục động cơ Wm [rad/s] (từ sau P46)
// =====================================================================
int nStatus = -1;

double d     = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "d", &nStatus);
double i     = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "i", &nStatus);
double Q     = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "Q", &nStatus);
double m_nh  = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "m_nh", &nStatus);
double m_xc  = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "m_xc", &nStatus);
double g     = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "g", &nStatus);
double w0    = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "w0", &nStatus);
double eta   = GetPsimValue(reserved_ThreadIndex, reserved_AppPtr, "", "eta", &nStatus);

double k_qd    = d / (2.0 * i);
double M_total = Q + m_nh + m_xc;
double Fc      = M_total * g * w0;
double Mc_mag  = Fc * k_qd / eta;   // Đầy tải = 1.87403 N.m | Không tải = 0.26603 N.m

double Wm  = x1;                    // Tốc độ góc trục động cơ [rad/s]
double eps = 0.05;                  // Vùng tuyến tính quanh 0 [rad/s] chống chattering

double Tdc;

// ---------------------------------------------------------------------
// CHỌN CHẾ ĐỘ TẢI (CHỈ BỎ COMMENT ĐÚNG 1 TRONG 2 KHỐI DƯỚI ĐÂY):
// ---------------------------------------------------------------------

// [CHẾ ĐỘ B - MẶC ĐỊNH] TẢI PHẢN KHÁNG MA SÁT LĂN CHUẨN (Tc = Mc * sign(Wm)):
if (Wm > eps) {
    Tdc = Mc_mag;
} else if (Wm < -eps) {
    Tdc = -Mc_mag;
} else {
    Tdc = Mc_mag * (Wm / eps);      // Bám tuyến tính qua 0, triệt tiêu quay ngược
}

// [CHẾ ĐỘ A - ĐỐI CHỨNG THẾ NĂNG] TẢI HẰNG SỐ KHÔNG PHỤ THUỘC DẤU TỐC ĐỘ:
// (Dùng cho Kịch bản 2A-1 & 2A-2 để chụp ảnh kiểm chứng hiện tượng quay ngược)
// Tdc = Mc_mag;

// ---------------------------------------------------------------------
y1 = Tdc;

SetRunTimeValue(
    reserved_ThreadIndex,
    reserved_AppPtr,
    "MLOAD2",
    "Tc",
    Tdc,
    &nStatus
);
```

---

### Bước 1.3 — Đồng bộ Parameter File, PWM, Đường dẫn, Đầu đo Simview & Pre-fluxing

1. **Cập nhật đường dẫn file `FILE4` và subcircuit `S2`:**
   - Double-click vào khối **`FILE4`** (góc trên bên trái, `Parameter File`): đổi `File Name` thành đường dẫn thực tế trên máy bạn, ví dụ `D:\Circuit design\PSIM\TKTDD\parameters-main.txt`.
   - Kiểm tra khối **`S2`** (`SVPWM_copy.psimsch` nằm giữa `UDELAY4/5` và `Q1..Q6`): nếu mở mạch thấy báo thiếu file con, hãy trỏ lại đúng file `SVPWM_copy.psimsch` hoặc nối `DQO1` vào khối `Space Vector PWM` (`S13`) sẵn có bên cạnh (`x=790..1140`).
   - **Kiểm tra chuẩn hóa PWM (`1/Vdc`):** Khối `S2` (`SVPWM_copy`) nhận trực tiếp `V_al`, `V_be`, `Vdc` làm 3 đầu vào → tức là bản thân khối `SVPWM_copy` **đã tự chia cho `Vdc` ở bên trong**. Do đó đầu ra của `SUMP10`, `SUMP11` (sau PI dòng điện) chính là điện áp đặt $V_d^*, V_q^*$ tính bằng **Volt** $\Rightarrow$ dùng **`K_d = 562.94`** (Bộ 1A) hoặc **`K_d = 92.44`** (Bộ 1B). *(Nếu bạn tự thay `S2` bằng khối SVPWM chuẩn nhận đầu vào chỉ số điều chế $m \in [-1, +1]$ thì bắt buộc phải chèn thêm khối `Proportional` giá trị `1/Vdc` trước `DQO1` theo đúng nguyên lý chuẩn hóa đầu ra PI trên lớp).*

2. **Bổ sung khâu bù nhiễu xen kênh (tùy chọn chuẩn hóa theo sơ đồ RFOC):**
   - Hiện tại `main - Induction Motor Drive.psimsch` nối thẳng đầu ra `SUMP10` ($V_d^*$) và `SUMP11` ($V_q^*$) vào `DQO1` (chưa có bù xen kênh).
   - Ở tốc độ xe con rất thấp ($v_{\max} = 0.12\text{ m/s} \Rightarrow \omega_e \approx 300\text{ rad/s}$) và $I_q$ nhỏ ($\le 1.5\text{ A}$), sai lệch do chưa bù xen kênh được khâu tích phân PI dập tắt, **nhưng để khớp 100% sơ đồ khối RFOC**, bạn có thể giữ nguyên khi chạy kiểm chứng cơ bản, hoặc bổ sung thêm phép trừ $\omega_e L_e I_q$ vào kênh $d$ và cộng $\omega_e (L_e I_d + \frac{L_m^2}{L_r} I_d)$ vào kênh $q$ sau `SUMP10`/`SUMP11`.

3. **Xử lý xung đột nguồn đặt tốc độ `C8` vs `VGNL1` & Cài đặt nạp từ thông trước (Pre-fluxing `0..0.2 s`):**
   - Trên sơ đồ hiện tại (tọa độ `(-990, 230)` đến `(-860, 230)`), cả khối nguồn hằng **`C8`** (`v_xe_ref = 0.12`) và khối nguồn tuyến tính từng đoạn **`VGNL1`** (`0, 0.11, 0.11` tại `0, 0.2, 0.6 s`) đang **nối chung vào cùng một dây** đi vào `P53 (2*i/d)`!
   - **Thao tác bắt buộc:** **Xóa hoặc cắt dây khỏi khối `C8`**, chỉ giữ lại khối **`VGNL1`** (đầu dưới nối `Ground`, đầu trên nối vào `P53`) để điều khiển linh hoạt quỹ đạo tốc độ theo thời gian:
     - Giai đoạn **`0.0 s → 0.2 s` (Pre-fluxing — giữ phanh cơ `SEW BE1`):** Đặt giá trị `VGNL1 = 0`. Động cơ vẫn nhận dòng từ hóa $I_d^* = 0.8411\text{ A}$ từ `C4 = Ids` ngay tại $t = 0$. Với $T_r = 0.0565\text{ s}$, sau $0.2\text{ s} \approx 3.54 T_r$, từ thông rotor $\Psi_r$ đạt $1 - e^{-3.54} = \mathbf{97.1\%}$ định mức!
     - Từ **`t = 0.2 s` trở đi (Nhả phanh BE1 & Tăng tốc):** `VGNL1` bắt đầu tăng tốc theo dạng bậc thang hoặc dốc/S-curve lên `0.12 m/s`.

4. **Gắn thêm đầu đo Voltage Probe (`VP`) để không bị thiếu biến trong Simview:**
   - Hiện tại các tín hiệu `Id_sim`, `Iq_sim`, `Wm_sim` mới chỉ có **Label** (nhãn dây), chưa có biểu tượng **Voltage Probe (`VP`)** gắn vào dây!
   - **Thao tác:** Lấy linh kiện `Voltage Probe (VP)` trên thanh công cụ PSIM, gắn và đặt tên đúng: **`Id_sim`**, **`Iq_sim`**, **`Wm_sim`** (hoặc dùng luôn `n_dc` / `v_xe` đã có sẵn `VP`). Kiểm tra chắc chắn khối `IM1` có `Torque Flag = 1` để Simview xuất ra mô-men điện từ (thường tên là `Tem_IM1` hoặc `Te`).

---

## PHẦN 2: HƯỚNG DẪN CHẠY 3 KỊCH BẢN KIỂM CHỨNG TRÊN `main - Induction Motor Drive.psimsch` & LẤY ẢNH SIMVIEW

> **Mẹo chụp ảnh Simview đẹp để dán vào PowerPoint nền trắng:**
> Trong cửa sổ Simview, vào `Options` → `Settings` → đổi màu nền đồ thị sang **White**, tăng độ dày nét vẽ (`Line Width = 2`), dùng `View` → `Measure` (con trỏ `X1, X2`) đo giá trị chính xác trước khi chụp màn hình (`Win + Shift + S`) hoặc `Edit` → `Copy to Clipboard`.

---

### Kịch bản 1 — Kiểm chứng đáp ứng mạch vòng dòng điện PI ($I_{sd}, I_{sq}$) trên mạch chính

Mục tiêu: Kiểm chứng khâu thiết kế PI dòng điện theo phương pháp khử cực ($T_{id} = T_{iq} = T_e = 0.004389\text{ s}$ hay $0.004552\text{ s}$) trên chính mô hình động cơ **SEW DRN71M4** của nhóm trong `main - Induction Motor Drive.psimsch` (có thể chạy đối chiếu giữa Bộ 1A băng thông $K_d = 562.94\text{ V/A}$ và Bộ 1B chống bão hòa $K_d = 92.44\text{ V/A}$).

- **(a) Cài đặt `Simulation Control` (`.TIME`):** `Time Step = 5E-06` (hoặc `1E-06`), `Total Time = 0.5`, `Print Step = 1`.
- **(b) Sửa thông số:**
  - Dùng `parameters-main.txt` chuẩn (Chế độ đầy tải `Q = 12222`, `SSCB4` Chế độ B).
  - Trong `VGNL1`: đặt bước nhảy tốc độ tại $t = 0.2\text{ s}$ (`Times = 0, 0.2, 0.201, 0.5`, `Values = 0, 0, 0.12, 0.12`) để quan sát tách bạch đáp ứng $I_d$ lúc nạp từ thông ($t = 0$) và đáp ứng $I_q$ khi phát sinh mô-men ($t = 0.2\text{ s}$).
- **(c) Tên các biến cần add vào Simview:**
  - *Cửa sổ 1 (Kênh từ thông $d$):* `Idref`, `Id_sim`.
  - *Cửa sổ 2 (Kênh mô-men $q$):* `Iqref`, `Iq_sim`.
- **(d) Các con số cần dùng con trỏ `Measure` kiểm chứng lại:**
  - Kênh $d$: Độ bám xác lập $I_d \to \mathbf{0.841\text{ A}}$ trong $t < 5\text{ ms}$ (Bộ 1A đạt $t_{\text{xl}} \approx 1\text{--}2\text{ ms}$, Bộ 1B đạt $t_{\text{xl}} \approx 5\text{ ms}$), độ quá điều chỉnh $\sigma\% \approx \mathbf{0\%}$ nhờ khử cực đúng.
  - Kênh $q$: $I_q$ bám sát `Iqref` ngay khi bước nhảy tốc độ xuất hiện tại $t = 0.2\text{ s}$, không dao động tự kích.
- **(e) Slide chèn ảnh:** Slide 37 — **"Thiết kế bộ điều khiển PI mạch vòng dòng điện ($R_{id}, R_{iq}$)"** trong `Siêu xe con.pptx`.

---

### Kịch bản 2 — Kiểm chứng phương trình tải ("Tải thế năng quay ngược lúc đầu" vs "Tải phản kháng xe con")

#### Kịch bản 2A-1 — Mô phỏng hiện tượng "Quay ngược một chút lúc đầu" (Tải hằng số tại $t = 0$, không Pre-fluxing)
- **(a) `Simulation Control`:** `Time Step = 5E-06`, `Total Time = 0.8`.
- **(b) Sửa thông số & code:**
  - Trong `parameters-main.txt`: giữ `Q = 12222`.
  - Trong **`SSCB4`**: comment khối Chế độ B (`if (Wm > eps)...`), **bỏ comment dòng Chế độ A**: `Tdc = Mc_mag;` (`+1.87403 N·m` hằng số).
  - Trong **`VGNL1`**: phát lệnh tốc độ **ngay tại $t = 0$** (`Times = 0, 0.001, 0.8`, `Values = 0, 0.12, 0.12`).
- **(c) Tên biến add vào Simview:**
  - *Cửa sổ 1:* `v_xe_ref`, `v_xe` (hoặc `Wm_ref`, `Wm_sim`).
  - *Cửa sổ 2:* `Tem_IM1` (mô-men động cơ), `Tdc` (mô-men tải $= +1.874\text{ N}\cdot\text{m}$).
  - *Cửa sổ 3:* `Id_sim`, `Iq_sim`.
- **(d) Số liệu cần đo (`Measure`):**
  - Zoom vào khoảng **`t = 0 .. 0.15 s`**: đo **vận tốc âm cực đại** $\omega_{m,\min} < 0$ (hoặc $v_{\text{xe},\min} < 0$) và thời điểm giao qua $0$ (khoảng $t \approx 0.04\text{--}0.08\text{ s}$ khi $\Psi_r$ nạp đủ và $T_e$ vượt $1.874\text{ N}\cdot\text{m}$).

#### Kịch bản 2A-2 — Giải pháp chống quay ngược trên tải hằng số: Nạp từ thông trước (Pre-fluxing `0.2 s`)
- **(a) `Simulation Control`:** `Time Step = 5E-06`, `Total Time = 0.8`.
- **(b) Sửa thông số & code:**
  - **Vẫn giữ Chế độ A** trong `SSCB4` (`Tdc = Mc_mag;` — tải hằng số) hoặc bổ sung logic giữ phanh ở $t < 0.2\text{ s}$.
  - Trong **`VGNL1`**: giữ lệnh tốc độ bằng `0` trong `0..0.2 s`, tăng lên `0.12` sau `0.2 s` (`Times = 0, 0.2, 0.201, 0.8`, `Values = 0, 0, 0.12, 0.12`).
  - *(Lưu ý kỹ thuật khi kiểm chứng tải thế năng thuần: trong `0..0.2 s`, khi phanh cơ `BE1` đang đóng giữ trục, `Tdc = 0` do phanh cân bằng tải; tại $t = 0.2\text{ s}$ mới mở phanh thì $\Psi_r$ đã đạt $97.1\%$ nên $T_e$ lên tức thì $\Rightarrow$ **triệt tiêu đoạn quay ngược**).*
- **(c) Tên biến add vào Simview:** `v_xe_ref`, `v_xe`, `Tem_IM1`, `Tdc`, `Id_sim`, `Iq_sim`.
- **(d) Số liệu cần đo:** Xác nhận $v_{\text{xe},\min} \ge 0$ (hoặc sụt tốc gần như bằng $0$) so với Kịch bản 2A-1.
- **(e) Slide chèn ảnh:** Dán ảnh so sánh 2A-1 và 2A-2 vào khung chờ bên phải của Slide 34 — **"Kiểm chứng tải (Phần 1): Tải thế năng & Quay ngược lúc khởi động"** trong `Siêu xe con.pptx`.

#### Kịch bản 2B — Mô hình tải phản kháng ma sát lăn chuẩn của xe con ($T_c = 1.874 \cdot \text{sign}(\omega_m)$)
- **(a) `Simulation Control`:** `Time Step = 5E-06`, `Total Time = 1.0`.
- **(b) Sửa thông số & code:**
  - Trong **`SSCB4`**: **bỏ comment Chế độ B (Mặc định)** với `if (Wm > eps) ...` và **comment lại** dòng `Tdc = Mc_mag;`.
  - Trong **`VGNL1`**: đặt `Times = 0, 0.2, 0.201, 1.0`, `Values = 0, 0, 0.12, 0.12` (hoặc thử luôn phát lệnh tại $t = 0$ để thấy ngay cả khi chưa nạp từ thông, tải phản kháng cũng **không bao giờ tự kéo xe quay ngược!**).
- **(c) Tên biến add vào Simview:**
  - *Cửa sổ 1:* `v_xe_ref`, `v_xe` (hoặc `Wm_ref`, `Wm_sim`).
  - *Cửa sổ 2:* `Tem_IM1`, `Tdc`.
- **(d) Số liệu cần đo (`Measure`):**
  - Xác nhận tại $t \in [0, 0.2\text{ s}]$: `v_xe = 0 m/s`, `Tdc = 0 N·m` (**tuyệt đối không âm**); khi tăng tốc, `Tdc` tiến tới đúng $+1.874\text{ N}\cdot\text{m}$ khi $\omega_m > 0.05\text{ rad/s}$.
- **(e) Slide chèn ảnh:** Dán vào khung chờ bên phải của Slide 35 — **"Kiểm chứng tải (Phần 2): Tải phản kháng & Quán tính"** trong `Siêu xe con.pptx`.

---

### Kịch bản 3 — Đáp ứng toàn hệ truyền động RFOC theo quỹ đạo S-curve (Đầy tải & Không tải)

#### Chuẩn bị tín hiệu đặt S-curve trên `VGNL1` (cho đoạn tăng tốc – chạy đều – giảm tốc dừng)
Theo thiết kế của nhóm ($a^* = 0.10\text{ m/s}^2$, $\rho^* = 0.40\text{ m/s}^3$, $v_{\max} = 0.12\text{ m/s}$):
- Thời gian giật $t_j = a^*/\rho^* = 0.25\text{ s}$, thời gian tăng tốc tổng $t_{\text{acc}} = \frac{v_{\max}}{a^*} + t_j = 1.20 + 0.25 = \mathbf{1.45\text{ s}}$.
- Để mô phỏng gọn trong PSIM ($5\text{ s}$ tổng thời gian chạy), cài đặt chuỗi thời gian trên **`VGNL1`** như bảng sau (gồm: Pre-fluxing `0..0.2 s` → Tăng tốc S-curve 7 điểm `0.2..1.65 s` → Chạy đều `1.65..3.0 s` → Giảm tốc S-curve `3.0..4.45 s` → Dừng `4.45..5.0 s`):

| Thời gian `t` [s] | 0.00 | 0.20 | 0.45 | 1.40 | 1.65 | 3.00 | 3.25 | 4.20 | 4.45 | 5.00 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Vận tốc `v_xe_ref` [m/s]** | **0** | **0** | **0.0125** | **0.1075** | **0.12** | **0.12** | **0.1075** | **0.0125** | **0** | **0** |

*(Copy 2 chuỗi sau dán trực tiếp vào `VGNL1`:
`Times T1..Tn` = `0, 0.2, 0.45, 1.4, 1.65, 3.0, 3.25, 4.2, 4.45, 5.0`
`Values V1..Vn` = `0, 0, 0.0125, 0.1075, 0.12, 0.12, 0.1075, 0.0125, 0, 0`)*

#### Kịch bản 3A — Chế độ ĐẦY TẢI ($M_\Sigma = 14,244\text{ kg}, J_\Sigma = 0.0132\text{ kg}\cdot\text{m}^2, M_c = 1.874\text{ N}\cdot\text{m}$)
- **(a) `Simulation Control`:** `Time Step = 5E-06` (hoặc `1E-05` nếu muốn chạy nhanh hơn trên PSIM 2026), `Total Time = 5.0`, `Print Step = 10` (để file `.smv` nhẹ, vẽ mượt).
- **(b) Sửa thông số:**
  - Trong `parameters-main.txt`: bật **`Q = 12222`** (comment `Q = 0`). Khi đó `J_load = 0.010607`, `J_total = 0.013228`, `K_w = 7.0124`, `T_w = 0.00175` tự động cập nhật.
  - Trong `SSCB4`: để **Chế độ B** (tải phản kháng `sign(Wm)`).
- **(c) Tên biến add vào từng cửa sổ Simview (nên chụp 3 cửa sổ xếp dọc):**
  - *Cửa sổ 1 (Tốc độ):* `v_xe_ref`, `v_xe` (hoặc `Wm_ref`, `Wm_sim`).
  - *Cửa sổ 2 (Mô-men):* `Tem_IM1`, `Tdc`.
  - *Cửa sổ 3 (Dòng điện d-q & pha):* `Idref`, `Id_sim`, `Iqref`, `Iq_sim` (và cửa sổ phụ cho dòng 3 pha `Isa`, `Isb`, `Isc`).
- **(d) Các chỉ tiêu cần dùng con trỏ `Measure` đọc và ghi vào bảng slide:**
  1. Tốc độ xác lập ở đoạn `1.65..3.0 s`: $v_{\text{xl}} \approx \mathbf{0.120\text{ m/s}}$ ($\omega_m \approx \mathbf{149.13\text{ rad/s}}$), sai lệch tĩnh $< \mathbf{0.5\%}$ (đạt yêu cầu $\pm 5\%$).
  2. Độ quá điều chỉnh tốc độ: $\sigma\% \le \mathbf{2\%}$ (gần như bằng 0 nhờ S-curve).
  3. Mô-men động cơ đỉnh lúc tăng tốc: $T_{e,\max} \approx \mathbf{3.66\text{ N}\cdot\text{m}}$ (nhỏ hơn nhiều so với $M_K = 7.0\text{ N}\cdot\text{m}$), mô-men chạy đều $T_{e,\text{xl}} \approx \mathbf{1.874\text{ N}\cdot\text{m}}$.
  4. Dòng đỉnh lúc tăng tốc: biên độ đỉnh pha $I_{\text{peak}} = \sqrt{I_d^2 + I_q^2} \approx \mathbf{1.93\text{ A}}$ (tương ứng $I_{\text{rms}} \approx \mathbf{1.36\text{ A}} < 1.5 I_{Hd} = 1.80\text{ A}$ của biến tần ABB ACS380).
- **(e) Slide chèn ảnh:** Slide 40 — **"Kết quả mô phỏng hệ thống kín RFOC — Chế độ Đầy tải"** trong `Siêu xe con.pptx`.

#### Kịch bản 3B — Chế độ KHÔNG TẢI ($m_0 = 2,022\text{ kg}, J_{\Sigma,0} = 0.0041\text{ kg}\cdot\text{m}^2, M_c = 0.266\text{ N}\cdot\text{m}$)
- **(a) `Simulation Control`:** Giữ nguyên `Time Step = 5E-06` (hoặc `1E-05`), `Total Time = 5.0`, `Print Step = 10`.
- **(b) Sửa thông số:**
  - Trong `parameters-main.txt`: comment `// Q = 12222` và **bỏ comment `Q = 0`**! Khi đó PSIM tự tính lại `J_load = 0.001506`, `J_total = 0.004126`, `K_w = 2.187` (hoặc vẫn giữ `K_w = 7.0124` của bộ chỉnh định cố định theo đầy tải để chứng minh tính bền vững/robustness của bộ điều khiển — khuyến nghị chạy thử với `K_w` đầy tải trước; nếu không dao động thì càng có điểm cộng về tính bền vững!).
- **(c) Tên biến add vào Simview:** Giống hệt Kịch bản 3A (`v_xe_ref, v_xe`; `Tem_IM1, Tdc`; `Idref, Id_sim, Iqref, Iq_sim`, `Isa`).
- **(d) Số liệu cần đo (`Measure`):**
  1. Tốc độ bám đều `0.120 m/s`, không vọt lố.
  2. Mô-men chạy đều giảm xuống đúng $T_{e,\text{xl}} \approx \mathbf{0.266\text{ N}\cdot\text{m}}$, mô-men đỉnh tăng tốc $\approx \mathbf{0.80\text{ N}\cdot\text{m}}$.
  3. Chú ý đoạn giảm tốc `3.0..4.45 s`: khi không tải, lực cản nhỏ nên mô-men hãm giảm xuống âm nhẹ ($M_{h,0} \approx \mathbf{-0.267\text{ N}\cdot\text{m}}$) — hoàn toàn khớp với giá trị tính ở sheet `Phu_tai` & `Thiet_bi` trong Excel!
- **(e) Slide chèn ảnh:** Slide 41 — **"Kết quả mô phỏng hệ thống kín RFOC — Chế độ Không tải & Tổng kết nghiệm thu"** trong `Siêu xe con.pptx`.
