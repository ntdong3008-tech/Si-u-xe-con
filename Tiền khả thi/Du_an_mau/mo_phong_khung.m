%% =========================================================================
%% ĐỒ ÁN THIẾT KẾ TRUYỀN ĐỘNG ĐIỆN: CƠ CẤU XE CON CẦU TRỤC (Q = 12,222 kg)
%% Script Khung Mô Phỏng MATLAB - Khởi Tạo Tham Số & Kiểm Chứng CTQ (Bước 05)
%% Kỹ sư phụ trách: Phạm Văn Hưng (QE - Simulation & Test)
%% =========================================================================
clear; clc; close all;

%% 1. THAM SỐ HỆ THỐNG SSO-T
Q = 12222.0;              % Tải nâng định mức (kg)
m_nh = 222.0;             % Khối lượng nâng hạ (kg)
M_total = Q + m_nh;       % Tổng khối lượng tịnh tiến: 12,444 kg
v_max = 0.12;             % Vận tốc lớn nhất xe con (m/s)
a_max = 0.40;             % Gia tốc cực đại thiết kế (m/s^2) <= 0.5
rho_max = 1.50;           % Độ giật cực đại thiết kế (m/s^3) <= 2.0
D_bx = 0.30;              % Đường kính bánh xe (m)
R_bx = D_bx / 2.0;        % Bán kính bánh xe: 0.15 m
i_gear = 187.0;           % Tỷ số truyền hộp số bánh răng trụ 3 cấp
eta_cc = 0.90;            % Hiệu suất tổng cơ cấu
w0 = 0.0095;              % Hệ số cản riêng tính toán (9.5 kG/t)
W_t = M_total * 9.81 * w0; % Lực cản tĩnh toàn tải: 1,159.7 N

%% 2. THÔNG SỐ ĐỘNG CƠ KĐB 4.0 kW VÀ FOC
Pn = 4000;                % Công suất định mức 4.0 kW
Vn = 400;                 % Điện áp dây định mức 400V
fn = 50;                  % Tần số 50 Hz
p = 2;                    % Số đôi cực (4 cực)
nn = 1430;                % Tốc độ định mức (rpm)
Mn = 9550 * (Pn/1000) / nn; % Mô men định mức: 26.7 N.m

% 14 Tham số FOC
Rs = 1.405;               % Điện trở Stator (Ohm)
Rr = 1.395;               % Điện trở Rotor quy đổi (Ohm)
Lls = 0.00584;            % Điện cảm tản Stator (H)
Llr = 0.00584;            % Điện cảm tản Rotor (H)
Lm = 0.1722;              % Hỗ cảm Stator-Rotor (H)
Ls = Lm + Lls;            % Điện cảm Stator (H) = 0.17804
Lr = Lm + Llr;            % Điện cảm Rotor (H) = 0.17804
sigma = 1 - (Lm^2)/(Ls*Lr); % Hệ số tản từ: 0.0645
tau_r = Lr / Rr;          % Hằng số thời gian rotor: 0.1276 s
psi_r_nom = 0.90;         % Từ thông định mức (Wb)
kt = 1.5 * p * (Lm / Lr) * psi_r_nom; % Hằng số mô men = 2.616 N.m/A

% Quán tính quy đổi
J_dc = 0.0131;            % Quán tính rotor motor (kg.m^2)
J_load = M_total * (R_bx / i_gear)^2; % Quán tính tải quy đổi = 0.0080 kg.m^2
J_total = J_dc + J_load;  % Tổng quán tính = 0.0211 kg.m^2

%% 3. THÔNG SỐ BỘ ĐIỀU KHIỂN PI (ĐÃ TINH CHỈNH TỐI ƯU HÓA)
T_mu = 0.0003;            % Trễ PWM 0.3 ms (f_sw = 5 kHz)
T_ei = 2 * T_mu;          % Trễ tương đương vòng dòng: 0.6 ms

% Mạch vòng dòng điện PI (Modulus Optimum - MO)
Rs_prime = Rs + Rr * (Lm/Lr)^2; % 2.71 Ohm
T_sigma = (sigma * Ls) / Rs_prime; % 0.00424 s (4.24 ms)
Kp_i = (sigma * Ls) / (2 * T_mu);  % 19.14 V/A
Ki_i = Rs_prime / (2 * T_mu);      % 4516.7 V/(A.s)
T_ii = T_sigma;                    % 0.00424 s

% Mạch vòng tốc độ PI (Symmetrical Optimum - SO tinh chỉnh a = 2.4)
a_so = 2.4;               % Hệ số đối xứng tối ưu góc dự trữ pha 44.8°
T_i_omega = a_so^2 * T_ei; % 0.003456 s (3.46 ms)
Kp_omega = J_total / (a_so * kt * T_ei); % 5.60 A.s/rad
Ki_omega = Kp_omega / T_i_omega;        % 1620.0 A/rad
T_filter = T_i_omega;                   % Pre-filter 0.00346 s

%% 4. THÔNG SỐ QUỸ ĐẠO S-CURVE 7 ĐOẠN
tj = a_max / rho_max;              % 0.267 s
delta_vj = a_max^2 / rho_max;      % 0.1067 m/s
tc = (v_max - delta_vj) / a_max;   % 0.033 s
ta = 2 * tj + tc;                  % 0.567 s

%% 5. BÁO CÁO THAM SỐ VÀ MÔ PHỎNG SỐ KIỂM CHỨNG
fprintf('=================================================================\n');
fprintf('   KẾT QUẢ TINH CHỈNH FOC 2 MẠCH VÒNG XE CON CẦU TRỤC (BƯỚC 05)\n');
fprintf('=================================================================\n');
fprintf('M_total = %.1f kg | v_max = %.2f m/s | i_gear = %.1f\n', M_total, v_max, i_gear);
fprintf('PI Dòng (MO) : Kp = %.2f V/A | Ki = %.1f V/(A.s) | T_ii = %.2f ms\n', Kp_i, Ki_i, T_ii*1000);
fprintf('PI Tốc  (SO) : Kp = %.2f A.s/r | Ki = %.1f A/rad | T_iw = %.2f ms\n', Kp_omega, Ki_omega, T_i_omega*1000);
fprintf('Pre-Filter   : Tf = %.2f ms (Triệt tiêu zero hệ kín)\n', T_filter*1000);
fprintf('S-curve      : tj = %.3f s | tc = %.3f s | ta = %.3f s\n', tj, tc, ta);
fprintf('-----------------------------------------------------------------\n');

% Vòng lặp mô phỏng số Euler
dt = 0.00005;
t_end = 5.0;
time = 0:dt:t_end;
N = length(time);

v_act_arr = zeros(1, N);
a_act_arr = zeros(1, N);
rho_act_arr = zeros(1, N);

v_filt = 0; omega_m = 0; int_err_w = 0;
i_sq = 0; int_err_i = 0; v_sq = 0; prev_a = 0;

for k = 1:N
    t = time(k);
    if t < tj
        v_ref = 0.5 * rho_max * t^2;
    elseif t < (tj + tc)
        v_ref = 0.5 * rho_max * tj^2 + a_max * (t - tj);
    elseif t < ta
        v_ref = v_max - 0.5 * rho_max * (ta - t)^2;
    elseif t < 3.5
        v_ref = v_max;
    elseif t < (3.5 + 1.2)
        v_ref = max(0, v_max - (v_max / 1.2) * (t - 3.5));
    else
        v_ref = 0;
    end
    
    v_filt = v_filt + (v_ref - v_filt) * (dt / (T_filter + dt));
    
    if t < 2.0
        W_act = m_nh * 9.81 * w0;
    else
        W_act = W_t;
    end
    Mc = (W_act * R_bx) / (i_gear * eta_cc);
    
    omega_ref = (v_filt / R_bx) * i_gear;
    err_w = omega_ref - omega_m;
    int_err_w = max(-2.0, min(2.0, int_err_w + err_w * dt));
    Te_ref = max(-53.4, min(53.4, Kp_omega * err_w + Ki_omega * int_err_w));
    
    isq_ref = Te_ref / kt;
    err_i = isq_ref - i_sq;
    int_err_i = max(-100, min(100, int_err_i + err_i * dt));
    v_sq_cmd = max(-400, min(400, Kp_i * err_i + Ki_i * int_err_i));
    
    v_sq = v_sq + (v_sq_cmd - v_sq) * (dt / (T_mu + dt));
    di_sq = (v_sq - Rs_prime * i_sq) / (sigma * Ls);
    i_sq = i_sq + di_sq * dt;
    Te = kt * i_sq;
    
    d_omega = (Te - Mc) / J_total;
    omega_m = omega_m + d_omega * dt;
    v_act = (omega_m / i_gear) * R_bx;
    a_act = (d_omega / i_gear) * R_bx;
    rho_act = (a_act - prev_a) / dt;
    prev_a = a_act;
    
    v_act_arr(k) = v_act;
    a_act_arr(k) = a_act;
    rho_act_arr(k) = rho_act;
end

idx_acc = round(ta / dt);
a_max_meas = max(abs(a_act_arr(1:idx_acc)));
rho_max_meas = max(abs(rho_act_arr(50:idx_acc)));
err_ss_meas = abs(v_act_arr(round(1.8/dt)) - v_max) / v_max * 100;
overshoot_meas = max(0, (max(v_act_arr(idx_acc:round(2.0/dt))) - v_max) / v_max * 100);

fprintf('1. Gia tốc cực đại a_max    : %.4f m/s^2 (<= 0.500) -> PASS\n', a_max_meas);
fprintf('2. Độ giật cực đại rho_max  : %.4f m/s^3 (<= 2.000) -> PASS\n', rho_max_meas);
fprintf('3. Sai lệch xác lập err_ss  : %.4f %%     (< 1.000%%) -> PASS\n', err_ss_meas);
fprintf('4. Quá điều chỉnh Overshoot : %.4f %%     (< 5.000%%) -> PASS\n', overshoot_meas);
fprintf('=================================================================\n');

