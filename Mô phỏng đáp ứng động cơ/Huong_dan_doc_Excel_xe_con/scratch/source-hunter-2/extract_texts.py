import os
import pymupdf

ref_dir = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo'
out_dir = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\text'
os.makedirs(out_dir, exist_ok=True)

text_pdfs = [
    'Vector Control of Three-Phase AC Machines_874165.pdf',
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

for f in text_pdfs:
    p = os.path.join(ref_dir, f)
    stem = os.path.splitext(f)[0]
    out_p = os.path.join(out_dir, stem + '.txt')
    doc = pymupdf.open(p)
    total_chars = 0
    with open(out_p, 'w', encoding='utf-8') as out:
        for i, page in enumerate(doc, 1):
            txt = page.get_text()
            total_chars += len(txt.strip())
            out.write(f'=== page {i} ===\n')
            out.write(txt)
            if not txt.endswith('\n'):
                out.write('\n')
    print(f'Extracted {stem}.txt | pages={len(doc)} | chars={total_chars}')
    doc.close()

# Inspect Ebook scan
ebook_p = os.path.join(ref_dir, 'Ebook Truyền điện động thông minh_1024027.pdf')
doc = pymupdf.open(ebook_p)
print('\n--- Ebook Truyền điện động thông minh TOC ---')
for item in doc.get_toc():
    print(item)
doc.close()

# Inspect SÁCH SCAN with authenticate("")
scan_p = os.path.join(ref_dir, 'SÁCH SCAN - ĐIỀU KHIỂN VECTOR TRUYỀN ĐỘNG ĐIỆN XOAY CHIỀU BA PHA (NGUYỄN PHÙNG QUANG).pdf')
doc = pymupdf.open(scan_p)
print('\n--- SÁCH SCAN ---')
print('needs_pass:', doc.needs_pass, 'is_encrypted:', doc.is_encrypted)
if doc.needs_pass:
    auth = doc.authenticate('')
    print('auth(""):', auth)
if not doc.is_encrypted or doc.authenticate(''):
    print('pages:', len(doc), 'toc:', doc.get_toc()[:20])
doc.close()
