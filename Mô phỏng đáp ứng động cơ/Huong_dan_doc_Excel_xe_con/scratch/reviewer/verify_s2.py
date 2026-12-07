def check_txt_page(path, page_num, marker='page'):
    with open(path, encoding='utf-8', errors='ignore') as f:
        txt = f.read()
    key = f"=== {marker} {page_num} ==="
    idx = txt.find(key)
    if idx == -1:
        return f"NOT FOUND: {key} in {path}"
    nxt = txt.find("=== ", idx + len(key))
    return txt[idx:nxt if nxt != -1 else idx+2500]

print("--- SCURVE-SIM full p.5, 6, 7 ---")
for p in [5, 6, 7]:
    print(check_txt_page('data/text/SCURVE-SIM.txt', p))

print("--- QUANG-VEC-EN p.188, 189, 206, 207, 208, 262 ---")
for p in [188, 189, 206, 207, 208, 262]:
    print(f"[QUANG-VEC-EN {p}]")
    # check both PDF page and book page (+18 or similar)
    print(check_txt_page('data/text/Vector Control of Three-Phase AC Machines_874165.txt', p)[:550])

print("--- SHEVCHENKO p.32, 33, 34, 35, 39 ---")
for p in [32, 33, 34, 35, 39]:
    print(f"[SHEVCHENKO {p}]", check_txt_page('data/text/Shevchenko_bakalavr.txt', p)[:500])

print("--- KHANH-CAUTRUC p.18, 19, 47, 48, 49, 50, 51 ---")
for p in [18, 19, 47, 48, 49, 50, 51]:
    print(f"[KHANH {p}]", check_txt_page('data/text/Trang_bi_dien_dien_tu_va_tu_dong_hoa_cau_truc_va_can_truc.txt', p)[:450])

print("--- ABB-ACS880-CRANE p.43, 53, 353, 444 ---")
for p in [43, 53, 353, 444]:
    print(f"[ABB880 {p}]", check_txt_page('data/text/EN_ACS880_crane_ctrl_prg_FW_E_A4.txt', p)[:450])

print("--- SIMOCRANE p.98, CRANE-JP p.1,3, CRANE-RU p.4,7 ---")
print("[SIMOCRANE 98]", check_txt_page('data/text/SIMOCRANE_Basic_Technology_op_instr_0422_en-US.txt', 98)[:400])
print("[CRANE-JP 1]", check_txt_page('data/text/Crane trolley Nhật Bổn.txt', 1)[:400])
print("[CRANE-JP 3]", check_txt_page('data/text/Crane trolley Nhật Bổn.txt', 3)[:400])
print("[CRANE-RU 4]", check_txt_page('data/text/Simulation_of_Crane_Trolley_Motion_Control_to_Redu_Nga.txt', 4)[:400])
