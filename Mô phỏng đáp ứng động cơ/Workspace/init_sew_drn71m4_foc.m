%% KHOI TAO THAM SO HE TRUYEN DONG XE CON CAU TRUC (x = 2) - SEW DRN71M4 (COT D)
clear; clc;
% 1. Tham so co khi xe con (x = 2)
g = 9.81; w0 = 0.015; eta = 0.90; delta = 1.15;
D_bx = 0.25; i_gb = 155.34; J_B = 0.00262; eps_w = 0.05;
k_qd = D_bx / (2 * i_gb);           
% 8.046865e-4 [m/rad]
M_full = 14244; M_empty = 2022;     
% Khoi luong day tai / khong tai [kg]
Mc0_full  = (M_full * g * w0 * k_qd) / eta;   % 1.87403 [N.m]
Mc0_empty = (M_empty * g * w0 * k_qd) / eta;  % 0.26603 [N.m]
J_tot_full  = J_B + delta * M_full * k_qd^2;  % 0.013227 [kg.m^2]
J_tot_empty = J_B + delta * M_empty * k_qd^2; % 0.004126 [kg.m^2]
% Chon che do mo phong (1 = Day tai, 0 = Khong tai)
Q_mode = 1;
if Q_mode == 1, Mc0 = Mc0_full; J_tot = J_tot_full;
else,           
Mc0 = Mc0_empty; J_tot = J_tot_empty; end
% 2. Tham so dong co SEW DRN71M4 (Cot D - 14 CT goc, dong bo file .slx)
Pn = 370; Vn = 400; fn = 50; p = 2;
Rs = 13.236731; Rr = 12.830006; Lls = 0.119784; Llr = 0.087953; Lm = 0.916159;
Ls = Lls + Lm; Lr = Llr + Lm; Tr = Lr / Rr;
sigma = 1 - Lm^2 / (Ls * Lr); Le = sigma * Ls;
Re = Rs + Rr * (Lm / Lr)^2; Td = Le / Re;
% 3. Diem lam viec & Gioi han bien tan ABB ACS380
isd_ref = 0.841114; psi_rd_ref = Lm * isd_ref;
KT = 1.5 * p * (Lm^2 / Lr) * isd_ref;   % 2.1093 [N.m/A]
Is_max = 1.873766; isq_max = sqrt(Is_max^2 - isd_ref^2); % 1.6744 [A]
Vdc = 600; UM = Vdc / sqrt(3); f_sw = 20000; T_pwm = 1 / f_sw;
% 4. Bo dieu khien dong dien (Chon PA1A hoac PA1B)
Ti_i = Td;
Kp_i_1A = Le / (5 * T_pwm);  Ki_i_1A = Kp_i_1A / Ti_i;  % 800.13 / 95670.2 (5*T_pwm)
Kp_i_1B = 0.5 * UM / Is_max; Ki_i_1B = Kp_i_1B / Ti_i;  % 92.44  / 11052.5 (Chong bao hoa)
% 5. Bo dieu khien toc do (Huong 1: Da thuc bac 2 vs Huong 2: Toi uu doi xung SO)
tau_sw = 0.00125; % 1.25 ms
% Huong 1 (xi = 0.7)
xi = 0.7; Ti_w_H1 = 2 * xi * tau_sw;
Kp_w_H1 = (2 * xi * J_tot) / (KT * tau_sw); Ki_w_H1 = Kp_w_H1 / Ti_w_H1;
% Huong 2 (SO: a = 2, a^2 = 4, Pre-filter Tf = 4*tau_sw = 0.005 s)
Ti_w_H2 = 4 * tau_sw; Tf_w = Ti_w_H2;
Kp_w_H2 = J_tot / (2 * KT * tau_sw); Ki_w_H2 = Kp_w_H2 / Ti_w_H2;
fprintf('Khoi tao xong! J_tot=%.6f, Mc0=%.4f | H1: Kp_w=%.4f | H2(SO): Kp_w=%.4f\n', ...
J_tot, Mc0, Kp_w_H1, Kp_w_H2);