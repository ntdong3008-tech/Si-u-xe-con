# -*- coding: utf-8 -*-
"""
Script tự động sinh bài thuyết trình PowerPoint Khối 0 (Gate 1: MCR) — Phiên bản Human-Crafted v3.0
Đề tài: Thiết kế Hệ truyền động Cơ cấu Xe con Cầu trục (Nhóm 8.5-EMG — Đề x = 2, Q = 12,222 kg)
Cải tiến triệt để:
  1. Khớp 100% bộ thông số x = 2 (Q=12,222 kg, M_Σ=14,244 kg, v_max=0.12 m/s, |a|≤0.5, |ρ|≤2.0, μ=0.20, η=0.96).
  2. Tự động nhúng hình ảnh thật từ 'Mô tả nguyên lý công nghệ.pptx' (giữ đúng tỷ lệ khung hình, có viền & caption).
  3. Vẽ lưu đồ cổng & sơ đồ khối kiến trúc IEC 61800-2 / RFOC bằng Native PowerPoint Shapes (xóa bỏ hoàn toàn ASCII art).
  4. Cô đọng chữ trong bảng (hỗ trợ in đậm từ khóa inline **...**), đẩy toàn bộ giải thích chi tiết vào Speaker Notes -> 0% tràn chữ.
"""

import os
import sys
import re
import shutil
from PIL import Image
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ==============================================================================
# 1. CẤU HÌNH BẢNG MÀU & FONT CHỮ CHUẨN ĐHBKHN (HUST PALETTE)
# ==============================================================================
C_NAVY      = RGBColor(0x0E, 0x28, 0x41)  # Xanh đậm Bách Khoa
C_CRIMSON   = RGBColor(0xC0, 0x00, 0x00)  # Đỏ Bách Khoa
C_BLUE      = RGBColor(0x15, 0x60, 0x82)  # Xanh lam kỹ thuật
C_TEAL      = RGBColor(0x0F, 0x76, 0x6E)  # Xanh cổ vịt
C_DARK_TEXT = RGBColor(0x1B, 0x1B, 0x1B)  # Chữ chính
C_MUTED     = RGBColor(0x59, 0x59, 0x59)  # Chữ phụ / chú thích
C_LIGHT_BG  = RGBColor(0xF4, 0xF6, 0xF9)  # Nền thẻ xám xanh nhạt
C_CARD_BG   = RGBColor(0xF8, 0xF9, 0xFA)  # Nền dòng chẵn
C_HIGHLIGHT = RGBColor(0xFE, 0xF9, 0xE7)  # Nền vàng nhạt (Highlight)
C_PASS_BG   = RGBColor(0xE8, 0xF8, 0xF5)  # Nền xanh lá nhạt (PASS / Chọn)
C_FAIL_BG   = RGBColor(0xFD, 0xED, 0xEC)  # Nền đỏ nhạt (Cảnh báo / Loại)
C_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER    = RGBColor(0xCB, 0xD5, 0xE1)
C_GREEN     = RGBColor(0x19, 0x6B, 0x24)  # Xanh lá đậm
C_AMBER     = RGBColor(0xB4, 0x53, 0x09)  # Vàng cam đậm

FONT_MAIN = "Arial"

# ==============================================================================
# 2. CÁC HÀM TIỆN ÍCH ĐỊNH DẠNG CHỮ (INLINE BOLD **...**), THẺ, BẢNG, ẢNH & SƠ ĐỒ
# ==============================================================================

def clear_placeholders(slide):
    for shape in list(slide.placeholders):
        sp = shape._element
        sp.getparent().remove(sp)


def populate_rich_paragraph(p, text: str, font_size: float, default_color=C_DARK_TEXT,
                            default_bold=False, highlight_bold_color=None, italic=False):
    """Hỗ trợ cú pháp **từ khóa** để in đậm chọn lọc từng cụm từ trong câu giống người làm."""
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if not part:
            continue
        r = p.add_run()
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size)
        r.font.italic = italic
        if part.startswith("**") and part.endswith("**"):
            clean_txt = part[2:-2]
            r.text = clean_txt
            r.font.bold = True
            if highlight_bold_color is not None:
                r.font.color.rgb = highlight_bold_color
            elif any(k in clean_txt for k in ["PASS", "CHỌN", "100%", "812/1000", "9.33/10", "ĐẠT"]):
                r.font.color.rgb = C_GREEN
            elif any(k in clean_txt for k in ["LOẠI", "FAIL", "CAO", "GAP-", "RRM-"]):
                r.font.color.rgb = C_CRIMSON
            else:
                r.font.color.rgb = C_NAVY
        else:
            r.text = part
            r.font.bold = default_bold
            r.font.color.rgb = default_color


def load_hust_template_keep_slide1(template_path: str, subtitle_text: str, notes_slide1: str) -> Presentation:
    """Nạp file gốc, giữ nguyên Slide 1, căn chỉnh lại tọa độ Tiêu đề & Phụ đề để tuyệt đối không đè chữ."""
    prs = Presentation(template_path)
    xml_slides = prs.slides._sldIdLst
    slides_list = list(xml_slides)
    for sldId in slides_list[1:]:
        rId = sldId.rId
        prs.part.drop_rel(rId)
        xml_slides.remove(sldId)

    s1 = prs.slides[0]
    for sh in s1.shapes:
        if not sh.has_text_frame:
            continue
        txt = sh.text_frame.text
        if "THIẾT KẾ HỆ TRUYỀN ĐỘNG" in txt:
            sh.top = Inches(1.48)
            sh.height = Inches(1.52)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(38)
        elif "Nguyễn Bá Hưng" in txt or "20232107" in txt:
            sh.top = Inches(4.15)
            sh.height = Inches(2.20)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(15)
        elif "Giảng viên hướng dẫn" in txt:
            sh.top = Inches(6.28)
            sh.height = Inches(0.45)
            sh.text_frame.text = "Giảng viên hướng dẫn: TS. Nguyễn Duy Đỉnh"
            p0 = sh.text_frame.paragraphs[0]
            for r in p0.runs:
                r.font.name = FONT_MAIN
                r.font.size = Pt(16)
                r.font.bold = True
                r.font.color.rgb = C_NAVY

    # Thêm hộp Phụ đề gọn gàng giữa Tiêu đề chính và NHÓM 8.5-EMG (y=3.79")
    sub_box = s1.shapes.add_textbox(Inches(0.81), Inches(3.05), Inches(11.60), Inches(0.66))
    tf = sub_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = subtitle_text
    r.font.name = FONT_MAIN
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = C_CRIMSON

    s1.notes_slide.notes_text_frame.text = notes_slide1
    return prs


def add_hust_content_slide(prs: Presentation, banner_title: str, action_title: str,
                           slide_num_str: str, footer_meta: str, speaker_notes: str = ""):
    """Tạo slide nội dung chuẩn HUST: Header xanh + Action Title 1 dòng gọn gàng + Footer 1 dòng."""
    layout = prs.slide_layouts[1]  # 1_Section Header
    slide = prs.slides.add_slide(layout)
    clear_placeholders(slide)

    # 1. Thanh tiêu đề trên nền xanh đậm
    tb_banner = slide.shapes.add_textbox(Inches(0.30), Inches(0.08), Inches(12.70), Inches(0.50))
    tf_b = tb_banner.text_frame
    tf_b.word_wrap = True
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = Pt(2)
    p_b = tf_b.paragraphs[0]
    r_b = p_b.add_run()
    r_b.text = banner_title
    r_b.font.name = FONT_MAIN
    r_b.font.size = Pt(20)
    r_b.font.bold = True
    r_b.font.color.rgb = C_WHITE

    # 2. Dòng Action Title màu đỏ (1 dòng duy nhất, y=0.84", h=0.48")
    tb_act = slide.shapes.add_textbox(Inches(0.34), Inches(0.84), Inches(12.65), Inches(0.48))
    tf_a = tb_act.text_frame
    tf_a.word_wrap = True
    tf_a.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_a.margin_left = tf_a.margin_top = tf_a.margin_right = tf_a.margin_bottom = Pt(1)
    p_a = tf_a.paragraphs[0]
    populate_rich_paragraph(p_a, action_title, font_size=13.5, default_color=C_CRIMSON,
                            default_bold=True, highlight_bold_color=C_NAVY)

    # 3. Chân trang bên phải (1 dòng gọn ở y=7.12")
    tb_foot = slide.shapes.add_textbox(Inches(4.20), Inches(7.12), Inches(8.85), Inches(0.30))
    tf_f = tb_foot.text_frame
    tf_f.word_wrap = False
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = Pt(1)
    p_f = tf_f.paragraphs[0]
    p_f.alignment = PP_ALIGN.RIGHT
    r_f = p_f.add_run()
    r_f.text = f"Nhóm 8.5-EMG (Đề x=2: Q=12,222 kg) | {footer_meta} | {slide_num_str}"
    r_f.font.name = FONT_MAIN
    r_f.font.size = Pt(10.5)
    r_f.font.bold = True
    r_f.font.color.rgb = C_MUTED

    if speaker_notes:
        slide.notes_slide.notes_text_frame.text = speaker_notes

    return slide


def add_card(slide, left: float, top: float, width: float, height: float,
             title: str, body_lines, bg_color=C_CARD_BG, border_color=C_NAVY,
             title_color=C_NAVY, font_size_title=12.0, font_size_body=11.0):
    """Vẽ hộp thông tin bo góc có hỗ trợ truyền chuỗi hoặc list các dòng có định dạng **bold**."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.adjustments[0] = 0.03
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.25)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.12)
    tf.margin_right = Inches(0.12)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)

    lines = body_lines.split("\n") if isinstance(body_lines, str) else list(body_lines)

    if title:
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(2)
        r0 = p0.add_run()
        r0.text = title
        r0.font.name = FONT_MAIN
        r0.font.size = Pt(font_size_title)
        r0.font.bold = True
        r0.font.color.rgb = title_color
        for line in lines:
            p = tf.add_paragraph()
            p.space_after = Pt(1.5)
            populate_rich_paragraph(p, line, font_size=font_size_body, default_color=C_DARK_TEXT)
    else:
        for idx, line in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = Pt(1.5)
            populate_rich_paragraph(p, line, font_size=font_size_body, default_color=C_DARK_TEXT)
    return shape


def add_embedded_image_card(slide, left: float, top: float, width: float, height: float,
                            img_path: str, caption: str, border_color=C_BORDER):
    """Nhúng ảnh thật từ ổ đĩa vào khung thẻ bo góc, tự động căn giữa giữ nguyên tỷ lệ Aspect Ratio + Caption."""
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    card.adjustments[0] = 0.02
    card.fill.solid()
    card.fill.fore_color.rgb = C_WHITE
    card.line.color.rgb = border_color
    card.line.width = Pt(1.0)

    cap_h = 0.34
    pad = 0.05
    avail_w = width - 2 * pad
    avail_h = height - cap_h - 1.5 * pad

    if os.path.exists(img_path):
        with Image.open(img_path) as im:
            px_w, px_h = im.size
        aspect = px_w / float(px_h)
        box_aspect = avail_w / float(avail_h)
        if aspect > box_aspect:
            pic_w = avail_w
            pic_h = avail_w / aspect
        else:
            pic_h = avail_h
            pic_w = avail_h * aspect
        pic_left = left + pad + (avail_w - pic_w) / 2.0
        pic_top = top + pad + (avail_h - pic_h) / 2.0
        slide.shapes.add_picture(img_path, Inches(pic_left), Inches(pic_top), Inches(pic_w), Inches(pic_h))

    tb_cap = slide.shapes.add_textbox(Inches(left + 0.04), Inches(top + height - cap_h),
                                      Inches(width - 0.08), Inches(cap_h - 0.02))
    tf_c = tb_cap.text_frame
    tf_c.word_wrap = True
    tf_c.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = Pt(1)
    p_c = tf_c.paragraphs[0]
    p_c.alignment = PP_ALIGN.CENTER
    r_c = p_c.add_run()
    r_c.text = caption
    r_c.font.name = FONT_MAIN
    r_c.font.size = Pt(8.8)
    r_c.font.bold = True
    r_c.font.italic = True
    r_c.font.color.rgb = C_NAVY


def add_chevron_flow(slide, left: float, top: float, width: float, height: float,
                     items: list, active_idx: int = 0, font_size: float = 11.5):
    """Vẽ thanh lưu đồ tiến trình bằng các khối Chevron/Pentagon thật của PowerPoint."""
    n = len(items)
    gap = 0.06
    item_w = (width - gap * (n - 1)) / n
    for i, label in enumerate(items):
        x = left + i * (item_w + gap)
        shp_type = MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON
        sh = slide.shapes.add_shape(shp_type, Inches(x), Inches(top), Inches(item_w), Inches(height))
        sh.fill.solid()
        if i == active_idx:
            sh.fill.fore_color.rgb = C_CRIMSON
            sh.line.color.rgb = C_CRIMSON
            txt_color = C_WHITE
        elif i < active_idx:
            sh.fill.fore_color.rgb = C_NAVY
            sh.line.color.rgb = C_NAVY
            txt_color = C_WHITE
        else:
            sh.fill.fore_color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
            sh.line.color.rgb = C_BLUE
            txt_color = C_NAVY
        sh.line.width = Pt(1.0)
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.14 if i > 0 else 0.08)
        tf.margin_right = Inches(0.10)
        tf.margin_top = tf.margin_bottom = Pt(1)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = txt_color


def add_table(slide, left: float, top: float, width: float, height: float,
              headers: list, data: list, col_widths: list = None,
              highlight_rows: list = None, font_size_header=12.0, font_size_cell=11.0):
    """Tạo bảng dữ liệu tinh gọn, hỗ trợ in đậm từ khóa **...** trong từng ô và kiểm soát khoảng cách dòng."""
    effective_h = height * 0.94
    font_size_header = max(9.5, font_size_header - 0.5)
    font_size_cell = max(8.8, font_size_cell - 0.6)
    rows = len(data) + 1
    cols = len(headers)
    table_shape = slide.shapes.add_table(rows, cols, Inches(left), Inches(top), Inches(width), Inches(effective_h))
    tbl = table_shape.table

    if col_widths and len(col_widths) == cols:
        for i, w in enumerate(col_widths):
            tbl.columns[i].width = Inches(w)

    # Row 0: Header
    row_h_header = Inches(0.32)
    tbl.rows[0].height = row_h_header
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_top = Pt(1.5)
        cell.margin_bottom = Pt(1.5)
        cell.margin_left = Pt(4)
        cell.margin_right = Pt(4)
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size_header)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    row_h_body = Inches(max(0.24, (effective_h - 0.32) / max(1, len(data))))
    for r_idx, row_data in enumerate(data):
        row_num = r_idx + 1
        tbl.rows[row_num].height = row_h_body
        is_hl = highlight_rows and (r_idx in highlight_rows)
        row_str_join = " ".join(str(x) for x in row_data)
        hl_bg = C_PASS_BG if ("CHỌN" in row_str_join or "812" in row_str_join) else C_HIGHLIGHT

        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(row_num, c_idx)
            cell.fill.solid()
            if is_hl:
                cell.fill.fore_color.rgb = hl_bg
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = C_CARD_BG
            else:
                cell.fill.fore_color.rgb = C_WHITE

            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_top = Pt(2)
            cell.margin_bottom = Pt(2)
            cell.margin_left = Pt(4)
            cell.margin_right = Pt(4)

            tf = cell.text_frame
            tf.word_wrap = True
            val_str = str(val)
            lines = val_str.split("\n")
            for l_i, line in enumerate(lines):
                p = tf.paragraphs[0] if l_i == 0 else tf.add_paragraph()
                plain_len = len(line.replace("**", ""))
                if plain_len <= 15 and (c_idx == 0 or line.strip().endswith("%") or "PASS" in line or "812" in line):
                    p.alignment = PP_ALIGN.CENTER
                else:
                    p.alignment = PP_ALIGN.LEFT
                populate_rich_paragraph(
                    p, line, font_size=font_size_cell,
                    default_color=C_DARK_TEXT,
                    default_bold=(c_idx == 0 and plain_len <= 18)
                )
    return table_shape


def draw_block(slide, left, top, width, height, title, subtitle="", bg=C_WHITE, border=C_NAVY,
               title_color=C_NAVY, font_title=10.5, font_sub=9.5):
    """Vẽ 1 khối chức năng trong sơ đồ khối kỹ thuật."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    sh.adjustments[0] = 0.06
    sh.fill.solid()
    sh.fill.fore_color.rgb = bg
    sh.line.color.rgb = border
    sh.line.width = Pt(1.25)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Pt(3)
    tf.margin_top = tf.margin_bottom = Pt(2)
    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    r0 = p0.add_run()
    r0.text = title
    r0.font.name = FONT_MAIN
    r0.font.size = Pt(font_title)
    r0.font.bold = True
    r0.font.color.rgb = title_color
    if subtitle:
        p1 = tf.add_paragraph()
        p1.alignment = PP_ALIGN.CENTER
        r1 = p1.add_run()
        r1.text = subtitle
        r1.font.name = FONT_MAIN
        r1.font.size = Pt(font_sub)
        r1.font.color.rgb = C_DARK_TEXT
    return sh


def draw_arrow(slide, left, top, width, height, direction="right", color=C_CRIMSON):
    shape_map = {
        "right": MSO_SHAPE.RIGHT_ARROW,
        "left": MSO_SHAPE.LEFT_ARROW,
        "down": MSO_SHAPE.DOWN_ARROW,
        "up": MSO_SHAPE.UP_ARROW,
        "up_down": MSO_SHAPE.UP_DOWN_ARROW,
    }
    sh = slide.shapes.add_shape(shape_map[direction], Inches(left), Inches(top), Inches(width), Inches(height))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.color.rgb = color
    return sh


# ==============================================================================
# 3. HÀM XÂY DỰNG TOÀN BỘ 21 SLIDE KHỐI 0 (GATE 1: MCR)
# ==============================================================================

def build_presentation(template_path: str, media_dir: str, output_path: str):
    s1_subtitle = ("BÁO CÁO TIẾN ĐỘ KHỐI 0 (GATE 1 — MCR): NGUYÊN LÝ CÔNG NGHỆ, ĐỊNH NGHĨA HỆ THỐNG (PRD v3.0, SOW v1.0) "
                   "& LỰA CHỌN PHƯƠNG ÁN CẤU HÌNH (QFD/HOQ 8×8, ICE = 812/1000) — ĐỀ X = 2")
    s1_notes = (
        "Kính chào thầy TS. Nguyễn Duy Đỉnh và Hội đồng. Chúng em là Nhóm 8.5-EMG gồm 6 thành viên: "
        "Nguyễn Bá Hưng (20232107), Đặng Nguyên Bình (20231937), Trần Đỗ Khải (20232131), Phạm Văn Hưng (20232109), "
        "Nguyễn Hải Trung (20232344) và Nghiêm Trọng Đông (20232001 — PM/SE Lead, STT 22 ứng với tham số đề bài x = 2). "
        "Hôm nay nhóm xin trình bày báo cáo tiến độ và hồ sơ soát xét Khối 0 — Tiền khả thi (Pre-A) tại Cổng 1 (MCR) "
        "cho đề tài Thiết kế hệ truyền động điện cơ cấu di chuyển ngang xe con cầu trục với tải định mức Q = 12,222 kg, "
        "nhằm chứng minh bài toán kỹ thuật khả thi ở mức TRL 1–2 và xin phê duyệt có hiệu lực bộ hồ sơ PRD v3.0, SOW v1.0 và BCA/QFD/HoQ/ICE v1.0."
    )
    prs = load_hust_template_keep_slide1(template_path, s1_subtitle, s1_notes)

    # --------------------------------------------------------------------------
    # SLIDE 02: NỘI DUNG CHÍNH & TỔNG QUAN TIẾN ĐỘ KHỐI 0 (BLUF)
    # --------------------------------------------------------------------------
    s2_notes = (
        "[BLUF & Lộ trình 6 phần — 60s]: Slide 2 là bản đồ tổng thể của báo cáo Khối 0 (Pre-A). "
        "Thay vì chỉ dừng ở 4 phần sơ bộ như báo cáo hàng tuần (PRD, Case Study, Nguyên lý công nghệ, SOW), "
        "bộ hồ sơ trình duyệt Cổng 1 (MCR) được nâng cấp hoàn chỉnh theo chuẩn FLOW_REVIEW.md và NASA/SP-2007-6105 Rev 1 (Table 6.7-4). "
        "Sợi dây logic xuyên suốt 6 phần theo chu trình DMAIC: "
        "(1) Mở đầu lập nhóm liên chức năng CFT & RACI (SOW-0.1) -> "
        "(2) Phần 1 khóa 6 thông số đề bài x=2 (Q=12,222 kg), 6 giả định từ 3 hãng cầu trục (M_Σ=14,244 kg) & 8 mã PRD In-Scope (SOW-0.3) -> "
        "(3) Phần 2 khảo sát 9 Case Studies trả lời 3 câu hỏi nghiên cứu CQ1–CQ3 (SOW-0.2) -> "
        "(4) Phần 3 mô tả nguyên lý công nghệ (S-Curve 7 pha, 4 góc phần tư) & chỉ ra 7 khoảng trống Tech Gaps (GAP-01..07) -> "
        "(5) Phần 4 khóa SOW v1.0 (18 gói WBS, 5 bộ CDRL, 7 chỉ tiêu QCD đo được) -> "
        "(6) Phần 5 & 6 dùng Ngôi nhà Chất lượng HoQ 8×8 và Ma trận ICE chốt phương án Solution C (812/1000 điểm, TRL 2) kèm sổ 5 rủi ro RRM-01..05."
    )
    s2 = add_hust_content_slide(
        prs,
        "NỘI DUNG CHÍNH & TỔNG QUAN TIẾN ĐỘ KHỐI 0 | CỔNG 1: MCR",
        "Báo cáo cấu trúc theo **6 phần logic (DMAIC)**, hoàn thành **100% gói SOW-0.1..0.3** trình duyệt Cổng MCR",
        "Slide 02/15", "Hồ sơ: PRD v3.0, SOW v1.0, BCA-QFD v1.0 | Phụ trách: Đông (PM)", s2_notes
    )
    add_chevron_flow(
        s2, 0.34, 1.42, 12.65, 0.50,
        [
            "★ KHỐI 0: PRE-A\nCỔNG 1: MCR (ĐANG DUYỆT)",
            "KHỐI 1: YÊU CẦU HT\nCỔNG 2: SRR-EVT",
            "KHỐI 2: KIẾN TRÚC SƠ BỘ\nCỔNG 3: PDR-EVT",
            "KHỐI 3: THIẾT KẾ CHI TIẾT\nCỔNG 4: CDR-EVT",
            "KHỐI 4 & 5: TÍCH HỢP & V&V\nCỔNG 5–7: TRR / SIR / SAR"
        ],
        active_idx=0, font_size=10.5
    )

    s2_headers = ["Cấu trúc 6 Phần Báo cáo (Chuẩn FLOW_REVIEW.md)", "Gói WBS & Pha", "Hồ sơ Minh chứng Đã Khóa", "Kết quả Định lượng Chốt tại Cổng MCR", "Trạng thái"]
    s2_data = [
        ["**Mở đầu:** Tổ chức Nhóm liên chức năng CFT & RACI", "**SOW-0.1** (Define)", "PRD v3.0 (§2.1) & SOW v1.0", "Lập **CFT 6 thành viên / 3 tiểu ban**; phân định rõ quyền **R / A / C / I**.", "**100% (PASS)**"],
        ["**Phần 1:** Tài liệu Yêu cầu Sản phẩm (**PRD v3.0**)", "**SOW-0.3** (Measure)", "PRD-8.5EMG-TROLLEY-v3.0", "Khóa **6 số đề x=2** (Q=12,222 kg), **6 giả định** (M_Σ=14,244 kg) & **8 mã PRD**.", "**100% (PASS)**"],
        ["**Phần 2:** Phân tích **9 Case Studies** (3 câu hỏi CQ1–CQ3)", "**SOW-0.2** (Analyze)", "BCA-QFD v1.0 (§1–§3)", "Khảo sát **6 bài báo quốc tế** (Mita 1979, Feto 2025, KPI 2024) & **3 hãng**.", "**100% (PASS)**"],
        ["**Phần 3:** Nguyên lý Công nghệ & **7 Tech Gaps**", "**SOW-0.2** (Analyze)", "BCA-QFD v1.0 (§4) & Hình 3.1–3.3", "Chuỗi con lắc **h=12m**, quỹ đạo **S-Curve 7 pha**, **4 góc phần tư** & **GAP-01..07**.", "**100% (PASS)**"],
        ["**Phần 4:** Phạm vi Công việc (**SOW v1.0**) & **7 QCD**", "**SOW-0.3** (Define)", "SOW-8.5EMG-TROLLEY-v1.0", "Khóa **In/Out-of-Scope**, **18 gói WBS**, **5 bộ CDRL** & **7 chỉ tiêu QCD**.", "**100% (PASS)**"],
        ["**Phần 5 & 6:** Ma trận **HoQ 8×8**, **ICE** & **5 Rủi ro RRM**", "**SOW-0.2** (Improve)", "BCA-QFD v1.0 (§5–§8)", "HoQ 8×8 ➔ ICE chốt **Solution C (812/1000, TRL 2)** + **5 rủi ro RRM**.", "**100% (PASS)**"]
    ]
    add_table(s2, 0.34, 2.02, 12.65, 4.70, s2_headers, s2_data,
              col_widths=[3.25, 1.50, 2.30, 4.30, 1.30], highlight_rows=[5], font_size_header=12.5, font_size_cell=11.5)

    # --------------------------------------------------------------------------
    # SLIDE 03: ĐỊNH DANH TỔ CHỨC DỰ ÁN CFT & MA TRẬN RACI (SOW-0.1)
    # --------------------------------------------------------------------------
    s3_notes = (
        "[Tổ chức CFT & RACI — 60s]: Thực hiện gói SOW-0.1 (FLOW_REVIEW.md §5.1), Nhóm 8.5-EMG được tổ chức theo mô hình "
        "Nhóm liên chức năng (Cross-Functional Team — CFT) gồm 6 thành viên chia thành 3 tiểu ban chuyên môn độc lập theo chuẩn NASA SE Handbook (§4.1): "
        "(1) Tiểu ban 3 (Quản trị SE & Hồ sơ): Nghiêm Trọng Đông (MSSV 20232001, STT 22 -> x=2) giữ vai trò PM/SE Lead chịu trách nhiệm giải trình (Accountable — A) tại các cổng; "
        "Nguyễn Hải Trung (20232344) giữ vai trò Doc Lead chuẩn hóa PRD, SOW, SRS, RTM. "
        "(2) Tiểu ban 1 (Phần cứng & Logic): Đặng Nguyên Bình (20231937 — PE-Hardware) tính chọn phần lực, động cơ S3, biến tần, Rh và lập BOM; "
        "Nguyễn Bá Hưng (20232107 — PE-Logic) thiết kế đồ thị phụ tải 4 góc phần tư, máy trạng thái khóa chéo v=0 và logic phanh cơ. "
        "(3) Tiểu ban 2 (Điều khiển & Kiểm thử): Trần Đỗ Khải (20232131 — PE-Control) tính 14 tham số động cơ, thiết kế RFOC + Encoder, S-Curve 7 đoạn và tổng hợp PI (MO/SO); "
        "Phạm Văn Hưng (20232109 — QE-Simulation) lập DVP&R L0 và thực hiện kiểm thử mô phỏng độc lập trên MATLAB/Simulink."
    )
    s3 = add_hust_content_slide(
        prs,
        "MỞ ĐẦU: TỔ CHỨC NHÓM LIÊN CHỨC NĂNG CFT & MA TRẬN RACI | GÓI SOW-0.1",
        "Nhóm liên chức năng **CFT 8.5-EMG (6 thành viên – 3 tiểu ban)** phân định rõ quyền **R / A / C / I** xuyên suốt 6 Khối",
        "Slide 03/15", "Hồ sơ: PRD v3.0 (§2.1) & SOW v1.0 (§1.3) | Phụ trách: Đông (PM)", s3_notes
    )
    s3_headers = ["Tiểu ban Chuyên môn", "Thành viên & MSSV", "Vai trò SE", "Hạng mục Phụ trách Chính (Responsible — R)", "Quyền Cổng (A / C)"]
    s3_data = [
        ["**Tiểu ban 3:** Quản trị SE & Hồ sơ", "**1. Nghiêm Trọng Đông** (`20232001` — STT 22, **x=2**)", "**PM / SE Lead**", "Quản trị WBS, RACI; dựng **Boundary & P-Diagram**; chốt **CTQ/CTS**; điều phối tích hợp.", "**Accountable (A)** tại MCR, SRR, PDR, SIR"],
        ["**Tiểu ban 3:** Quản trị SE & Hồ sơ", "**2. Nguyễn Hải Trung** (`20232344`)", "**Doc Lead**", "Soạn thảo chuẩn hóa **PRD v3.0, SOW v1.0, SRS Baseline A, RTM**; đóng gói **CDRL-01 & 05**.", "Đồng thực hiện (**R**) hồ sơ SE"],
        ["**Tiểu ban 1:** Phần cứng & Logic", "**3. Đặng Nguyên Bình** (`20231937`)", "**PE-Hardware**", "Tính **Fc, Mqđ, Jqđ**; chọn **ĐC KĐB S3, Biến tần, Rh**; vẽ mạch lực, lập bảng **BOM**.", "Chủ trì phần lực tại **CDR** (`CDRL-02..04`)"],
        ["**Tiểu ban 1:** Phần cứng & Logic", "**4. Nguyễn Bá Hưng** (`20232107`)", "**PE-Logic**", "Đồ thị phụ tải **4 góc phần tư Mc(t)**; máy trạng thái logic, **khóa chéo v=0 & phanh cơ**.", "Chủ trì logic vận hành & phanh cơ"],
        ["**Tiểu ban 2:** Điều khiển & Kiểm thử", "**5. Trần Đỗ Khải** (`20232131`)", "**PE-Control**", "Tính **14 tham số ĐC**; thiết kế **Vector RFOC + Encoder**, **S-Curve 7 đoạn**, **PI (MO/SO)**.", "Chủ trì thuật toán điều khiển tại **CDR**"],
        ["**Tiểu ban 2:** Điều khiển & Kiểm thử", "**6. Phạm Văn Hưng** (`20232109`)", "**QE-Simulation**", "Lập **DVP&R L0 (14 bài đo)**; chuẩn hóa **Simulink (Solver, lọc ρ)**; chạy **TS-01..04**.", "Chủ trì **TRR**; kiểm thử độc lập (**C**)"]
    ]
    add_table(s3, 0.34, 1.44, 12.65, 4.55, s3_headers, s3_data,
              col_widths=[2.45, 3.15, 1.55, 3.55, 1.95], highlight_rows=[0], font_size_header=12.5, font_size_cell=11.5)
    add_card(
        s3, 0.34, 6.10, 12.65, 0.68, "",
        "**Nguyên tắc Độc lập Kiểm thử (IEEE 1012 & EVLEP003_HBK):** Tách bạch hoàn toàn người thiết kế phần cứng/thuật toán (**Bình, Bá Hưng, Khải**) với người lập kế hoạch và chạy kiểm chứng Simulink độc lập (**Phạm Văn Hưng — QE**), dưới sự kiểm soát cấu hình của **PM Đông & Doc Lead Trung**.",
        bg_color=C_PASS_BG, border_color=C_GREEN, font_size_body=11.0
    )

    # --------------------------------------------------------------------------
    # SLIDE 04: PHẦN 1 (PRD) - CẤU TẠO, AN TOÀN & GIẢI MÃ ĐỀ BÀI x=2 (NHÚNG 2 ẢNH THẬT)
    # --------------------------------------------------------------------------
    s4_notes = (
        "[Giải mã Đề bài x=2 & Bối cảnh An toàn — 75s]: Bước vào Phần 1 (PRD v3.0), nhóm đặt bối cảnh công nghệ từ cấu tạo thực tế của cụm xe con cầu trục dầm đôi (Hình 1 bên phải trên, kế thừa từ Slide 4 báo cáo tuần) "
        "và thống kê tai nạn lao động cầu trục của Cục Thống kê Lao động Hoa Kỳ U.S. BLS CFOI (Hình 2 bên phải dưới: 297 ca tử vong giai đoạn 2011–2017, trung bình 42 ca/năm, trong đó >50% do hàng hóa văng lắc va trúng người). "
        "Bảng bên trái khóa cứng 6 thông số pháp lý của đề bài (x = 2, STT 22): "
        "(1) Tải nâng định mức Q = 10,000 + 1,111×2 = 12,222 kg (INP-01 — cấm làm tròn 12,000 kg); "
        "(2) Khối lượng cơ cấu nâng hạ đi cùng xe con m_nh = 200 + 11×2 = 222 kg (INP-02 -> tổng khối lượng treo cáp m_treo = 12,444 kg); "
        "(3) Chiều cao nâng h = 10 + 2 = 12 m (INP-03): theo TCVN 4244:2005, cơ cấu nâng hạ nằm ngoài phạm vi tính chọn động cơ (Out-of-Scope), nhưng h = 12 m là chiều dài con lắc cáp treo có tần số góc tự nhiên ω_p = √(g/h) ≈ 0.904 rad/s (chu kỳ lắc T_p ≈ 6.95 s); "
        "(4) Vận tốc ngang tối đa v_max = 0.12 m/s (7.2 m/phút — MOP-01); "
        "(5) Gia tốc ngang cực đại |a(t)| ≤ 0.50 m/s² (MOP-02); "
        "(6) Độ giật ngang cực đại |ρ(t)| ≤ 2.00 m/s³ (MOP-03)."
    )
    s4 = add_hust_content_slide(
        prs,
        "1. TÀI LIỆU YÊU CẦU SẢN PHẨM (PRD) | PHA D (DEFINE): GIẢI MÃ ĐỀ BÀI X = 2",
        "Xe con cầu trục dầm đôi (**x = 2**) di chuyển ngang tải **Q = 12,222 kg**, tách biệt rõ với cơ cấu nâng (**h = 12 m**)",
        "Slide 04/15 | Backup: [B0-1]", "Hồ sơ: PRD v3.0 (§1, §3) | Phụ trách: Trung & Đông", s4_notes
    )
    s4_headers = ["Mã & Thông số Đề bài (x=2)", "Giá trị Khóa", "Ý nghĩa Vật lý & Ranh giới Thiết kế (In / Out-of-Scope)"]
    s4_data = [
        ["**INP-01** — Tải nâng định mức (**Q**)", "**12,222 kg**", "Cấp tải nặng (>12.2t), xe con dầm đôi 1 móc; **cấm làm tròn 12,000 kg**."],
        ["**INP-02** — Cụm mang tải (**m_nh**)", "**222 kg**", "Khối lượng móc + cáp đi cùng xe (**Tổng treo cáp m_treo = 12,444 kg**)."],
        ["**INP-03** — Chiều cao nâng (**h**)", "**12 m**", "**[Out-of-Scope Nâng]:** Là chiều dài con lắc cáp (**ω_p ≈ 0.904 rad/s, T_p ≈ 6.95 s**)."],
        ["**MOP-01** — Vận tốc định mức (**v_max**)", "**0.12 m/s**", "Tương đương **7.2 m/phút** — vận tốc di chuyển ngang định vị tải nặng an toàn."],
        ["**MOP-02** — Gia tốc cực đại (**a_max**)", "**≤ 0.50 m/s²**", "Chống trượt bánh xe trên ray (**a_max ≪ μg = 1.96 m/s²**), góc lệch tĩnh **θ_0 ≤ 2.92°**."],
        ["**MOP-03** — Độ giật cực đại (**ρ_max**)", "**≤ 2.00 m/s³**", "Giới hạn **|da/dt|** chống va đập bánh răng hộp số & cắt kích thích lắc tải."]
    ]
    add_table(s4, 0.34, 1.44, 7.15, 5.32, s4_headers, s4_data,
              col_widths=[2.25, 1.25, 3.65], highlight_rows=[0, 2], font_size_header=12.5, font_size_cell=11.5)
    add_embedded_image_card(
        s4, 7.65, 1.44, 5.34, 2.58,
        os.path.join(media_dir, "mota_s04_sh4.png"),
        "Hình 1. Cấu tạo cụm xe con cầu trục dầm đôi (Nguồn: Slide 4 báo cáo tuần)"
    )
    add_embedded_image_card(
        s4, 7.65, 4.18, 5.34, 2.58,
        os.path.join(media_dir, "mota_s06_sh4.png"),
        "Hình 2. Thống kê tai nạn cầu trục: >50% do lắc tải va trúng người (U.S. BLS CFOI)"
    )

    # --------------------------------------------------------------------------
    # SLIDE 05: PHẦN 1 (PRD) - PHA M: TRUY NGƯỢC VẬT LÝ & KHÓA 6 GIẢ ĐỊNH
    # --------------------------------------------------------------------------
    s5_notes = (
        "[Pha Measure — Khóa 6 Giả định từ 3 Hãng Cầu trục — 75s]: Từ 6 con số của đề bài, để tính được lực cản tĩnh F_c và mô-men quy đổi M_c.qđ "
        "thì ta còn thiếu 4 thông số ẩn: tự trọng bản thân xe con m_xc, đường kính bánh xe d, hệ số cản μ và hiệu suất cơ khí η. "
        "Thay vì ước lượng cảm tính '3–4 tấn' như bản nháp tuần đầu, nhóm đã khảo sát trực tiếp Catalogue của 3 hãng cầu trục quốc tế "
        "(KG-Cranes/Sungdo Hàn Quốc, Demag Đức, Yuantai/Konecranes). "
        "Kết quả tra cứu cụm xe con dầm đôi 15 tấn của KG-Cranes/Sungdo (nặng 1,820 kg) cho phép khóa cứng m_xc = 1,800 kg (ASM-01). "
        "Khi cộng với m_nh = 222 kg và Q = 12,222 kg, tổng khối lượng chuyển động đầy tải là M_Σ = 14,244 kg (lực cản tĩnh F_c.đầy ≈ 27,947 N) "
        "và khi không tải là m_tĩnh = 2,022 kg (F_c.không ≈ 3,967 N) — tức tải trọng biến thiên 7.04 lần!"
    )
    s5 = add_hust_content_slide(
        prs,
        "1. TÀI LIỆU YÊU CẦU SẢN PHẨM (PRD) | PHA M (MEASURE): KHÓA 6 GIẢ ĐỊNH",
        "Truy ngược phương trình động lực học & khảo sát **3 hãng cầu trục** giúp khóa **6 giả định cốt lõi (M_Σ = 14,244 kg)**",
        "Slide 05/15", "Hồ sơ: PRD v3.0 (§1.2, §3.2) | Phụ trách: Đông & Bình", s5_notes
    )
    add_card(
        s5, 0.34, 1.44, 12.65, 0.48, "",
        "**Phương trình truy ngược thông số ẩn:**     **M_Σ = Q + m_nh + m_xc**     ;     **F_c = M_Σ · g · μ**     ;     **M_c.qđ = (F_c · d) / (2 · i · η)**",
        bg_color=C_LIGHT_BG, border_color=C_NAVY, font_size_body=13.0
    )
    s5_headers = ["Mã ID", "Thông số Giả định & Ràng buộc", "Giá trị Khóa", "Nguồn Tham chiếu Thực chứng (Catalogue Hãng & Chuẩn)", "Kết quả Định lượng cho Đề x = 2"]
    s5_data = [
        ["**ASM-01 ★**", "Tự trọng khung xe con (**m_xc**)", "**1,800 kg**", "Catalogue **KG-Cranes / Sungdo** (xe con dầm đôi 15t = 1,820 kg)", "Đầy tải **M_Σ = 14,244 kg**; Không tải **m_tĩnh = 2,022 kg (7.04×)**."],
        ["**ASM-02**", "Đường kính bánh xe (**d**)", "**0.25 m**", "Catalogue **Demag DR/EZDR (Đức)** & **Feto et al. (2025)**", "Tốc độ trục bánh xe: **ω_bx = 2·v_max/d = 0.96 rad/s (9.17 rpm)**."],
        ["**ASM-03**", "Hệ số cản quy đổi (**μ**)", "**μ = 0.20**", "Giáo trình TĐĐ & ма sát lăn + gờ bánh xe thép trên ray tải nặng", "Lực cản tĩnh đầy tải **F_c.đầy ≈ 27,947 N**; không tải **3,967 N**."],
        ["**ASM-04**", "Hiệu suất hộp số 3 cấp (**η**)", "**η = 0.96**", "Catalogue hộp giảm tốc bánh răng trụ 3 cấp ngâm dầu (**Demag/SEW**)", "Quy đổi chính xác công suất & mô-men cản về trục động cơ KĐB."],
        ["**CON-01**", "Nguồn lưới điện 3 pha", "**380V ± 10%**", "Chuẩn lưới công nghiệp VN & **TCVN 4244:2005** (**342V ÷ 418V AC**)", "Biên dưới **342V** kiểm tra sụt mô-men; biên trên **418V** tính **R_h**."],
        ["**CON-02**", "Chế độ nhiệt & Cấp cơ cấu", "**S3 — 40%**", "Chuẩn **IEC 60034-1** (Ngắn hạn lặp lại S3, CD=40%), **ISO M5 / FEM 2m**", "Cơ sở tính công suất đẳng trị **P_đt** & khóa **k_dt ∈ [1.20; 1.50]**."]
    ]
    add_table(s5, 0.34, 2.00, 12.65, 4.75, s5_headers, s5_data,
              col_widths=[1.30, 2.55, 1.45, 3.65, 3.70], highlight_rows=[0], font_size_header=12.5, font_size_cell=11.5)

    # --------------------------------------------------------------------------
    # SLIDE 06: PHẦN 1 (PRD) - KHÓA 8 MÃ YÊU CẦU CỐT LÕI (4 FUNC + 4 PERM)
    # --------------------------------------------------------------------------
    s6_notes = (
        "[8 Mã Yêu cầu PRD In-Scope & Scope Tailoring — 75s]: Slide 6 trình bày 8 mã yêu cầu cốt lõi của PRD v3.0 sau khi thực hiện "
        "Chiến lược Tùy biến Phạm vi (Scope Tailoring — SOW v1.0 §1.1) với Giảng viên hướng dẫn. "
        "Từ 19 mã yêu cầu tổng thể ban đầu, nhóm khóa phạm vi cam kết vào 8 mã thuộc 2 nhóm Chức năng (PRD-FUNC-01..04) và Hiệu năng (PRD-PERM-01..04) "
        "vì đây là 8 yêu cầu có thể kiểm chứng định lượng 100% bằng giải tích và mô phỏng MATLAB/Simulink. "
        "11 mã còn lại thuộc phần cứng hiện trường (SAFE, INTF, ENVI, RELI như công tắc hành trình cơ khí, nút E-Stop vật lý, vỏ IP54) "
        "được tách rõ sang Out-of-Scope và lưu trữ tại Slide Backup B0-6. "
        "Lưu ý mọi phát biểu đều tuân thủ nghiêm ngặt quy tắc 'WHAT, not HOW' của Cổng MCR."
    )
    s6 = add_hust_content_slide(
        prs,
        "1. TÀI LIỆU YÊU CẦU SẢN PHẨM (PRD) | SOW-0.3: 8 MÃ YÊU CẦU IN-SCOPE",
        "Từ 19 yêu cầu tổng thể trong **PRD v3.0**, **SOW v1.0** tinh gọn phạm vi vào **8 mã cốt lõi (4 FUNC + 4 PERM)**",
        "Slide 06/15 | Backup: [B0-6]", "Hồ sơ: PRD v3.0 (§4) & SOW v1.0 (§1.1) | Phụ trách: Trung & Đông", s6_notes
    )
    s6_headers = ["Mã PRD v3.0", "Nhóm In-Scope", "Nội dung Yêu cầu Khách hàng Cốt lõi (Giữ đúng WHAT, not HOW)", "Ngưỡng Định lượng Khóa Cứng"]
    s6_data = [
        ["**PRD-FUNC-01**", "Chức năng (**FUNC**)", "Di chuyển ngang **2 chiều (Tiến/Lùi)**, làm việc đủ trên **4 góc phần tư (ω, M)**.", "Đủ **Góc I, II, III, IV**; cấm đảo chiều khi **v ≠ 0** (`TCVN 4244`)."],
        ["**PRD-FUNC-02**", "Chức năng (**FUNC**)", "Điều chỉnh tốc độ liên tục, làm mềm tăng/giảm tốc & có **cấp tốc độ bò (Creep)**.", "Dải **0 ➔ 0.12 m/s**; tốc độ bò **25%÷30% v_max (0.030÷0.036 m/s)**."],
        ["**PRD-FUNC-03**", "Chức năng (**FUNC**)", "Tự động tiếp nhận và **tiêu tán năng lượng trả ngược** khi hãm tái sinh (Góc II, IV).", "Giữ điện áp thanh cái DC-Link **U_dc(t) < 780 V DC**."],
        ["**PRD-FUNC-04**", "Chức năng (**FUNC**)", "**Phối hợp đồng bộ đóng/mở phanh cơ** thường đóng với trạng thái mô-men ĐC.", "Mở phanh khi đủ **mô-men giữ tại 0 rpm**; khóa phanh tại **v = 0 m/s**."],
        ["**PRD-PERM-01**", "Hiệu năng (**PERM**)", "Sản sinh đủ **lực kéo và mô-men truyền động** cho cả đầy tải và không tải.", "Kéo **M_Σ = 14,244 kg (27.95 kN)** & **m_tĩnh = 2,022 kg (3.97 kN)**."],
        ["**PRD-PERM-02**", "Hiệu năng (**PERM**)", "Đạt vận tốc ngang định mức và đảm bảo **độ chính xác điều khiển tốc độ tĩnh/động**.", "**v_max = 0.12 m/s**, sai số tĩnh **e_xl ≤ 5.0%**, vọt lố **M_p ≤ 10.0%**."],
        ["**PRD-PERM-03**", "Hiệu năng (**PERM**)", "Giới hạn **gia tốc ngang và độ giật ngang** chống trượt bánh & chống lắc cáp **h=12m**.", "**|a(t)| ≤ 0.50 m/s²** và **|ρ(t)| ≤ 2.00 m/s³** (`MOP-02, MOP-03`)."],
        ["**PRD-PERM-04**", "Hiệu năng (**PERM**)", "Làm việc bền bỉ ở **chế độ nhiệt ngắn hạn lặp lại S3** dưới lưới công nghiệp.", "Chế độ **S3—40%**, dự trữ nhiệt **k_dt ∈ [1.20; 1.50]**, quá tải **λ_max ≥ 2.0**."]
    ]
    add_table(s6, 0.34, 1.44, 12.65, 4.55, s6_headers, s6_data,
              col_widths=[1.75, 1.75, 5.55, 3.60], highlight_rows=[2, 6], font_size_header=12.5, font_size_cell=11.0)
    add_card(
        s6, 0.34, 6.08, 12.65, 0.68, "",
        "**Chiến lược Tùy biến Phạm vi (Scope Tailoring — SOW v1.0 §1.1):** Khóa phạm vi vào **8 mã FUNC + PERM** (kiểm chứng định lượng 100% bằng giải tích & Simulink); **11/19 mã thuộc phần cứng hiện trường (SAFE, INTF, ENVI, RELI)** được tách rõ sang **Out-of-Scope** (xem **Slide Backup B0-6**).",
        bg_color=C_LIGHT_BG, border_color=C_NAVY, font_size_body=11.0
    )

    # --------------------------------------------------------------------------
    # SLIDE 07: PHẦN 2 (CASE STUDY) - 3 CÂU HỎI CQ1–CQ3 & 9 HỒ SƠ (NHÚNG 2 ẢNH THẬT)
    # --------------------------------------------------------------------------
    s7_notes = (
        "[Phân tích 9 Case Studies trả lời 3 Câu hỏi Nghiên cứu CQ1–CQ3 — 90s]: Phần 2 bắt đầu bằng nguyên tắc phương pháp luận kế thừa từ Slide 10 báo cáo tuần: "
        "nhóm không dùng Case Study để chép thông số máy móc, mà dùng để trả lời 3 câu hỏi kỹ thuật cốt lõi CQ1 (Cấu hình cơ khí), CQ2 (Động học & chống lắc tải h=12m) và CQ3 (Phụ tải & chế độ nhiệt S3). "
        "• Với CQ2: Case Study 1 của Mita & Kanai (ĐH Chiba Nhật Bản, 1979 — Hình 3 bên phải trên) thiết lập mô hình con lắc xe con θ'' + (g/l)θ = X''/l và dùng điều khiển Bang-Bang đưa góc lắc dư về < ±0.2°, nhưng lộ nhược điểm chí mạng: gia tốc đảo dấu đột ngột làm độ giật ρ -> ∞ gây sốc cơ khí -> đặt ra nhu cầu dùng S-Curve. "
        "• Với CQ1: Case Study 2 của Feto, Wartono et al. (Indonesia, 2025 — Hình 4 bên phải dưới) cho cầu trục 10 tấn cung cấp cấu hình chuỗi cơ khí gồm Động cơ 970 rpm -> Khớp nối -> Hộp giảm tốc bánh răng trụ 3 cấp (6 bánh răng RG1..RG6, tỷ số truyền tổng i = 101.6) -> Bánh xe 9.55 rpm. "
        "• Với CQ3 & tổng thể: Case Study 3 (Doğan, Elsevier 2023) chỉ rõ động cơ kéo ngang xe con cầu trục 10t chỉ cần 4 kW (so với 65 kW nâng hạ); Case Study 4 (Valtchev, IEEE 2024) chứng minh dốc Linear Ramp làm tải lắc tới 23°; Case Study 5 (Zheng 2021) luận giải kiểm soát vọt lố M_p ≤ 10%; "
        "và đặc biệt Case Study 6 của Y. O. Shevchenko (ĐH Bách Khoa Kiev — KPI, 2024) là Bản thiết kế mẫu hạt nhân tích hợp trọn vẹn: Tính nhiệt S3 + Biến tần có Braking Chopper Rh + RFOC + Encoder + S-Curve + PI (MO/SO)."
    )
    s7 = add_hust_content_slide(
        prs,
        "2. PHÂN TÍCH CASE STUDY | PHA A (ANALYZE): 3 CÂU HỎI CQ1–CQ3 & 9 HỒ SƠ",
        "Từ **3 câu hỏi nghiên cứu (CQ1–CQ3)**, khảo sát **6 công trình quốc tế & 3 Catalogue hãng** cung cấp bộ lời giải thực chứng",
        "Slide 07/15 | Backup: [B0-2]", "Hồ sơ: BCA-QFD v1.0 (§1–§3) & Slide 10–14 | Phụ trách: CFT", s7_notes
    )
    add_card(
        s7, 0.34, 1.42, 12.65, 0.46, "",
        "**3 Câu hỏi Nghiên cứu (Slide 10 tuần):**   **CQ1 (Cấu hình):** Chuỗi cơ khí xe con 10–15t?   |   **CQ2 (Động học):** Quỹ đạo nào chống lắc cáp h=12m?   |   **CQ3 (Tải & Nhiệt):** Tính chọn ĐC chế độ S3 ra sao?",
        bg_color=C_HIGHLIGHT, border_color=C_AMBER, font_size_body=11.0
    )
    s7_headers = ["Mã CS & CQ", "Công trình / Hồ sơ Hãng", "Thông số Gốc", "Bài học Kế thừa cho Nhóm 8.5-EMG (x = 2)"]
    s7_data = [
        ["**CS-01** *(CQ2)*", "**Mita & Kanai** *(Nhật, 1979)*", "Cáp l=3m, m=2.1kg", "Mô hình **θ''+(g/l)θ = X''/l**; luật Bang-Bang làm **ρ ➔ ∞** gây sốc ➔ Cần **S-Curve**."],
        ["**CS-02** *(CQ1)*", "**Feto et al.** *(ITNY, 2025)*", "Tải **10,047 kg**, 0.25m/s", "Chuỗi cơ khí: ĐC 970 rpm ➔ Khớp nối ➔ **Hộp số 3 cấp (i=101.6)** ➔ Bánh xe."],
        ["**CS-03** *(CQ1,3)*", "**S. Ö. Doğan** *(Elsevier, 2023)*", "Cầu trục **10t**, h=5m", "Chuẩn `EN 13001`: ĐC nâng 65 kW, **ĐC xe con chỉ 4 kW** (công suất ngang nhỏ)."],
        ["**CS-04** *(CQ2)*", "**Valtchev et al.** *(IEEE, 2024)*", "Tải **5t**, cáp l=5 & 10m", "Dốc **Linear Ramp** làm tải lắc **θ_max ≈ 23°** ➔ Bắt buộc dùng **Biến tần Vector**."],
        ["**CS-05** *(CQ2)*", "**Zheng et al.** *(Sensors, 2021)*", "Cầu trục 2-DOF đổi l(t)", "PID cố định bị vọt lố **> 8%** khi **ω_0 = √(g/l)** đổi ➔ Khóa **M_p ≤ 10.0%**."],
        ["**CS-06 ★** *(CQ1..3)*", "**Y. O. Shevchenko** *(KPI, 2024)*", "Tải 7.6t, xe 3t, **S3-25%**", "**Thiết kế mẫu hạt nhân:** Nhiệt **S3** + **Chopper Rh** + **RFOC + Encoder + S-Curve**."],
        ["**CS-07..09** *(CQ1,3)*", "**Demag, KG-Cranes, Yuantai**", "Xe con **10t÷20t**, h=12m", "Chuẩn hãng: ĐC gắn **Pulse Encoder**, biến tần có **R_h**, phanh cơ, **2 cấp Nhanh/Bò**."]
    ]
    add_table(s7, 0.34, 1.96, 7.60, 4.82, s7_headers, s7_data,
              col_widths=[1.25, 1.95, 1.45, 2.95], highlight_rows=[5], font_size_header=11.5, font_size_cell=10.5)
    add_embedded_image_card(
        s7, 8.08, 1.96, 4.91, 2.34,
        os.path.join(media_dir, "mota_s11_sh3.png"),
        "Hình 3. Mô hình con lắc xe con θ''+(g/l)θ=X''/l (Mita & Kanai, 1979)"
    )
    add_embedded_image_card(
        s7, 8.08, 4.42, 4.91, 2.36,
        os.path.join(media_dir, "mota_s13_sh3.png"),
        "Hình 4. Thông số 6 bánh răng hộp số 3 cấp i = 101.6 (Feto et al., 2025)"
    )

    # --------------------------------------------------------------------------
    # SLIDE 08: PHẦN 3 (NGUYÊN LÝ CÔNG NGHỆ) - CHUỖI ĐỘNG HỌC, S-CURVE & 4Q (NHÚNG 3 ẢNH THẬT)
    # --------------------------------------------------------------------------
    s8_notes = (
        "[Mô tả Nguyên lý Công nghệ — Hợp nhất & Hiệu đính chuẩn SE_RULES cho Slide 15–17 báo cáo tuần — 90s]: "
        "Phần 3 chuyển hóa bài học Case Study sang yêu cầu vật lý của hệ truyền động điện: "
        "1. Trụ cột 1 — Chuỗi động học & Tải con lắc (Hình 3.1): Động cơ KĐB 3 pha -> Khớp nối trục (kèm phanh cơ điện từ thường đóng) -> Hộp giảm tốc 3 cấp (η = 0.96) -> Bánh xe chủ động (d = 0.25 m). "
        "Tổng khối lượng dịch chuyển đã hiệu đính chuẩn xác: khung xe con m_xc = 1,800 kg + khối hàng treo cáp m_treo = 12,444 kg => Đầy tải M_Σ = 14,244 kg (F_c.đầy ≈ 27.95 kN), không tải m_tĩnh = 2,022 kg (biến thiên 7.04 lần), cáp dài l = h ≤ 12 m. "
        "2. Trụ cột 2 — 4 Đại lượng điều khiển & Quỹ đạo S-Curve 7 pha (Hình 3.2): Điều khiển đồng thời vận tốc v (định mức 0.12 m/s, bò định vị 0.030÷0.036 m/s, D ≥ 10:1, e_xl ≤ 5%, M_p ≤ 10%), gia tốc |a(t)| ≤ 0.50 m/s², độ giật |ρ(t)| ≤ 2.00 m/s³ và vị trí dừng v=0 nhờ Bộ tạo quỹ đạo S-Curve 7 phân đoạn (T1..T7). "
        "3. Trụ cột 3 — Phụ tải S3-40% & Vận hành 4 góc phần tư (Hình 3.3): Phụ tải phản kháng ma sát kết hợp quán tính lớn. Ở Góc I & III (tăng tốc Tiến/Lùi), hệ làm việc chế độ Động cơ; ở Góc II & IV (giảm tốc hãm 14,244 kg), động cơ biến thành máy phát bơm động năng về DC-Link -> bắt buộc trang bị Braking Chopper + Điện trở xả hãm Rh giữ U_dc < 780 V DC."
    )
    s8 = add_hust_content_slide(
        prs,
        "3. MÔ TẢ NGUYÊN LÝ CÔNG NGHỆ | QUY ĐỔI YÊU CẦU TRUYỀN ĐỘNG ĐIỆN",
        "Hệ truyền động điều khiển **4 đại lượng (v, a/ρ, s, M)** theo **quỹ đạo S-Curve 7 pha** trên cả **4 góc phần tư**",
        "Slide 08/15 | Backup: [B0-1]", "Hồ sơ: Slide 15–17 (Hiệu đính SE_RULES) & BCA-QFD | Phụ trách: Bình, Bá Hưng, Khải", s8_notes
    )
    s8_headers = ["Trụ cột Công nghệ", "Bản chất Vật lý & Thông số Chuẩn hóa (x = 2)", "Yêu cầu Kỹ thuật Đặt ra"]
    s8_data = [
        [
            "**1. Chuỗi động học & Tải con lắc**\n*(Hình 3.1)*",
            "• Chuỗi cơ khí: **ĐC KĐB ➔ Khớp nối (Phanh cơ) ➔ Hộp số 3 cấp (η=0.96) ➔ Bánh xe (d=0.25m)**.\n• Khối lượng: **m_xc = 1,800 kg** + treo cáp **12,444 kg** ⟹ **M_Σ = 14,244 kg** (không tải **2,022 kg**), cáp **h ≤ 12m**.",
            "Thắng lực cản **F_c.đầy ≈ 27.95 kN**; kháng biến thiên quán tính **7.04 lần**."
        ],
        [
            "**2. 4 Đại lượng & S-Curve 7 pha**\n*(Hình 3.2)*",
            "• Vận tốc: **v_max = 0.12 m/s**; cấp bò **v_creep = 0.030÷0.036 m/s** (**D ≥ 10:1, e_xl ≤ 5%, M_p ≤ 10%**).\n• Gia tốc & Độ giật: **|a(t)| ≤ 0.50 m/s²**, **|ρ(t)| ≤ 2.00 m/s³**; dừng khóa phanh tại **v = 0 m/s**.",
            "Tích hợp **Bộ tạo quỹ đạo S-Curve 7 đoạn** (**a(t)** hình thang liên tục, **ρ(t)** hữu hạn)."
        ],
        [
            "**3. Chế độ S3 & 4 Góc phần tư**\n*(Hình 3.3)*",
            "• Phụ tải phản kháng + quán tính lớn, chế độ ngắn hạn lặp lại **S3—40%** (`IEC 60034-1`).\n• **Góc I, III:** Động cơ kéo Tiến/Lùi; **Góc II, IV:** Máy phát hãm tái sinh khối tải **14,244 kg**.",
            "Trang bị **Braking Chopper + R_h** giữ **U_dc < 780V**; ĐC chuyên dụng S3 (**k_dt ∈ [1.2; 1.5]**)."
        ]
    ]
    add_table(s8, 0.34, 1.44, 6.85, 5.32, s8_headers, s8_data,
              col_widths=[1.65, 3.15, 2.05], highlight_rows=[1, 2], font_size_header=12.0, font_size_cell=11.0)
    add_embedded_image_card(
        s8, 7.32, 1.44, 2.78, 2.52,
        os.path.join(media_dir, "mota_s15_sh3.jpg"),
        "Hình 3.1. Chuỗi động học & cáp l ≤ 12m"
    )
    add_embedded_image_card(
        s8, 10.20, 1.44, 2.79, 2.52,
        os.path.join(media_dir, "mota_s16_sh3.jpg"),
        "Hình 3.2. Quỹ đạo S-curve 7 pha"
    )
    add_embedded_image_card(
        s8, 7.32, 4.08, 5.67, 2.68,
        os.path.join(media_dir, "mota_s17_sh3.jpg"),
        "Hình 3.3. Đặc tính 4 góc phần tư (Góc I, III Kéo & Góc II, IV Hãm xả qua R_h)"
    )

    # --------------------------------------------------------------------------
    # SLIDE 09: PHẦN 3 (TECH GAPS) - 7 KHOẢNG TRỐNG CÔNG NGHỆ (GAP-01..07)
    # --------------------------------------------------------------------------
    s9_notes = (
        "[Pha Analyze — 7 Khoảng trống Công nghệ GAP-01..07 — 75s]: Slide 9 đối chiếu 9 Case Studies với đặc thù đề bài x = 2 để chỉ ra 7 Tech Gaps: "
        "• GAP-01 (Quy luật tỷ lệ công suất theo vận tốc): Tại sao tải của nhóm nặng 14,244 kg mà không chọn động cơ 15 kW như Shevchenko (CS-06, v=0.9 m/s) hay 30 kW như Feto (CS-02, v=0.25 m/s)? Vì vận tốc đề bài x=2 là v_max = 0.12 m/s (chậm hơn Shevchenko 7.5 lần). Công suất tĩnh P = F·v/η tỷ lệ thuận với vận tốc, nên công suất động cơ kéo ngang xe con sau hộp số 3 cấp chỉ thuộc dải 1.5 ÷ 3.7 kW (k_dt ∈ [1.20; 1.50]). "
        "• GAP-02: Biến tần U/f vòng hở bị sụt mô-men ở tần số thấp (<5 Hz) khi nhiệt S3 làm tăng R2 -> Cần RFOC + Encoder vòng kín. "
        "• GAP-03: Các bài báo học thuật bỏ qua phanh cơ thường đóng -> Bắt buộc sinh mô-men giữ 100÷150% M_đm tại 0 rpm trước khi mở phanh & khóa chéo v=0. "
        "• GAP-04 & GAP-05: Bang-Bang (ρ->∞) và Linear Ramp (lắc 23°) không dùng được cho cáp dài h=12m (T_p ≈ 6.95s) -> Bắt buộc dùng S-Curve 7 đoạn có thời gian giật t_j = a_max/ρ_max ≥ 0.25s. "
        "• GAP-06: Bỏ qua năng lượng hãm tái sinh 14,244 kg -> Cần Braking Chopper + Rh giữ U_dc < 780V. "
        "• GAP-07: CS-04/05 đòi lắp Camera/cảm biến góc lắc trên cáp -> Nhóm giải quyết chỉ bằng 01 Encoder trên trục ĐC + S-Curve (0 cảm biến trên cáp)."
    )
    s9 = add_hust_content_slide(
        prs,
        "3. MÔ TẢ NGUYÊN LÝ CÔNG NGHỆ | PHA A (ANALYZE): 7 KHOẢNG TRỐNG TECH GAPS",
        "Đối chiếu **9 Case Studies** với đề bài **x = 2** chỉ ra **7 Khoảng trống Công nghệ (GAP-01..07)** cần lấp đầy",
        "Slide 09/15", "Hồ sơ: BCA-QFD v1.0 (§4) | Phụ trách: Đông, Bình, Khải", s9_notes
    )
    s9_headers = ["Mã Gap", "Hạn chế / Lệch pha trong Case Study Gốc", "Đặc thù Đề x = 2 & Hướng Lấp đầy (Kaizen) của Nhóm 8.5-EMG", "Liên kết PRD"]
    s9_data = [
        ["**GAP-01 ★**", "`CS-06` chạy **v=0.9 m/s** chọn ĐC **15 kW**; `CS-02` chạy **0.25 m/s**; thiếu kiểm nghiệm S3.", "Đề **x=2** có **v_max = 0.12 m/s** (chậm hơn **7.5 lần**) ➔ Công suất ĐC sau hộp số 3 cấp chỉ **1.5 ÷ 3.7 kW** (**k_dt ∈ [1.20; 1.50]**).", "`PRD-PERM-01`\n`PRD-PERM-04`"],
        ["**GAP-02**", "Biến tần **U/f vòng hở** sụt mô-men ở tần số thấp (<5 Hz) khi nhiệt làm tăng **R_2**.", "Chạy ổn định cấp bò **v_creep = 0.030÷0.036 m/s** (**D ≥ 10:1, e_xl ≤ 5%**) dưới tải đổi **7.04×** ➔ Cần **RFOC + Encoder**.", "`PRD-FUNC-02`\n`PRD-PERM-02`"],
        ["**GAP-03**", "Các bài báo (`CS-01,04,05`) bỏ qua trình tự **phanh cơ thường đóng** & khóa chéo.", "Sinh **mô-men giữ 100%÷150% M_đm tại 0 rpm** trước khi mở phanh; khóa phanh tại **v = 0 m/s** & cấm đảo chiều khi **v ≠ 0**.", "`PRD-FUNC-01`\n`PRD-FUNC-04`"],
        ["**GAP-04 ★**", "`CS-01` dùng *Bang-Bang* (**ρ ➔ ∞**); `CS-04` dùng *Linear Ramp* làm tải lắc **23°**.", "Đề **x=2** khóa cứng **|a(t)| ≤ 0.50 m/s²** và **|ρ(t)| ≤ 2.00 m/s³** ➔ Thiết kế **Bộ tạo quỹ đạo S-Curve 7 đoạn** liên tục.", "`PRD-FUNC-02`\n`PRD-PERM-03`"],
        ["**GAP-05**", "Đa số bài báo xét cáp ngắn (1÷5m); cáp **h = 12 m** có chu kỳ **T_p ≈ 6.95 s** dễ cộng hưởng.", "Làm mềm sườn gia tốc với thời gian chuyển tiếp **t_j = a_max/ρ_max ≥ 0.25 s** cắt nguồn kích thích xuống cáp **12 m**.", "`PRD-PERM-03`"],
        ["**GAP-06**", "Mô hình học thuật lý tưởng hóa nguồn DC hằng số, bỏ qua động năng trả ngược.", "Ở **Góc II & IV**, động năng **14,244 kg** dội về DC-Link ➔ Tính chọn **Braking Chopper + R_h** giữ **U_dc(t) < 780 V DC**.", "`PRD-FUNC-03`"],
        ["**GAP-07**", "`CS-04,05` đòi lắp **Camera / cảm biến góc lắc θ** trên cáp — dễ hỏng trong bụi xưởng.", "Tuân thủ SOW: Đạt êm và chính xác **chỉ bằng 01 Encoder trục ĐC + S-Curve 7 đoạn** (**0 cảm biến trên cáp treo**).", "`PRD-FUNC-02`\n`QCD-C02`"]
    ]
    add_table(s9, 0.34, 1.44, 12.65, 5.32, s9_headers, s9_data,
              col_widths=[1.30, 3.80, 5.85, 1.70], highlight_rows=[0, 3], font_size_header=12.5, font_size_cell=11.0)

    # --------------------------------------------------------------------------
    # SLIDE 10: PHẦN 4 (SOW) - WBS 4 GIAI ĐOẠN, 5 CDRL & 7 CHỈ TIÊU QCD
    # --------------------------------------------------------------------------
    s10_notes = (
        "[SOW v1.0 — Hợp nhất Slides 18–22 báo cáo tuần & Nâng cấp chuẩn NASA Appendix P — 75s]: "
        "Slide 10 cô đọng toàn bộ 5 slide SOW rời rạc của báo cáo hàng tuần (Slides 18–22) và nâng cấp lên chuẩn NASA SE Handbook Appendix P. "
        "Ở trên là 4 giai đoạn triển khai kỹ thuật (Động lực học & đồ thị S3 -> Tính chọn phần lực BOM -> Thiết kế điều khiển RFOC/PI/S-Curve -> Mô phỏng Simulink 14 tham số). "
        "Ở dưới là bảng 7 chỉ tiêu nghiệm thu định lượng Quality – Cost – Delivery (QCD-Q01..D01) gắn liền với 5 bộ hồ sơ bàn giao (CDRL-01..05), "
        "khắc phục hoàn toàn lỗi viết tiêu chí định tính ở Slide 22 cũ. Đặc biệt QCD-C01 khóa cả biên dưới lẫn biên trên của hệ số dự trữ nhiệt 1.20 ≤ k_dt ≤ 1.50 (Right-Sizing)."
    )
    s10 = add_hust_content_slide(
        prs,
        "4. PHẠM VI CÔNG VIỆC TRIỂN KHAI (SOW) | SOW-0.3: WBS, CDRL & 7 CHỈ TIÊU QCD",
        "**SOW v1.0** khóa rõ ranh giới Phần lực/Điều khiển, **4 giai đoạn triển khai**, **5 bộ CDRL** và **7 mục tiêu QCD** định lượng",
        "Slide 10/15 | Backup: [B0-5]", "Hồ sơ: SOW v1.0 (§1–§3) & Slide 18–22 | Phụ trách: Đông & Trung", s10_notes
    )
    add_card(
        s10, 0.34, 1.42, 12.65, 0.62, "",
        "**Ranh giới 4 Giai đoạn (Slides 18–21 tuần):**  **GĐ 1:** Tính Fc, Mqđ, Jqđ & đồ thị S3-40%  |  **GĐ 2:** Chọn ĐC KĐB, Biến tần, Rh, Hộp số, Phanh (`BOM`)\n**GĐ 3:** Thiết kế RFOC, 2 vòng PI (`MO/SO`), Encoder, Logic & S-Curve  |  **GĐ 4:** Tính 14 tham số ĐC & kiểm nghiệm Simulink *(Loại trừ: Không tính dầm/cáp nâng)*.",
        bg_color=C_LIGHT_BG, border_color=C_NAVY, font_size_body=10.5
    )
    s10_headers = ["Mã QCD", "Hạng mục Nghiệm thu (Quality – Cost – Delivery)", "Ngưỡng Đo lường Định lượng Khóa Cứng trong SOW v1.0", "Hồ sơ Bàn giao (CDRL-01..05)"]
    s10_data = [
        ["**QCD-Q01**", "Chất lượng Hồ sơ SE & Độ phủ Truy xuất", "**100% (8/8 mã)** PRD-FUNC/PERM sang SRS & DVP&R L0; **0 yêu cầu mồ côi**.", "**CDRL-01:** Hồ sơ SE (`PRD, SOW, BCA/HoQ/ICE, SRS, RTM, DVP&R`)."],
        ["**QCD-Q02**", "Chất lượng Định cỡ Phần lực (**S3—40%**)", "Kéo đủ **14,244 kg & 2,022 kg**; dự trữ nhiệt **k_dt ≥ 1.20**; quá tải **λ_max ≥ 2.0**.", "**CDRL-02:** Bản thuyết minh tính toán & File `.m / .xlsx`."],
        ["**QCD-Q03**", "Chất lượng Động học & Chống lắc tải", "Đạt **v_max=0.12 m/s, e_xl ≤ 5%, M_p ≤ 10%, |a| ≤ 0.5 m/s², |ρ| ≤ 2.0 m/s³**.", "**CDRL-03:** Bản vẽ Kỹ thuật (`Boundary, P-Diagram, SAD/ICD, Mạch lực`)."],
        ["**QCD-Q04**", "Chất lượng Vận hành 4 Góc phần tư & Phanh", "Bò ổn định **25%÷30% v_max (D ≥ 10:1)**; áp **U_dc < 780V**; trôi phanh **= 0 m**.", "**CDRL-04:** Danh mục Thiết bị & Vật tư (`BOM` mã hiệu, hãng)."],
        ["**QCD-C01 ★**", "Chi phí Kỹ thuật — Định cỡ Kinh tế (*Right-Sizing*)", "Khóa biên trên hệ số dự trữ công suất **1.20 ≤ k_dt ≤ 1.50** (cấm chọn vọt cấp).", "**CDRL-05:** Mô hình `Simulink (.slx)`, Báo cáo `DVP&R` & Slide."],
        ["**QCD-C02**", "Chi phí Nỗ lực — Giới hạn Vòng lặp Mẫu EVT", "Tối đa **≤ 2 vòng lặp** tinh chỉnh mô hình Simulink; chỉ dùng **01 Encoder**.", "**Mốc Giữa kỳ (Tuần 10–12):** Đóng gói Khối 0, 1, 2 (`MCR, SRR, PDR`)."],
        ["**QCD-D01**", "Tiến độ Bàn giao (*On-Time Delivery*)", "Hoàn thành **100% (18/18 gói SOW-0.1..5.3)** và nộp đủ **5 bộ CDRL** đúng hạn.", "**Mốc Cuối kỳ (Tuần 15–16):** Đóng gói Khối 3, 4, 5 (`CDR, TRR, SIR, SAR`)."]
    ]
    add_table(s10, 0.34, 2.12, 12.65, 4.65, s10_headers, s10_data,
              col_widths=[1.30, 3.35, 4.35, 3.65], highlight_rows=[4], font_size_header=12.0, font_size_cell=11.0)

    # --------------------------------------------------------------------------
    # SLIDE 11: PHẦN 5 (QFD / HoQ) - NGÔI NHÀ CHẤT LƯỢNG (HoQ 8×8)
    # --------------------------------------------------------------------------
    s11_notes = (
        "[Pha Improve — Ngôi nhà Chất lượng HoQ 8×8 (NASA SE Toolbox §7.12) — 75s]: "
        "Làm sao chuyển từ 8 mong muốn của khách hàng (WHATs: PRD-FUNC/PERM) sang các thông số kỹ thuật (HOWs) để chấm điểm phương án khách quan? "
        "Nhóm lập ma trận Ngôi nhà Chất lượng HoQ 8×8 theo thang điểm tương quan chuẩn {9 (Mạnh), 3 (Trung bình), 1 (Yếu), 0 (Không)} (bảng 8×8 chi tiết tại Slide Backup B0-3). "
        "Kết quả xếp hạng Pareto chỉ rõ Top 3 đặc tính kỹ thuật quyết định: "
        "Hạng 1 là EC-01 (Điều khiển tách kênh độc lập Từ thông Ψ_r – Mô-men M_e trên 4 góc phần tư, S_1 = 238 điểm, w_1 = 22.30%); "
        "Hạng 2 là EC-02 (Độ chính xác khép kín vòng tốc độ dưới tải đổi 7.04 lần & nhiệt R2, S_2 = 159 điểm, w_2 = 14.90%); "
        "Hạng 3 là EC-08 (Tối giản 0 cảm biến trên cáp & chuẩn hóa Simulink, S_8 = 125 điểm, w_8 = 11.67%). "
        "Bộ trọng số w_j (%) này được truyền thẳng sang tính cột Impact (I) của ma trận quyết định ICE ở Slide 12."
    )
    s11 = add_hust_content_slide(
        prs,
        "5. TRIỂN KHAI QFD, HOQ & QUYẾT ĐỊNH ICE | PHA I (IMPROVE): NGÔI NHÀ CHẤT LƯỢNG",
        "Ngôi nhà Chất lượng (**HoQ 8×8**) dịch **8 yêu cầu PRD** sang **8 Đặc tính Kỹ thuật (EC-01..08)** có trọng số Pareto",
        "Slide 11/15 | Backup: [B0-3]", "Hồ sơ: BCA-QFD v1.0 (§5) | Phụ trách: Đông & Trung", s11_notes
    )
    add_card(
        s11, 0.34, 1.42, 12.65, 0.44, "",
        "**Công thức Trọng số HoQ (NASA SE Toolbox §7.12):**     **S_j = Σ (d_i · r_ij)**   *(với r_ij ∈ {0, 1, 3, 9})*     ⟹     **w_j (%) = [ S_j / Σ S_k ] × 100%**   *(Σ S_k = 1,069 điểm)*",
        bg_color=C_LIGHT_BG, border_color=C_NAVY, font_size_body=12.0
    )
    s11_headers = ["Hạng Pareto", "Mã HOWs", "Tên Đặc tính Kỹ thuật Hệ thống (Engineering Characteristics)", "Hướng & Ngưỡng Đích Kỹ thuật (Trần nhà HoQ)", "Điểm S_j", "Trọng số w_j"]
    s11_data = [
        ["**Hạng 1 ★**", "**EC-01**", "Điều khiển **tách kênh độc lập Từ thông (Ψ_r) – Mô-men (M_e)** trên 4 góc", "**(↑)** Đáp ứng mô-men tức thời **< 10 ms**", "**238**", "**22.30%**"],
        ["**Hạng 2 ★**", "**EC-02**", "Độ chính xác **khép kín vòng tốc độ** dưới tải đổi **7.04×** & nhiệt **R_2**", "**(↓)** Sai lệch tĩnh **e_xl ≤ 5.0%**, vọt lố **M_p ≤ 10.0%**", "**159**", "**14.90%**"],
        ["**Hạng 3 ★**", "**EC-08**", "Độ **tối giản cảm biến ngoài** & Mức chuẩn hóa trên MATLAB/Simulink", "**(↓)** **0 cảm biến trên cáp**; chuẩn hóa **≤ 2 vòng lặp**", "**125**", "**11.67%**"],
        ["**Hạng 4**", "**EC-05**", "Năng lực **băm xung & tiêu tán công suất hãm tái sinh** trên DC-Link", "**(O)** Giữ điện áp DC-Link **U_dc(t) < 780 V DC**", "122", "11.41%"],
        ["**Hạng 5**", "**EC-04**", "Bậc liên tục của **Bộ tạo quỹ đạo tốc độ** (Giới hạn đạo hàm bậc 1 & 2)", "**(O)** **S-Curve 7 đoạn:** **|a| ≤ 0.50 m/s², |ρ| ≤ 2.00 m/s³**", "121", "11.32%"],
        ["**Hạng 6**", "**EC-06**", "Khả năng chịu **quá tải mô-men khởi động** & Dự trữ nhiệt chế độ **S3**", "**(↑)** **λ_max ≥ 2.0**; dự trữ nhiệt **k_dt ∈ [1.20; 1.50]**", "108", "10.10%"],
        ["**Hạng 6**", "**EC-07**", "**Dải điều chỉnh tốc độ ổn định mô-men** (D = ω_max/ω_min) cho cấp bò", "**(↑)** **D ≥ 10:1** (**v_creep = 0.030 ÷ 0.036 m/s**)", "108", "10.10%"],
        ["**Hạng 8**", "**EC-03**", "Khả năng **sinh mô-men giữ tải tại tốc độ 0 rpm** (*Zero-Speed Holding*)", "**(↑)** Đạt **100% ÷ 150% M_đm tại 0 rpm** trước mở phanh", "88", "8.19%"]
    ]
    add_table(s11, 0.34, 1.92, 12.65, 4.18, s11_headers, s11_data,
              col_widths=[1.25, 1.15, 4.55, 3.70, 0.95, 1.05], highlight_rows=[0, 1, 2], font_size_header=12.0, font_size_cell=11.0)
    add_card(
        s11, 0.34, 6.18, 12.65, 0.58, "",
        "**Hóa giải Mâu thuẫn trên Mái nhà HoQ (Roof Trade-offs):** **EC-04** (S-Curve làm mềm gia tốc) mâu thuẫn nhẹ **(-)** với thời gian tăng tốc, và **EC-08** (0 cảm biến cáp) mâu thuẫn với yêu cầu dập lắc ➔ Hóa giải bằng cách chọn thời gian giật tối ưu **t_j = a_max/ρ_max = 0.25 s** kết hợp vòng kín **EC-01 + EC-02**.",
        bg_color=C_CARD_BG, border_color=C_BLUE, font_size_body=10.5
    )

    # --------------------------------------------------------------------------
    # SLIDE 12: PHẦN 5 (MA TRẬN ICE) - CHỐT PHƯƠNG ÁN SOLUTION C (812/1000)
    # --------------------------------------------------------------------------
    s12_notes = (
        "[Ma trận Quyết định Đa tiêu chí ICE — Chốt Solution C đạt 812/1000 điểm, TRL 2 — 90s]: "
        "Từ 8 đặc tính kỹ thuật EC-01..08 của HoQ, nhóm lập Bảng Hình thái học (Morphological Box tại Slide Backup B0-4) để tổ hợp thành 4 phương án ứng viên (Solution A, B, C, D) "
        "và chấm điểm khách quan bằng ma trận ICE (Impact – Confidence – Ease), trong đó điểm Impact I = Σ(w_j · Score_j) tích hợp trực tiếp trọng số HoQ. "
        "• Solution A (Biến tần U/f vòng hở + Linear Ramp): đạt 192/1000 -> LOẠI vì không tách kênh từ thông - mô-men, sụt áp vùng bò và Linear Ramp gây lắc 23° (CS-04). "
        "• Solution B (Sensorless Vector + S-Curve): đạt 385/1000 -> LOẠI vì khi nhiệt chu kỳ S3 làm tăng điện trở rotor R2, bộ quan sát tốc độ bị trôi ở ω -> 0, không giữ nổi tải 14,244 kg lúc nhả phanh cơ. "
        "• Solution D (FOC + Encoder + Camera/Fuzzy đo góc lắc cáp): đạt 331/1000 -> LOẠI vì vi phạm ràng buộc SOW & GAP-07 (phải lắp cảm biến quang học trên dây cáp 12m dễ bám bụi nhà xưởng). "
        "• Solution C (ĐC KĐB S3 + Biến tần Vector RFOC + 01 Encoder vòng kín + Bộ tạo quỹ đạo S-Curve 7 đoạn + Braking Chopper Rh): đạt điểm cao nhất tuyệt đối ICE_avg = 9.33/10 và ICE_prod = 812/1000 -> CHỌN LÀM BASELINE (TRL 2)."
    )
    s12 = add_hust_content_slide(
        prs,
        "5. TRIỂN KHAI QFD, HOQ & QUYẾT ĐỊNH ICE | PHA I (IMPROVE): MA TRẬN ICE",
        "Đánh giá đa tiêu chí **ICE (tích hợp trọng số HoQ)** chốt chọn **Solution C** đạt điểm cao nhất (**812/1000, TRL 2**)",
        "Slide 12/15 | Backup: [B0-4]", "Hồ sơ: BCA-QFD v1.0 (§6, §7) | Phụ trách: CFT & Đông (A)", s12_notes
    )
    add_chevron_flow(
        s12, 0.34, 1.42, 12.65, 0.46,
        [
            "1. Trọng số HoQ 8×8\n(8 Đặc tính EC-01..08)",
            "2. Bảng Hình thái học\n(Morphological Box B0-4)",
            "3. Tổ hợp 4 Phương án\n(Solutions A, B, C, D)",
            "4. Chấm Ma trận ICE\n(I = Σ w_j·Score_j, C, E)",
            "★ CHỐT SOLUTION C ★\n(812/1000 Điểm — TRL 2)"
        ],
        active_idx=4, font_size=10.5
    )
    s12_headers = ["Phương án Cấu hình Hệ Truyền động (Từ Bảng Hình thái học B0-4)", "Điểm I (Impact)", "Điểm C (Conf.)", "Điểm E (Ease)", "ICE_avg (/10)", "ICE_prod (/1000)", "Quyết định tại Cổng MCR & Lý giải Kỹ thuật Cốt lõi"]
    s12_data = [
        [
            "**Solution A:** ĐC KĐB + **Biến tần U/f (Vòng hở)** + Dốc tuyến tính *Linear Ramp*",
            "3.55", "6.00", "9.00", "6.18", "192",
            "**LOẠI:** Không tách kênh Ψ_r–M_e; sụt mô-men vùng bò; *Linear Ramp* gây lắc **23°** (`CS-04`)."
        ],
        [
            "**Solution B:** ĐC KĐB + **Sensorless Vector** (Ước lượng ω) + S-Curve 7 đoạn",
            "6.87", "7.00", "8.00", "7.29", "385",
            "**LOẠI:** Khi nhiệt chu kỳ S3 làm tăng **R_2**, bộ quan sát trôi ở **ω ➔ 0**, không giữ nổi tải lúc mở phanh."
        ],
        [
            "**Solution C ★ (CHỌN):** ĐC KĐB S3 + **Vector RFOC + 01 Encoder** + **S-Curve 7 đoạn** + **Chopper R_h**",
            "**9.55**", "**9.50**", "**8.95**", "**9.33 / 10**", "**812 / 1000**",
            "**CHỌN LÀM BASELINE (TRL 2):** Lấp đầy **7/7 Gaps**; giữ **150% M_đm tại 0 rpm**; chuẩn **Demag & KPI 2024**."
        ],
        [
            "**Solution D:** ĐC KĐB + Vector RFOC + Encoder + **Điều khiển Mờ / Camera đo góc lắc θ**",
            "9.80", "7.50", "4.50", "7.27", "331",
            "**LOẠI:** Vi phạm ràng buộc **SOW & GAP-07** (phải lắp cảm biến quang học trên dây cáp treo **12 m**)."
        ]
    ]
    add_table(s12, 0.34, 1.98, 12.65, 4.78, s12_headers, s12_data,
              col_widths=[3.20, 1.05, 1.05, 1.05, 1.20, 1.30, 3.80], highlight_rows=[2], font_size_header=12.0, font_size_cell=11.0)

    # --------------------------------------------------------------------------
    # SLIDE 13: PHẦN 5 (KIẾN TRÚC SOLUTION C) - NHÚNG 2 SƠ ĐỒ DRAW.IO 300 DPI CHUẨN IEC 61800-2 & RFOC
    # --------------------------------------------------------------------------
    s13_notes = (
        "[Kiến trúc Phương án Chọn Solution C — 2 Sơ đồ Chuẩn IEC 61800-2 & RFOC kết xuất trực tiếp từ Draw.io 300 DPI — 90s]: "
        "Tại Mục 8 của báo cáo BCA-QFD v1.0, nhóm thiết lập 2 Sơ đồ Cấu trúc Hệ truyền động Tiêu chuẩn cho Solution C bằng công cụ Draw.io (.drawio): "
        "• Sơ đồ 1 (Khung trái — 03_Kien_Truc_PDS_IEC_61800_2_Solution_C.drawio): Tách biệt rạch ròi Luồng công suất điện - cơ (mũi tên đỏ nét đậm: Lưới 3 pha 380V±10% -> MCCB/MC -> Chỉnh lưu -> Thanh cái DC-Link <780V -> Nghịch lưu IGBT SVPWM 4 góc phần tư -> Động cơ KĐB 3 pha S3-40% -> Hộp giảm tốc 3 cấp η=0.96 -> Bánh xe d=0.25m kéo tải M_Σ=14,244 kg) "
        "với Nhánh tiêu tán năng lượng hãm tái sinh (Braking Chopper + Điện trở xả hãm Rh đấu trên DC-Link) và Luồng tín hiệu điều khiển / phản hồi (mũi tên xanh nét đứt: 01 Pulse Encoder đo ω thực -> Khối điều khiển CU -> phối hợp Phanh cơ thường đóng tại 0 rpm). "
        "• Sơ đồ 2 (Khung phải — 04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C.drawio): "
        "Lệnh Tiến/Lùi & Nhanh/Bò đi qua Khối Logic khóa chéo (chỉ đảo chiều khi v=0) và Bộ tạo quỹ đạo S-Curve 7 đoạn (kẹp |a|≤0.5 m/s², |ρ|≤2.0 m/s³) tạo lượng đặt ω*(t) trơn đưa vào mạch vòng ngoài PI tốc độ (tổng hợp theo chuẩn Tối ưu Đối xứng — SO) "
        "và 2 mạch vòng trong PI dòng điện i_sq, i_sd (tổng hợp theo chuẩn Tối ưu Module — MO), đảm bảo tách kênh hoàn toàn từ thông và mô-men."
    )
    s13 = add_hust_content_slide(
        prs,
        "5. KIẾN TRÚC PHƯƠNG ÁN CHỌN (SOLUTION C) | SƠ ĐỒ CHUẨN IEC 61800-2 & RFOC",
        "**Solution C** được chuẩn hóa bằng **2 sơ đồ khối Draw.io (300 DPI)**: **Kiến trúc PDS (IEC 61800-2)** & **3 mạch vòng RFOC + S-Curve**",
        "Slide 13/15", "Hồ sơ: BCA-QFD v1.0 (§8.1, §8.2) | File gốc: SE_Hoc/drawio/03 & 04.drawio", s13_notes
    )

    img_drawio_03 = os.path.join(media_dir, "drawio_03_pds_iec61800.png")
    img_drawio_04 = os.path.join(media_dir, "drawio_04_rfoc_scurve.png")

    add_embedded_image_card(
        s13, left=0.34, top=1.40, width=6.24, height=4.18,
        img_path=img_drawio_03,
        caption="Sơ đồ 1 (Draw.io 03): Kiến trúc Phân lớp Hệ truyền động (PDS) chuẩn IEC 61800-2",
        border_color=C_NAVY
    )
    add_embedded_image_card(
        s13, left=6.72, top=1.40, width=6.27, height=4.18,
        img_path=img_drawio_04,
        caption="Sơ đồ 2 (Draw.io 04): Cấu trúc Điều khiển Vector RFOC + S-Curve 7 đoạn + Phanh 0 rpm",
        border_color=C_GREEN
    )

    add_card(
        s13, left=0.34, top=5.64, width=6.24, height=1.14,
        title="Nhánh 1 — Luồng Công suất 4Q, Xả hãm Chopper R_h & Phối hợp Phanh 0 rpm:",
        body_lines=[
            "• **Hãm tái sinh Góc II & IV:** Bộ băm xung **Braking Chopper + R_h** giữ cứng **U_dc(t) < 780 V DC**.",
            "• **Bắt tay Phanh cơ tại 0 rpm:** Bơm **i_sd, i_sq** dựng **M_hold = 100÷150% M_đm** trước mở phanh (**0 m trôi**)."
        ],
        bg_color=C_LIGHT_BG, border_color=C_NAVY, title_color=C_NAVY, font_size_title=10.5, font_size_body=9.6
    )
    add_card(
        s13, left=6.72, top=5.64, width=6.27, height=1.14,
        title="Nhánh 2 — Tách kênh Từ thông / Mô-men (RFOC) & Kháng Nhiễu Tải 7.04× (KPI 2024):",
        body_lines=[
            "• **2 Vòng PI dòng i_sq, i_sd (MO)** + **1 Vòng PI tốc độ (SO)** + **S-Curve (|a|≤0.5, |ρ|≤2.0)**.",
            "• **01 Pulse Encoder** phản hồi **ω(t)** thực, giữ cứng tốc độ bò **v_creep = 0.030÷0.036 m/s (D ≥ 10:1)**."
        ],
        bg_color=C_PASS_BG, border_color=C_GREEN, title_color=C_GREEN, font_size_title=10.5, font_size_body=9.6
    )


    # --------------------------------------------------------------------------
    # SLIDE 14: PHẦN 6 (PHA CONTROL & ĐÓNG CỔNG MCR) - SỔ 5 RỦI RO RRM & CHECKLIST
    # --------------------------------------------------------------------------
    s14_notes = (
        "[Pha Control — Sổ 5 Rủi ro RRM-01..05 & Checklist Đóng Cổng 1 MCR — 75s]: "
        "Slide 14 tổng kết Pha C (Control) với Sổ đăng ký 5 rủi ro kỹ thuật và tiến độ trọng yếu (RRM-01..05) cùng bảng đối chiếu nghiệm thu Cổng 1 (MCR). "
        "Toàn bộ 4 nhóm tiêu chí bắt buộc của FLOW_REVIEW.md (§5.1) và NASA/SP-2007-6105 Rev 1 (Table 6.7-4) đều đã hoàn thành 100% (PASS): "
        "(1) Tổ chức CFT & RACI hợp lệ (SOW-0.1); "
        "(2) BCA, 9 Case Studies, 7 Tech Gaps, HoQ 8×8 & ICE chốt Solution C đạt TRL 2 (SOW-0.2); "
        "(3) PRD v3.0 & SOW v1.0 khóa cứng 7 chỉ tiêu QCD đo được (SOW-0.3); "
        "(4) Sổ rủi ro RRM nhận diện đủ ≥ 5 rủi ro có biện pháp kiểm soát định lượng. "
        "Nhóm kính trình Thầy phê duyệt đóng băng Baseline Khối 0 để chính thức mở khóa sang Khối 1 — Yêu cầu Hệ thống (Cổng SRR-EVT)."
    )
    s14 = add_hust_content_slide(
        prs,
        "6. QUẢN TRỊ RỦI RO (RRM) & CHECKLIST NGHIỆM THU CỔNG 1 (MCR)",
        "Sổ rủi ro **RRM khóa đủ 5 nguy cơ trọng yếu**; hồ sơ Khối 0 **đạt 100% tiêu chí Cổng MCR (PASS ➔ Mở Khối 1)**",
        "Slide 14/15", "Hồ sơ: BCA-QFD v1.0 (§8.4) | Thẩm quyền duyệt: TS. Nguyễn Duy Đỉnh", s14_notes
    )
    s14_headers = ["Mã RRM", "Tên Rủi ro Kỹ thuật / Tiến độ (≥ 5 Rủi ro)", "Mức độ", "Biện pháp Phòng ngừa & Cơ chế Kiểm soát (Solution C)", "Chủ sở hữu"]
    s14_data = [
        ["**RRM-01**", "Văng lắc tải **12,222 kg** ở cáp **h = 12 m** (**ω_p ≈ 0.904 rad/s**) & sốc hộp số", "**CAO**", "Dùng **Bộ tạo quỹ đạo S-Curve 7 đoạn** giới hạn cứng **|a(t)| ≤ 0.50 m/s²** và **|ρ(t)| ≤ 2.00 m/s³**.", "Khải & Bá Hưng"],
        ["**RRM-02**", "Quá áp thanh cái **DC-Link** làm nổ tụ / cắt lỗi biến tần khi hãm **14,244 kg**", "**CAO**", "Tích hợp **Braking Chopper + Điện trở xả hãm R_h** tự động băm xung giữ **U_dc(t) < 780 V DC**.", "Đặng Nguyên Bình"],
        ["**RRM-03**", "Trôi tải, giật cục lúc mở/đóng phanh cơ hoặc xoắn trục do đảo chiều khi **v ≠ 0**", "**CAO**", "**RFOC + Encoder** sinh mô-men giữ **100÷150% M_đm tại 0 rpm** trước mở phanh; **khóa chéo v=0**.", "Bá Hưng & Khải"],
        ["**RRM-04**", "Quá nhiệt cháy cuộn dây ĐC ở chế độ **S3—40%** hoặc chọn dư công suất lãng phí", "TRUNG BÌNH", "Tính công suất đẳng trị nhiệt **P_đt** (`IEC 60034-1`), khóa **k_dt ∈ [1.20; 1.50]** & **λ_max ≥ 2.0**.", "Đặng Nguyên Bình"],
        ["**RRM-05**", "Trễ tiến độ ghép nối mô hình & **Sai số gai đạo hàm độ giật ρ(t)** trên Simulink", "TRUNG BÌNH", "Khóa sớm ICD; quy định bước giải **T_s ≤ 10⁻⁴ s** và bộ lọc thực tế **G_d(s) = s/(T_f·s + 1)**.", "Đông & Văn Hưng"]
    ]
    add_table(s14, 0.34, 1.44, 12.65, 3.85, s14_headers, s14_data,
              col_widths=[1.25, 4.10, 1.25, 4.45, 1.60], highlight_rows=[0, 1, 2], font_size_header=12.0, font_size_cell=11.0)
    add_card(
        s14, 0.34, 5.38, 12.65, 1.38,
        "KẾT LUẬN ĐỐI CHIẾU CHECKLIST NGHIỆM THU CỔNG 1 (MCR — Thẩm quyền: CTO / GVHD TS. Nguyễn Duy Đỉnh):",
        "• **(1) SOW-0.1:** Tổ chức CFT 6 thành viên & Ma trận RACI hợp lệ ✅     |     • **(2) SOW-0.2:** BCA, 9 Case Studies, HoQ 8×8 & ICE chốt **Solution C (812/1000, TRL 2)** ✅\n"
        "• **(3) SOW-0.3:** PRD v3.0 (8 mã In-Scope) & SOW v1.0 (7 chỉ tiêu QCD đo được) ✅     |     • **(4) Pha Control:** Sổ rủi ro RRM nhận diện đủ **5/5 rủi ro có đối sách định lượng** ✅\n"
        "⟹ **QUYẾT ĐỊNH CỔNG 1 (MCR): ĐẠT (PASS) — ĐIỀU LỆ / SOW CÓ HIỆU LỰC — CHÍNH THỨC MỞ KHÓA KHỐI 1 (CỔNG 2: SRR-EVT)**",
        bg_color=C_PASS_BG, border_color=C_GREEN, title_color=C_GREEN, font_size_title=12.0, font_size_body=11.0
    )

    # --------------------------------------------------------------------------
    # SLIDE 15: TÀI LIỆU THAM KHẢO & THANK YOU ! (slideLayout4 - index 3)
    # --------------------------------------------------------------------------
    s15_layout = prs.slide_layouts[3]
    s15 = prs.slides.add_slide(s15_layout)
    clear_placeholders(s15)
    s15.notes_slide.notes_text_frame.text = (
        "Trên đây là toàn bộ báo cáo tiến độ và hồ sơ xét duyệt Cổng 1 (MCR) của Nhóm 8.5-EMG cho Khối 0 (Đề x = 2). "
        "Phía sau slide này, nhóm đã chuẩn bị sẵn 7 Slide Phụ lục Phòng thủ (Backup B0-1 đến B0-7) chứa toàn bộ bảng dữ liệu gốc và lưu đồ Draw.io "
        "để phục vụ phiên hỏi đáp. Chúng em xin chân thành cảm ơn Thầy và các bạn đã lắng nghe!"
    )

    ref_box = s15.shapes.add_textbox(Inches(5.05), Inches(0.40), Inches(8.00), Inches(3.35))
    tf_ref = ref_box.text_frame
    tf_ref.word_wrap = True
    p0 = tf_ref.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "TÀI LIỆU THAM KHẢO CHÍNH (REFERENCES — KHỐI 0 MCR):"
    r0.font.name = FONT_MAIN
    r0.font.size = Pt(13.5)
    r0.font.bold = True
    r0.font.color.rgb = C_NAVY

    refs = [
        "1. NASA/SP-2016-6105 Rev 2 & NASA/SP-2007-6105 Rev 1 — NASA Systems Engineering Handbook (Table 6.7-4 & App. P).",
        "2. TCVN 4244:2005 — Thiết bị nâng — Thiết kế, chế tạo và kiểm tra kỹ thuật; IEC 61800-2:1998 & IEC 60034-1 (Chế độ nhiệt S3).",
        "3. Bùi Quốc Khánh, Nguyễn Văn Liễn, Nguyễn Thị Hiền — Cơ sở truyền động điện, NXB Khoa học và Kỹ thuật.",
        "4. Tsutomu Mita & Takashi Kanai (1979), 'Optimal Control of the Crane System Using the Maximum Speed of the Trolley', Trans. SICE.",
        "5. Petrus G. Feto, Wartono, Sutrisna (2025), 'Perencanaan Sistem Trolley Pada Overhead Travelling Crane 10 Ton', Jurnal ITNY.",
        "6. Serap Özhan Doğan (2023), 'Design and analysis of double girder overhead crane system', JRRAS, Elsevier.",
        "7. Y. O. Shevchenko (2024), Електропривод візка мостового крана з векторним керуванням, NTUU KPI, Kyiv.",
        "8. Demag Cranes (DR/EZDR 12.5t–20t), KG-Cranes / Sungdo (Double Girder Trolley 15t) & Yuantai Crane Catalogues."
    ]
    for ref_text in refs:
        p = tf_ref.add_paragraph()
        p.space_after = Pt(1.5)
        r = p.add_run()
        r.text = ref_text
        r.font.name = FONT_MAIN
        r.font.size = Pt(10.5)
        r.font.color.rgb = C_DARK_TEXT

    ty_box = s15.shapes.add_textbox(Inches(5.05), Inches(3.85), Inches(8.00), Inches(1.05))
    p_ty = ty_box.text_frame.paragraphs[0]
    p_ty.alignment = PP_ALIGN.CENTER
    r_ty = p_ty.add_run()
    r_ty.text = "THANK YOU !"
    r_ty.font.name = FONT_MAIN
    r_ty.font.size = Pt(52)
    r_ty.font.bold = True
    r_ty.font.color.rgb = C_CRIMSON

    q_box = s15.shapes.add_textbox(Inches(5.05), Inches(5.05), Inches(8.00), Inches(1.85))
    tf_q = q_box.text_frame
    tf_q.word_wrap = True
    p_q1 = tf_q.paragraphs[0]
    p_q1.alignment = PP_ALIGN.CENTER
    r_q1 = p_q1.add_run()
    r_q1.text = "KÍNH MỜI THẦY VÀ HỘI ĐỒNG ĐẶT CÂU HỎI PHẢN BIỆN CỔNG 1 (MCR)"
    r_q1.font.name = FONT_MAIN
    r_q1.font.size = Pt(15)
    r_q1.font.bold = True
    r_q1.font.color.rgb = C_NAVY

    p_q2 = tf_q.add_paragraph()
    p_q2.alignment = PP_ALIGN.CENTER
    r_q2 = p_q2.add_run()
    r_q2.text = (
        "\n► Hệ thống 7 Slide Phụ lục Phòng thủ (Backup Deck B0-1 .. B0-7):\n"
        "[B0-1: ConOps 6 pha] | [B0-2: Chi tiết 6 bài báo CS] | [B0-3: Ma trận HoQ 8×8 đầy đủ]\n"
        "[B0-4: Bảng Hình thái học] | [B0-5: 12 tiêu chí NASA App. P] | [B0-6: 11 mã Out-of-Scope] | [B0-7: Lưu đồ 6 Khối & V-Model]"
    )
    r_q2.font.name = FONT_MAIN
    r_q2.font.size = Pt(11.0)
    r_q2.font.color.rgb = C_MUTED

    # ==============================================================================
    # 4. HỆ THỐNG 7 SLIDE PHỤ LỤC PHÒNG THỦ (BACKUP B0-1 .. B0-7 — CÔ ĐỌNG 0% TRÀN)
    # ==============================================================================

    # SLIDE 16: BACKUP B0-1 (ConOps 6 pha)
    s16 = add_hust_content_slide(
        prs,
        "BACKUP B0-1 | KỊCH BẢN VẬN HÀNH CONOPS 6 PHA TRÊN 4 GÓC PHẦN TƯ (PRD §2.2)",
        "Chu trình vận hành **ConOps chế độ S3—40%** gồm **6 pha liên tiếp** hoạt động trên đủ **4 góc phần tư (ω, M)**",
        "Backup B0-1", "Hồ sơ: PRD v3.0 (§2.2)",
        "Slide Backup B0-1 giải trình chi tiết chu trình vận hành 6 pha trên 4 góc phần tư của xe con cầu trục (x=2): từ trạng thái nghỉ khóa phanh -> tiền từ hóa mở phanh & tăng tốc Góc I -> chạy đều & bò định vị -> giảm tốc hãm tái sinh Góc II xả qua Rh -> nghỉ giữa chu kỳ S3 -> đảo chiều chạy Lùi Góc III & IV."
    )
    s16_headers = ["Pha Vận hành ConOps", "Góc phần tư", "Trạng thái Tải & Vận tốc", "Diễn biến Cơ – Điện & Phối hợp Phanh cơ (PRD §2.2)"]
    s16_data = [
        ["**Pha 0:** Chờ & Liên khóa", "Gốc **(0, 0)**", "Đứng yên (**v = 0 m/s**)", "Phanh cơ thường đóng kẹp chặt trục (`TCVN 4244`). Kiểm tra lưới **380V±10%** ➔ Đèn `READY`."],
        ["**Pha 1:** Mở phanh & Tăng tốc Tiến", "**Góc I** (ω>0, M>0)", "Đầy tải **14,244 kg** (**0 ➔ +0.12 m/s**)", "Bơm **i_sd, i_sq** sinh **M_hold ≥ M_c.tĩnh tại 0 rpm** ➔ Mở phanh ➔ Tăng tốc **S-Curve 7 đoạn**."],
        ["**Pha 2:** Chạy đều & Bò định vị", "**Góc I & II**", "Đầy tải **14,244 kg** (**0.12 ➔ 0.03 m/s**)", "Chạy đều **+0.12 m/s** (**e_xl ≤ 5%**); gần đích hạ xuống cấp bò **v_creep = 0.030÷0.036 m/s**."],
        ["**Pha 3:** Hãm tái sinh & Khóa phanh", "**Góc II** (ω>0, M<0)", "Đầy tải **14,244 kg** (**+0.03 ➔ 0 m/s**)", "ĐC phát điện về DC-Link ➔ **Chopper + R_h** giữ **U_dc < 780V**; khóa phanh ngay tại **v = 0 m/s**."],
        ["**Pha 4:** Nghỉ giữa chu kỳ S3", "Gốc **(0, 0)**", "Tháo tải **Q = 12,222 kg** (**v = 0 m/s**)", "Ngắt dòng ĐC trong thời gian nghỉ **t_nghỉ** của chu kỳ **S3—40%** để tản nhiệt (`IEC 60034-1`)."],
        ["**Pha 5:** Chạy Lùi Không tải", "**Góc III & IV** (ω<0)", "Không tải **2,022 kg** (**0 ➔ -0.12 ➔ 0**)", "Chỉ đảo chiều sau khi **v = 0** (`TCVN 4244`). Tăng tốc Lùi (**Góc III**) & hãm tái sinh (**Góc IV**)."]
    ]
    add_table(s16, 0.34, 1.44, 12.65, 5.20, s16_headers, s16_data,
              col_widths=[2.50, 1.75, 2.75, 5.65], highlight_rows=[1, 3], font_size_header=12.0, font_size_cell=11.0)

    # SLIDE 17: BACKUP B0-2 (Chi tiết 6 bài báo CS-01..06)
    s17 = add_hust_content_slide(
        prs,
        "BACKUP B0-2 | CHI TIẾT 6 CÔNG TRÌNH KHOA HỌC QUỐC TẾ (CS-01 .. CS-06)",
        "Chi tiết thông số vật lý, mô hình toán và kết quả thực nghiệm của **6 công trình học thuật quốc tế (CS-01..06)**",
        "Backup B0-2", "Hồ sơ: BCA-QFD v1.0 (§3)",
        "Slide Backup B0-2 lưu trữ thông số gốc, mô hình toán học và kết quả kiểm chứng của 6 công trình nghiên cứu quốc tế CS-01..06 để đối chiếu khi Hội đồng hỏi sâu về Mita (1979), Feto (2025), Doğan (2023), Valtchev (2024), Zheng (2021) và Shevchenko (2024)."
    )
    s17_headers = ["Mã CS", "Tác giả & Nguồn", "Thông số Vật lý Gốc", "Mô hình Toán & Cấu trúc Kỹ thuật", "Kết quả Kiểm chứng Gốc"]
    s17_data = [
        ["**CS-01**", "**Mita & Kanai** *(1979)*", "v=15 m/s, a=3 m/s², l=3m; mẫu 2.1kg", "**θ''+(g/l)θ = X''/l**; điều khiển tối ưu Pontryagin 3 pha *Bang-Bang*.", "Góc lắc dư sau dừng **< ±0.2°** (nhưng **ρ ➔ ∞**)."],
        ["**CS-02**", "**Feto et al.** *(ITNY, 2025)*", "Q=10,047 kg, Gt=4,000 kg, v=0.25 m/s", "Hộp số trụ **3 cấp i = 101.6** (970 ➔ 9.55 rpm); hệ số an toàn phanh **v=3**.", "Đạt bền uốn/xoắn trục **S45C** & giữ tải tĩnh."],
        ["**CS-03**", "**S. Ö. Doğan** *(2023)*", "Cầu trục 10t, h=5m, nhịp 6m (`EN 13001`)", "ĐC nâng 65 kW; ĐC dầm 10 kW; **ĐC xe con 4 kW**, hệ số động 1.15.", "Kiểm nghiệm FEM **ANSYS** đạt biên ứng suất."],
        ["**CS-04**", "**Valtchev et al.** *(2024)*", "Tải M=5,000 kg, cáp mềm l=5m & 10m", "So sánh *Linear Ramp* với **Biến tần Vector** kèm bộ bù gia tốc Δa.", "Giảm **> 50% góc lắc** (từ 0.4 xuống 0.18 rad)."],
        ["**CS-05**", "**Zheng et al.** *(2021)*", "Cầu trục 2-DOF: chạy ngang + thu cáp", "Phương trình Lagrange 2-DOF khi **ω_0(t)=√(g/l)** đổi; bộ **VUFAPID**.", "Khử vọt lố (**0%** so với **>8%** của PID thường)."],
        ["**CS-06 ★**", "**Shevchenko** *(KPI, 2024)*", "Tải 7.6t, xe 3t, v=0.9 m/s, **S3—25%**", "ĐC 4A180M8U3 + ABB ACS380 + **Chopper Rh** + **RFOC + Encoder + S-Curve**.", "Khóa dòng **≤ 1.5 I_nom**, từ thông phẳng, bám S-Curve."]
    ]
    add_table(s17, 0.34, 1.44, 12.65, 5.20, s17_headers, s17_data,
              col_widths=[1.10, 2.35, 2.75, 3.65, 2.80], highlight_rows=[5], font_size_header=12.0, font_size_cell=11.0)

    # SLIDE 18: BACKUP B0-3 (HoQ 8x8 đầy đủ)
    s18 = add_hust_content_slide(
        prs,
        "BACKUP B0-3 | MA TRẬN NGÔI NHÀ CHẤT LƯỢNG (HOUSE OF QUALITY 8×8 ĐẦY ĐỦ)",
        "Ma trận tương quan **HoQ 8×8 (WHATs × HOWs)** tính trọng số kỹ thuật **w_j (%)** theo thang điểm chuẩn **{9, 3, 1, 0}**",
        "Backup B0-3", "Hồ sơ: BCA-QFD v1.0 (§5.2)",
        "Slide Backup B0-3 trình bày đầy đủ 8 hàng × 8 cột của Ngôi nhà Chất lượng HoQ, minh chứng phép tính S_j = Σ(d_i · r_ij) ra tổng điểm 1,069 và trọng số w_j (%) của từng đặc tính EC-01..08."
    )
    s18_headers = ["Mã PRD (WHATs)", "d_i", "EC-01 (Tách 4Q)", "EC-02 (Vòng kín)", "EC-03 (Giữ 0rpm)", "EC-04 (S-Curve)", "EC-05 (Chopper)", "EC-06 (Nhiệt S3)", "EC-07 (D≥10:1)", "EC-08 (Simulink)"]
    s18_data = [
        ["**PRD-FUNC-01** (4Q & Đảo)", "9", "**9** (81)", "3 (27)", "1 (9)", "1 (9)", "3 (27)", "1 (9)", "1 (9)", "1 (9)"],
        ["**PRD-FUNC-02** (Êm & Bò)", "8", "3 (24)", "**9** (72)", "1 (8)", "3 (24)", "0 (0)", "0 (0)", "**9** (72)", "3 (24)"],
        ["**PRD-FUNC-03** (Xả hãm)", "9", "3 (27)", "1 (9)", "0 (0)", "1 (9)", "**9** (81)", "1 (9)", "0 (0)", "1 (9)"],
        ["**PRD-FUNC-04** (Phanh cơ)", "8", "3 (24)", "1 (8)", "**9** (72)", "0 (0)", "1 (8)", "0 (0)", "1 (8)", "1 (8)"],
        ["**PRD-PERM-01** (Tải 14.2t)", "9", "**9** (81)", "1 (9)", "3 (27)", "0 (0)", "0 (0)", "3 (27)", "1 (9)", "1 (9)"],
        ["**PRD-PERM-02** (v, e_xl, Mp)", "9", "3 (27)", "**9** (81)", "0 (0)", "3 (27)", "0 (0)", "1 (9)", "3 (27)", "3 (27)"],
        ["**PRD-PERM-03** (|a|, |ρ|)", "10", "1 (10)", "3 (30)", "0 (0)", "**9** (90)", "1 (10)", "0 (0)", "0 (0)", "3 (30)"],
        ["**PRD-PERM-04** (Nhiệt S3)", "8", "1 (8)", "0 (0)", "0 (0)", "0 (0)", "1 (8)", "**9** (72)", "0 (0)", "1 (8)"],
        ["**Tổng điểm S_j**", "**Σ=70**", "**238**", "**159**", "**88**", "**121**", "**122**", "**108**", "**108**", "**125**"],
        ["**Trọng số w_j (%)**", "**100%**", "**22.30%**", "**14.90%**", "**8.19%**", "**11.32%**", "**11.41%**", "**10.10%**", "**10.10%**", "**11.67%**"]
    ]
    add_table(s18, 0.34, 1.44, 12.65, 5.25, s18_headers, s18_data,
              col_widths=[2.35, 0.80, 1.18, 1.18, 1.18, 1.18, 1.18, 1.18, 1.18, 1.24], highlight_rows=[8, 9], font_size_header=11.0, font_size_cell=10.5)

    # SLIDE 19: BACKUP B0-4 (Bảng hình thái học Morphological Box)
    s19 = add_hust_content_slide(
        prs,
        "BACKUP B0-4 | BẢNG HÌNH THÁI HỌC (MORPHOLOGICAL BOX — SOLUTIONS A..D)",
        "Bảng Hình thái học (**Morphological Box**) tổ hợp **8 đặc tính kỹ thuật EC-01..08** thành **4 phương án cấu hình A, B, C, D**",
        "Backup B0-4", "Hồ sơ: BCA-QFD v1.0 (§6)",
        "Slide Backup B0-4 trình bày Bảng Hình thái học tổ hợp 8 chức năng EC-01..08 thành 4 phương án A, B, C, D trước khi đưa vào chấm điểm ICE."
    )
    s19_headers = ["Đặc tính Kỹ thuật (EC)", "Solution A (Vô hướng)", "Solution B (Sensorless)", "Solution C ★ (CHỌN: RFOC+Encoder)", "Solution D (RFOC+Camera)"]
    s19_data = [
        ["**EC-01** (Luật điều khiển)", "Biến tần **U/f = const** vòng hở", "Vector không cảm biến (*Sensorless*)", "**Vector tựa từ thông rotor (RFOC)**", "RFOC + Điều khiển Mờ (*Fuzzy*)"],
        ["**EC-02** (Phản hồi tốc độ)", "Không phản hồi (ω thả nổi)", "Bộ quan sát ước lượng **ω̂** từ U, I", "**01 Pulse Encoder** đo trực tiếp ω(t)", "Encoder + Camera đo góc θ(t)"],
        ["**EC-03** (Giữ tải ở 0 rpm)", "Không sinh được mô-men ở 0 Hz", "Trôi ở 0 rpm khi **R_2** nóng lên", "**Khóa từ thông & giữ 100÷150% M_đm**", "Giữ 100÷150% M_đm tại 0 rpm"],
        ["**EC-04** (Bộ tạo quỹ đạo)", "Dốc tuyến tính (*Linear Ramp*)", "Quỹ đạo **S-Curve 7 đoạn**", "**S-Curve 7 đoạn (|a|≤0.5, |ρ|≤2.0)**", "S-Curve + Bù gia tốc Δa từ góc θ"],
        ["**EC-05** (Hãm tái sinh)", "Điện trở xả hãm cơ bản", "Braking Chopper + Điện trở R_h", "**Braking Chopper + R_h (U_dc < 780V)**", "Braking Chopper + R_h / AFE"],
        ["**EC-06** (Động cơ & Nhiệt)", "ĐC KĐB 3 pha S3—40%", "ĐC KĐB 3 pha S3—40%", "**ĐC KĐB 3 pha S3—40% (k_dt∈[1.2;1.5])**", "ĐC KĐB 3 pha S3—40%"],
        ["**EC-07** (Cấp tốc độ bò)", "Sụt mô-men ở tần số thấp", "D ≈ 10:1 (nhạy cảm nhiệt R_2)", "**D ≥ 10:1, bò êm 25%÷30% v_max**", "D ≥ 10:1, bò êm + dập lắc chủ động"],
        ["**EC-08** (Cảm biến ngoài)", "0 cảm biến", "0 cảm biến", "**0 cảm biến trên cáp (chỉ 01 Encoder ĐC)**", "Phải lắp **Camera / IMU trên cáp 12m**"]
    ]
    add_table(s19, 0.34, 1.44, 12.65, 5.25, s19_headers, s19_data,
              col_widths=[2.25, 2.35, 2.50, 2.95, 2.60], highlight_rows=[], font_size_header=11.5, font_size_cell=10.5)

    # SLIDE 20: BACKUP B0-5 (12 tiêu chí NASA Appendix P)
    s20 = add_hust_content_slide(
        prs,
        "BACKUP B0-5 | ĐỐI CHIẾU 12/12 TIÊU CHÍ NASA SE HANDBOOK APPENDIX P (SOW v1.0)",
        "**SOW-8.5EMG-TROLLEY-v1.0** thỏa mãn tuyệt đối **12/12 tiêu chí kiểm định chất lượng SOW** tại Phụ lục P (NASA SE Handbook)",
        "Backup B0-5", "Hồ sơ: SOW v1.0 (§4)",
        "Slide Backup B0-5 đối chiếu 12/12 tiêu chí kiểm tra chất lượng SOW theo Phụ lục P của NASA SE Handbook (SP-2007-6105 Rev 1)."
    )
    s20_headers = ["Nhóm Tiêu chí (NASA SP-2007-6105 App. P)", "Nội dung Đã Kiểm tra Đạt Chuẩn (PASS) trong SOW-8.5EMG-TROLLEY-v1.0", "Vị trí Minh chứng"]
    s20_data = [
        ["**1. Tách biệt Yêu cầu Công việc vs. Sản phẩm**\n*(Tiêu chí 1, 2, 3)*", "• **100% (18/18 mã SOW-0.1..5.3)** dùng câu chủ động giao việc (*'Thành viên [X] phải (shall) [hành động]...'*).\n• Không nhầm lẫn đặc tả kỹ thuật sản phẩm (thuộc PRD/SRS) vào SOW; khớp 1–1 với 6 khối **WBS 0.0 ➔ 5.0**.", "Mục 1.2 (Bảng WBS) &\nMục 1.3 (`SOW-0.1..5.3`)"],
        ["**2. Ranh giới Phạm vi & Mục tiêu QCD**\n*(Tiêu chí 4, 5, 6)*", "• Phân định rạch ròi bảng **In-Scope** (6 số đề x=2 + `FUNC & PERM`) và **Out-of-Scope** (`SAFE, INTF, ENVI, RELI`).\n• Thiết lập **7 chỉ tiêu QCD-Q01..D01** có ngưỡng số học đo kiểm cụ thể, không dùng từ cảm tính.", "Mục 1.1 (Scope Tailoring)\n& Mục 2.1 (Bảng QCD)"],
        ["**3. Hồ sơ Bàn giao CDRL, Lịch trình & Từ viết tắt**\n*(Tiêu chí 7, 8, 9)*", "• Quy định rõ **5 bộ hồ sơ bàn giao (`CDRL-01..05`)** kèm định dạng file (`.md, .pptx, .xlsx, .m, .slx`).\n• Lộ trình **16 tuần** gắn với **7 cổng (MCR ➔ SAR-EVT)**; có bảng giải thích từ viết tắt (*Acronyms*).", "Bảng Từ viết tắt, Mục 2.2\n& Mục 3.1 (Bảng CDRL)"],
        ["**4. Truy xuất, Tiêu chuẩn & Kiểm soát Thay đổi**\n*(Tiêu chí 10, 11, 12)*", "• Ánh xạ khép kín từng gói SOW với PRD, CDRL và người ký duyệt theo **RACI**.\n• Dẫn chiếu chuẩn `TCVN 4244:2005`, `IEC 61800-2`, `IEC 60034-1`; giới hạn **≤ 2 vòng lặp mẫu EVT**.", "Mục 1.3, Mục 3.2 &\nMục 4 (Checklist NASA)"]
    ]
    add_table(s20, 0.34, 1.44, 12.65, 5.20, s20_headers, s20_data,
              col_widths=[3.10, 6.85, 2.70], highlight_rows=[0, 1], font_size_header=12.0, font_size_cell=11.0)

    # SLIDE 21: BACKUP B0-6 (11 mã PRD Out-of-Scope)
    s21 = add_hust_content_slide(
        prs,
        "BACKUP B0-6 | DANH MỤC 11 MÃ YÊU CẦU PRD NGOÀI PHẠM VI (OUT-OF-SCOPE TAILORING)",
        "**11/19 mã yêu cầu trong PRD v3.0** thuộc về phần cứng tủ điện, cơ khí hiện trường và độ bền dài hạn nên được **loại trừ có kiểm soát**",
        "Backup B0-6", "Hồ sơ: PRD v3.0 (§4) & SOW v1.0 (§1.1)",
        "Slide Backup B0-6 giải trình rõ vì sao 11/19 mã yêu cầu trong PRD v3.0 (SAFE, INTF, ENVI, RELI) được đưa vào Out-of-Scope: chúng thuộc về chế tạo phần cứng hiện trường hoặc thử nghiệm mỏi 10 năm, trong khi toàn bộ an toàn vận hành công nghệ cốt lõi đều đã nằm trong FUNC & PERM."
    )
    s21_headers = ["Nhóm Yêu cầu Loại trừ", "Mã PRD v3.0", "Nội dung Tóm tắt trong PRD v3.0", "Lý do Kỹ thuật Đưa vào Out-of-Scope (Không sang SRS Baseline A)"]
    s21_data = [
        ["**Nhóm 3:** An toàn Phần cứng Hiện trường (`PRD-SAFE`)", "`PRD-SAFE-01..04`\n*(4 mã)*", "Hệ số an toàn cơ khí má phanh; công tắc hành trình cơ khí & giảm chấn đầu dầm; nút dừng khẩn cấp E-Stop phần cứng (`STO/SS1`).", "Thuộc khí cụ tủ điện hiện trường & cơ khí dầm chính; các **an toàn vận hành công nghệ (giữ 0 rpm, khóa chéo v=0, U_dc<780V, chống lắc)** đã nằm trọn trong `FUNC & PERM`."],
        ["**Nhóm 4:** Giao diện Lắp đặt Vật lý (`PRD-INTF`)", "`PRD-INTF-01..03`\n*(3 mã)*", "Đấu nối cáp sâu đo (*Festoon*); tay bấm cáp treo / vô tuyến (48V); gờ bánh xe chống trật ray và độ sụt bánh ≤ 3 cm.", "Thuộc thiết kế lắp đặt cơ điện công trường, không thuộc phạm vi tính toán và mô phỏng hệ truyền động điện trên **MATLAB/Simulink**."],
        ["**Nhóm 5:** Môi trường Nhà xưởng (`PRD-ENVI`)", "`PRD-ENVI-01..02`\n*(2 mã)*", "Nhiệt độ môi trường xưởng **10°C ÷ 40°C**, độ ẩm ≤ 85%; cấp bảo vệ vỏ động cơ và tủ điện đạt tối thiểu **IP54 / IP55**.", "Chỉ dùng làm điều kiện tra cứu nhãn thiết bị khi lập bảng `BOM` ở Khối 2, không kiểm chứng bằng mô hình vi phân trên Simulink."],
        ["**Nhóm 6:** Độ tin cậy & Tuổi thọ (`PRD-RELI`)", "`PRD-RELI-01..02`\n*(2 mã)*", "Tuổi thọ cơ cấu nhóm **ISO M5 / FEM 2m** đạt 63,000 ÷ 125,000 chu kỳ (≈ 10 năm); thuận tiện tháo lắp bảo trì má phanh.", "Đòi hỏi thử nghiệm độ bền mỏi dài hạn thực tế; phần kiểm nghiệm **nhiệt chu kỳ ngắn hạn lặp lại S3—40%** đã giữ lại tại **`PRD-PERM-04`**."]
    ]
    add_table(s21, 0.34, 1.44, 12.65, 5.20, s21_headers, s21_data,
              col_widths=[2.45, 1.65, 4.15, 4.40], highlight_rows=[], font_size_header=12.0, font_size_cell=11.0)

    # SLIDE 22: BACKUP B0-7 (Lưu đồ Tổng thể 6 Khối 7 Cổng EVLEP003_HBK & Chu trình V-Model Draw.io 300 DPI)
    s22 = add_hust_content_slide(
        prs,
        "BACKUP B0-7 | LƯU ĐỒ DỰ ÁN 6 KHỐI 7 CỔNG (EVLEP003_HBK) & CHU TRÌNH V-MODEL (DRAW.IO)",
        "Toàn cảnh **Lưu đồ 6 Khối × 7 Cổng kiểm soát (MCR ➔ SAR-EVT)**, **4 Vòng lặp Phản hồi** & **Đối xứng V-Model**",
        "Backup B0-7", "Hồ sơ: EVLEP003_HBK, SE_FLOW & CAM_NANG | File gốc: SE_Hoc/drawio/01 & 02.drawio",
        "Slide Backup B0-7 trình bày trực quan 2 sơ đồ kiến trúc quy trình SE đã vẽ trên Draw.io (300 DPI): (Trái) Lưu đồ 6 khối công việc WBS 0.0 -> 5.0 đi qua 7 cổng kiểm soát kỹ thuật kèm 4 vòng lặp phản hồi khi trượt cổng; (Phải) Chuỗi truy xuất tài liệu từ Khối 0 sang Khối 1 và ánh xạ đối xứng hai nhánh V-Model."
    )
    add_embedded_image_card(
        s22, left=0.34, top=1.42, width=6.24, height=5.34,
        img_path=os.path.join(media_dir, "drawio_01_evlep003_6blocks.png"),
        caption="Hình B0-7a (Draw.io 01): Lưu đồ Dự án 6 Khối × 7 Cổng Kiểm soát (EVLEP003_HBK & SE_FLOW)",
        border_color=C_NAVY
    )
    add_embedded_image_card(
        s22, left=6.72, top=1.42, width=6.27, height=5.34,
        img_path=os.path.join(media_dir, "drawio_02_vmodel_full.png"),
        caption="Hình B0-7b (Draw.io 02): Chuỗi Truy xuất Tài liệu (Document Traceability) & Chu trình V-Model",
        border_color=C_CRIMSON
    )

    print(f"Saving Block 0 presentation to: {output_path}")
    prs.save(output_path)
    print(f"Done! Total slides in Block 0 presentation: {len(prs.slides)}")


if __name__ == "__main__":
    base_dir = r"D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project"
    template_file = os.path.join(base_dir, "Báo cáo hàng tuần", "Mô tả nguyên lý công nghệ.pptx")
    media_folder = os.path.join(base_dir, "SE_Hoc", "assets_media")
    output_file = os.path.join(base_dir, "SE_Hoc", "Bao_cao_Tien_do_Khoi_0_MCR_Nhom_8_5_EMG.pptx")

    build_presentation(template_file, media_folder, output_file)
    copy_dest = os.path.join(base_dir, "Bao_cao_Tien_do_Khoi_0_MCR_Nhom_8_5_EMG.pptx")
    shutil.copyfile(output_file, copy_dest)
    print(f"Also copied to: {copy_dest}")
