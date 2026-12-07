import os
import pymupdf

ref_dir = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo'
files = [
    'SÁCH SCAN - ĐIỀU KHIỂN VECTOR TRUYỀN ĐỘNG ĐIỆN XOAY CHIỀU BA PHA (NGUYỄN PHÙNG QUANG).pdf',
    'Vector Control of Three-Phase AC Machines_874165.pdf',
    'Ebook Truyền điện động thông minh_1024027.pdf',
    'Giáo trình trang bị điện tích hợp.pdf',
    'Trang_bi_dien_dien_tu_va_tu_dong_hoa_cau_truc_va_can_truc.pdf',
    'trang-bi-dien-may-cong-nghiep_le-minh-ha_tbd-may-cn - [cuuduongthancong.com].pdf',
    'dieu-khien-so_nguyen-phung-quang_bai-giai-dieu-khien-so---nguyen-phung-quang---dhbkhn - [cuuduongthancong.com].pdf',
    'EN_ACS880_crane_ctrl_prg_FW_E_A4.pdf',
    'SIMOCRANE_Basic_Technology_op_instr_0422_en-US.pdf',
    'Shevchenko_bakalavr.pdf',
    'Crane trolley Nhật Bổn.pdf',
    'Cầu trục_Indo.pdf',
    'Dầm đôi_cấu trúc truyền động_Đức.pdf',
    'Dynamic crane trolley.pdf',
    'Simulation_of_Crane_Trolley_Motion_Control_to_Redu_Nga.pdf',
    'SM2693.pdf',
    'A54.pdf',
    '21313344_111130.pdf'
]

for f in files:
    p = os.path.join(ref_dir, f)
    try:
        doc = pymupdf.open(p)
        n = len(doc)
        enc = doc.is_encrypted
        sample_pages = sorted(set(min(i, n-1) for i in [0, 2, 5, 10, n//2])) if n > 0 else []
        chars = 0
        for i in sample_pages:
            try:
                chars += len(doc[i].get_text().strip())
            except Exception as e:
                print(f'  page {i} err: {e}')
        toc_len = len(doc.get_toc())
        print(f'{f} | pages={n} | enc={enc} | sample_chars={chars} | toc={toc_len}')
        doc.close()
    except Exception as e:
        print(f'{f} | ERROR: {e}')
