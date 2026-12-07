import os, re

tdir = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\text'
files = [
    'Vector Control of Three-Phase AC Machines_874165.txt',
    'Trang_bi_dien_dien_tu_va_tu_dong_hoa_cau_truc_va_can_truc.txt',
    'trang-bi-dien-may-cong-nghiep_le-minh-ha_tbd-may-cn - [cuuduongthancong.com].txt',
    'Giáo trình trang bị điện tích hợp.txt',
    'EN_ACS880_crane_ctrl_prg_FW_E_A4.txt',
    'SIMOCRANE_Basic_Technology_op_instr_0422_en-US.txt',
    'Shevchenko_bakalavr.txt',
    'Cầu trục_Indo.txt',
    'Simulation_of_Crane_Trolley_Motion_Control_to_Redu_Nga.txt',
]

keywords = {
    'Vector Control of Three-Phase AC Machines_874165.txt': [
        r'equivalent circuit', r'nameplate', r'parameter identification', r'parameter estimation', r'no-load', r'locked.rotor', r'leakage factor', r'breakdown torque'
    ],
    'Trang_bi_dien_dien_tu_va_tu_dong_hoa_cau_truc_va_can_truc.txt': [
        r'cơ cấu di chuyển', r'xe con', r'lực cản', r'S3', r'đẳng trị', r'phanh', r'hộp giảm tốc', r'biến tần', r'điện trở hãm', r'bám'
    ],
    'trang-bi-dien-may-cong-nghiep_le-minh-ha_tbd-may-cn - [cuuduongthancong.com].txt': [
        r'di chuyển', r'cản lăn', r'đẳng trị', r'S3', r'phanh', r'hệ số'
    ],
    'EN_ACS880_crane_ctrl_prg_FW_E_A4.txt': [
        r'trolley', r'brake', r'braking resistor', r'chopper', r'S-curve', r'ramp', r'jerk', r'duty'
    ],
    'SIMOCRANE_Basic_Technology_op_instr_0422_en-US.txt': [
        r'trolley', r'jerk', r'S-curve', r'brake', r'ramp', r'inertia'
    ],
    'Shevchenko_bakalavr.txt': [
        r'візка', r'кочення', r'інерц', r'ПВ', r'еквівалент', r'гальм'
    ],
    'Cầu trục_Indo.txt': [
        r'trolley', r'rolling', r'resistance', r'motor', r'gear', r'inertia', r'efficiency'
    ],
    'Simulation_of_Crane_Trolley_Motion_Control_to_Redu_Nga.txt': [
        r'jerk', r'S-curve', r'trolley', r'acceleration', r'sway'
    ],
}

for fn, kws in keywords.items():
    p = os.path.join(tdir, fn)
    with open(p, encoding='utf-8') as f:
        text = f.read()
    pages = re.split(r'=== page (\d+) ===\n', text)
    print(f'\n*** {fn} ***')
    for kw in kws:
        hits = []
        for i in range(1, len(pages), 2):
            pnum = pages[i]
            body = pages[i+1]
            if re.search(kw, body, re.IGNORECASE):
                hits.append(pnum)
        print(f'  [{kw}]: {len(hits)} pages -> {hits[:15]}')
