# -*- coding: utf-8 -*-
"""
Script kết xuất (render) trực tiếp 10 file .drawio XML trong SE_Hoc/drawio/
ra bộ ảnh PNG độ phân giải cao (300 DPI / 2x Retina) bằng Microsoft Edge / Chrome Headless.
Đồng thời cắt (crop) các phân vùng tối ưu tỷ lệ khung hình cho từng Slide của Khối 0 & Khối 1.
"""

import os
import sys
import re
import math
import shutil
import subprocess
import xml.etree.ElementTree as ET
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")



def parse_style(style_str: str) -> dict:
    d = {}
    if not style_str:
        return d
    for part in style_str.split(";"):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            d[k.strip()] = v.strip()
        else:
            d[part] = "1"
    return d


def get_anchor_point(box: dict, rel_x: float, rel_y: float) -> tuple:
    return (box["x"] + box["w"] * rel_x, box["y"] + box["h"] * rel_y)


def compute_orthogonal_path(p_start: tuple, p_end: tuple, waypoints: list,
                            exit_dir: tuple = None, entry_dir: tuple = None) -> list:
    """Tính chuỗi điểm gấp khúc vuông góc (Orthogonal) chuẩn Draw.io."""
    pts = [p_start]
    if waypoints:
        cur = p_start
        for wp in waypoints:
            # Nếu chưa thẳng hàng ngang hoặc dọc với cur, thêm điểm vuông góc trung gian
            if abs(cur[0] - wp[0]) > 2 and abs(cur[1] - wp[1]) > 2:
                if exit_dir and exit_dir[1] != 0 and cur == p_start:
                    pts.append((cur[0], wp[1]))
                else:
                    pts.append((wp[0], cur[1]))
            pts.append(wp)
            cur = wp
        last = pts[-1]
        if abs(last[0] - p_end[0]) > 2 and abs(last[1] - p_end[1]) > 2:
            if entry_dir and entry_dir[0] != 0:
                pts.append((last[0], p_end[1]))
            elif entry_dir and entry_dir[1] != 0:
                pts.append((p_end[0], last[1]))
            else:
                pts.append((p_end[0], last[1]))
        pts.append(p_end)
    else:
        dx = p_end[0] - p_start[0]
        dy = p_end[1] - p_start[1]
        if abs(dx) <= 3 or abs(dy) <= 3:
            pts.append(p_end)
        else:
            # Xác định hướng đi ra / đi vào
            if exit_dir and exit_dir[1] != 0 and entry_dir and entry_dir[1] != 0:
                mid_y = (p_start[1] + p_end[1]) / 2.0
                pts.append((p_start[0], mid_y))
                pts.append((p_end[0], mid_y))
            elif exit_dir and exit_dir[0] != 0 and entry_dir and entry_dir[0] != 0:
                mid_x = (p_start[0] + p_end[0]) / 2.0
                pts.append((mid_x, p_start[1]))
                pts.append((mid_x, p_end[1]))
            elif exit_dir and exit_dir[1] != 0 and entry_dir and entry_dir[0] != 0:
                pts.append((p_start[0], p_end[1]))
            elif exit_dir and exit_dir[0] != 0 and entry_dir and entry_dir[1] != 0:
                pts.append((p_end[0], p_start[1]))
            else:
                if abs(dx) >= abs(dy):
                    mid_x = (p_start[0] + p_end[0]) / 2.0
                    pts.append((mid_x, p_start[1]))
                    pts.append((mid_x, p_end[1]))
                else:
                    mid_y = (p_start[1] + p_end[1]) / 2.0
                    pts.append((p_start[0], mid_y))
                    pts.append((p_end[0], mid_y))
            pts.append(p_end)

    # Làm sạch các điểm trùng nhau
    cleaned = [pts[0]]
    for pt in pts[1:]:
        if math.hypot(pt[0] - cleaned[-1][0], pt[1] - cleaned[-1][1]) > 1.0:
            cleaned.append(pt)
    return cleaned


def auto_ports(src_box: dict, tgt_box: dict, st: dict, waypoints: list) -> tuple:
    """Xác định tọa độ điểm đầu (p1), điểm cuối (p2) và vector hướng."""
    sc_x = src_box["x"] + src_box["w"] / 2.0
    sc_y = src_box["y"] + src_box["h"] / 2.0
    tc_x = tgt_box["x"] + tgt_box["w"] / 2.0
    tc_y = tgt_box["y"] + tgt_box["h"] / 2.0

    ref_s = waypoints[0] if waypoints else (tc_x, tc_y)
    ref_t = waypoints[-1] if waypoints else (sc_x, sc_y)

    if "exitX" in st and "exitY" in st:
        ex, ey = float(st["exitX"]), float(st["exitY"])
    else:
        dx = ref_s[0] - sc_x
        dy = ref_s[1] - sc_y
        if abs(dx) * src_box["h"] >= abs(dy) * src_box["w"]:
            ex = 1.0 if dx >= 0 else 0.0
            ey = 0.5
        else:
            ex = 0.5
            ey = 1.0 if dy >= 0 else 0.0

    if "entryX" in st and "entryY" in st:
        nx, ny = float(st["entryX"]), float(st["entryY"])
    else:
        dx = ref_t[0] - tc_x
        dy = ref_t[1] - tc_y
        if abs(dx) * tgt_box["h"] >= abs(dy) * tgt_box["w"]:
            nx = 1.0 if dx >= 0 else 0.0
            ny = 0.5
        else:
            nx = 0.5
            ny = 1.0 if dy >= 0 else 0.0

    p1 = get_anchor_point(src_box, ex, ey)
    p2 = get_anchor_point(tgt_box, nx, ny)
    exit_dir = (1 if ex == 1 else (-1 if ex == 0 else 0), 1 if ey == 1 else (-1 if ey == 0 else 0))
    entry_dir = (1 if nx == 1 else (-1 if nx == 0 else 0), 1 if ny == 1 else (-1 if ny == 0 else 0))
    return p1, p2, exit_dir, entry_dir


def longest_segment_midpoint(pts: list, boxes: list = None) -> tuple:
    if len(pts) < 2:
        return pts[0] if pts else (0, 0)

    def hits_any_box(mx, my):
        if not boxes:
            return False
        for b in boxes:
            # Skip large container backgrounds
            if b["w"] > 520 and b["h"] > 170:
                continue
            if (b["x"] - 45 <= mx <= b["x"] + b["w"] + 45) and (b["y"] - 14 <= my <= b["y"] + b["h"] + 14):
                return True
        return False

    best_clean_len = -1.0
    best_clean_mid = None
    best_any_len = -1.0
    best_any_mid = ((pts[0][0] + pts[-1][0]) / 2.0, (pts[0][1] + pts[-1][1]) / 2.0)

    for i in range(len(pts) - 1):
        seg_len = math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        mid = ((pts[i][0] + pts[i + 1][0]) / 2.0, (pts[i][1] + pts[i + 1][1]) / 2.0)
        if seg_len > best_any_len:
            best_any_len = seg_len
            best_any_mid = mid
        if seg_len > best_clean_len and not hits_any_box(mid[0], mid[1]):
            best_clean_len = seg_len
            best_clean_mid = mid

    return best_clean_mid if (best_clean_mid is not None and best_clean_len >= 22.0) else best_any_mid


def drawio_to_html(drawio_path: str) -> tuple:
    """Chuyển 1 file .drawio thành chuỗi HTML + SVG chuẩn xác kèm kích thước (width, height)."""
    tree = ET.parse(drawio_path)
    root = tree.getroot()
    diag = root.find("diagram")
    model = diag.find("mxGraphModel")
    page_w = int(float(model.attrib.get("pageWidth", "1650")))
    page_h = int(float(model.attrib.get("pageHeight", "1100")))
    mx_root = model.find("root")

    vertices = {}
    vertex_list = []
    edges = []

    for cell in mx_root.findall("mxCell"):
        cid = cell.attrib.get("id", "")
        if cid in ("0", "1"):
            continue
        style_str = cell.attrib.get("style", "")
        st = parse_style(style_str)
        val = cell.attrib.get("value", "")
        geom = cell.find("mxGeometry")

        if cell.attrib.get("vertex") == "1" and geom is not None:
            x = float(geom.attrib.get("x", "0"))
            y = float(geom.attrib.get("y", "0"))
            w = float(geom.attrib.get("width", "100"))
            h = float(geom.attrib.get("height", "50"))
            v_obj = {
                "id": cid, "value": val, "style": st, "raw_style": style_str,
                "x": x, "y": y, "w": w, "h": h
            }
            vertices[cid] = v_obj
            vertex_list.append(v_obj)
        elif cell.attrib.get("edge") == "1":
            src = cell.attrib.get("source")
            tgt = cell.attrib.get("target")
            wps = []
            if geom is not None:
                arr = geom.find("Array")
                if arr is not None:
                    for pt in arr.findall("mxPoint"):
                        wps.append((float(pt.attrib.get("x", "0")), float(pt.attrib.get("y", "0"))))
            edges.append({
                "id": cid, "source": src, "target": tgt,
                "value": val, "style": st, "waypoints": wps
            })

    # Tạo SVG defs cho các đầu mũi tên theo màu
    arrow_colors = set()
    for e in edges:
        col = e["style"].get("strokeColor", "#0E2841")
        arrow_colors.add(col)

    defs_html = []
    for col in sorted(arrow_colors):
        safe_col = col.replace("#", "")
        defs_html.append(f"""
        <marker id="arrow_{safe_col}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
            <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{col}" stroke="{col}" stroke-width="0.6"/>
        </marker>
        """)

    # Render các Vertex
    vertex_divs = []

    for v in vertex_list:
        st = v["style"]
        x, y, w, h = v["x"], v["y"], v["w"], v["h"]
        fill = st.get("fillColor", "#FFFFFF")
        if fill == "none":
            fill_css = "transparent"
        else:
            fill_css = fill
        stroke = st.get("strokeColor", "#0E2841")
        sw = float(st.get("strokeWidth", "1.5"))
        dashed = st.get("dashed", "0") == "1"
        font_col = st.get("fontColor", "#0E2841")
        font_sz = float(st.get("fontSize", "11.5"))
        font_style = int(st.get("fontStyle", "0"))
        is_bold = (font_style & 1) != 0
        is_italic = (font_style & 2) != 0
        align = st.get("align", "center")
        valign = st.get("verticalAlign", "middle")
        sp_left = float(st.get("spacingLeft", "6"))
        sp_right = float(st.get("spacingRight", "6"))
        sp_top = float(st.get("spacingTop", "4"))

        inline_shape_svg = ""
        # Nếu là hình thoi (rhombus) hoặc hình elip (ellipse), vẽ nền bằng inline SVG trong chính div của vertex để giữ đúng thứ tự z-order
        if "rhombus" in st:
            cx, cy = w / 2.0, h / 2.0
            pad = sw
            pts_str = f"{cx},{pad} {w-pad},{cy} {cx},{h-pad} {pad},{cy}"
            dash_attr = 'stroke-dasharray="6,4"' if dashed else ""
            inline_shape_svg = (
                f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0;z-index:0;pointer-events:none;">'
                f'<polygon points="{pts_str}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {dash_attr}/>'
                f'</svg>'
            )
            border_css = "border: none; background: transparent;"
        elif "ellipse" in st:
            cx, cy = w / 2.0, h / 2.0
            rx, ry = max(1.0, (w - sw * 2) / 2.0), max(1.0, (h - sw * 2) / 2.0)
            dash_attr = 'stroke-dasharray="6,4"' if dashed else ""
            inline_shape_svg = (
                f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0;z-index:0;pointer-events:none;">'
                f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {dash_attr}/>'
                f'</svg>'
            )
            border_css = "border: none; background: transparent;"
        else:
            b_style = "dashed" if dashed else "solid"
            radius = "8px" if st.get("rounded", "0") == "1" else "0px"
            if valign == "top" and w > 300 and h > 160 and "<hr>" not in v["value"]:
                radius = "8px"
            border_css = (
                f"background: {fill_css}; "
                f"border: {sw}px {b_style} {stroke}; "
                f"border-radius: {radius};"
            )

        justify = "center" if valign == "middle" else ("flex-start" if valign == "top" else "flex-end")
        items_align = "center" if align == "center" else ("flex-start" if align == "left" else "flex-end")
        text_align = align

        fw_css = "700" if is_bold else "400"
        fs_css = "italic" if is_italic else "normal"

        # Tinh chỉnh nội dung HTML bên trong ô
        html_val = v["value"]
        html_val = html_val.replace("<hr>", f'<hr style="border:0;border-top:1.2px solid {stroke};margin:4px 0;opacity:0.55;">')

        is_container_header = (valign == "top" and w > 310 and h > 160 and "<hr" not in html_val and v["value"].strip() != "")
        if is_container_header:
            inner_html = (
                f'{inline_shape_svg}'
                f'<div style="position:relative;z-index:1;width:100%;font-weight:700;color:{font_col};font-size:{font_sz}px;'
                f'border-bottom:1.5px solid {stroke};padding-bottom:4px;margin-bottom:4px;letter-spacing:0.2px;">'
                f'{html_val}</div>'
            )
        else:
            inner_html = f'{inline_shape_svg}<div style="position:relative;z-index:1;width:100%;">{html_val}</div>'

        div_style = (
            f"position:absolute; left:{x}px; top:{y}px; width:{w}px; height:{h}px; "
            f"box-sizing:border-box; display:flex; flex-direction:column; "
            f"justify-content:{justify}; align-items:{items_align}; text-align:{text_align}; "
            f"padding:{sp_top}px {sp_right}px 4px {sp_left}px; "
            f"color:{font_col}; font-size:{font_sz}px; font-weight:{fw_css}; font-style:{fs_css}; "
            f"line-height:1.26; overflow:hidden; {border_css}"
        )
        vertex_divs.append(f'<div style="{div_style}">{inner_html}</div>')

    # Render các Edge (Đường nối + Nhãn)
    svg_edges = []
    edge_label_divs = []

    for e in edges:
        src_id = e["source"]
        tgt_id = e["target"]
        if src_id not in vertices or tgt_id not in vertices:
            continue
        src_box = vertices[src_id]
        tgt_box = vertices[tgt_id]
        st = e["style"]
        wps = e["waypoints"]

        p1, p2, exit_dir, entry_dir = auto_ports(src_box, tgt_box, st, wps)
        pts = compute_orthogonal_path(p1, p2, wps, exit_dir, entry_dir)

        col = st.get("strokeColor", "#0E2841")
        safe_col = col.replace("#", "")
        sw = float(st.get("strokeWidth", "2.2"))
        dashed = st.get("dashed", "0") == "1"
        dash_attr = 'stroke-dasharray="7,4"' if dashed else ""

        marker_end = f'marker-end="url(#arrow_{safe_col})"'
        marker_start = f'marker-start="url(#arrow_{safe_col})"' if "startArrow" in st and st["startArrow"] != "none" else ""

        d_cmds = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
        for pt in pts[1:]:
            d_cmds.append(f"L {pt[0]:.1f} {pt[1]:.1f}")
        d_str = " ".join(d_cmds)

        svg_edges.append(
            f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="{sw}" '
            f'stroke-linejoin="round" stroke-linecap="round" {dash_attr} {marker_start} {marker_end}/>'
        )

        if e["value"].strip():
            mx, my = longest_segment_midpoint(pts, vertex_list)
            mx = max(115.0, min(page_w - 115.0, mx))
            my = max(24.0, min(page_h - 24.0, my))
            fcol = st.get("fontColor", col)
            fsz = float(st.get("fontSize", "10"))
            lbl_html = e["value"]
            lbl_style = (
                f"position:absolute; left:{mx}px; top:{my}px; transform:translate(-50%, -50%); "
                f"background:rgba(255,255,255,0.95); border:1px solid {col}; border-radius:4px; "
                f"padding:1.5px 5px; color:{fcol}; font-size:{fsz}px; font-weight:700; "
                f"line-height:1.15; text-align:center; white-space:nowrap; z-index:20; "
                f"box-shadow:0 1px 2px rgba(0,0,0,0.08);"
            )
            edge_label_divs.append(f'<div style="{lbl_style}">{lbl_html}</div>')

    html_doc = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: {page_w}px;
    height: {page_h}px;
    background: #FFFFFF;
    font-family: 'Segoe UI', Arial, sans-serif;
    position: relative;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }}
  code {{
    font-family: Consolas, monospace;
    background: rgba(14, 40, 65, 0.08);
    padding: 0 3px;
    border-radius: 3px;
    font-weight: 700;
  }}
</style>
</head>
<body>
  <div style="position:absolute;left:0;top:0;width:{page_w}px;height:{page_h}px;z-index:10;">
    {''.join(vertex_divs)}
  </div>
  <svg width="{page_w}" height="{page_h}" style="position:absolute;left:0;top:0;z-index:15;pointer-events:none;">
    <defs>{''.join(defs_html)}</defs>
    {''.join(svg_edges)}
  </svg>
  <div style="position:absolute;left:0;top:0;width:{page_w}px;height:{page_h}px;z-index:20;">
    {''.join(edge_label_divs)}
  </div>
</body>
</html>
"""
    return html_doc, page_w, page_h


def find_browser_exe() -> str:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Could not find Microsoft Edge or Google Chrome for headless rendering.")


def render_html_to_png(browser_exe: str, html_path: str, png_path: str, w: int, h: int, scale: int = 2):
    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    cmd = [
        browser_exe,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--force-device-scale-factor={scale}",
        f"--window-size={w},{h}",
        f"--screenshot={png_path}",
        html_path
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def crop_scaled_png(src_png: str, dst_png: str, box: tuple, scale: int = 2):
    """Cắt vùng ảnh (x1, y1, x2, y2) theo tọa độ gốc Draw.io nhân với hệ số scale."""
    os.makedirs(os.path.dirname(dst_png), exist_ok=True)
    with Image.open(src_png) as im:
        x1, y1, x2, y2 = [int(v * scale) for v in box]
        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(im.width, x2)
        y2 = min(im.height, y2)
        cropped = im.crop((x1, y1, x2, y2))
        cropped.save(dst_png, dpi=(300, 300))


def main():
    base_dir = r"D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\SE_Hoc"
    drawio_dir = os.path.join(base_dir, "drawio")
    png_export_dir = os.path.join(drawio_dir, "png_exports")
    media_dir = os.path.join(base_dir, "assets_media")
    backup_dir = os.path.join(media_dir, "legacy_backup")
    html_tmp_dir = os.path.join(drawio_dir, "_tmp_html")

    os.makedirs(png_export_dir, exist_ok=True)
    os.makedirs(media_dir, exist_ok=True)
    os.makedirs(backup_dir, exist_ok=True)
    os.makedirs(html_tmp_dir, exist_ok=True)

    # 1. Sao lưu các file ảnh cũ bị lệch số liệu trong assets_media/
    legacy_files = [
        "srs_s05_sh2.png",
        "srs_zone1_top.png",
        "srs_zone2_mid.png",
        "srs_zone3_bot.png",
        "srs_s09_sh3.png",
    ]
    for lf in legacy_files:
        src_lf = os.path.join(media_dir, lf)
        dst_lf = os.path.join(backup_dir, lf)
        if os.path.exists(src_lf) and not os.path.exists(dst_lf):
            shutil.copy2(src_lf, dst_lf)
            print(f"[BACKUP] Backed up legacy image: {lf} -> legacy_backup/{lf}")

    browser_exe = find_browser_exe()
    print(f"[INFO] Using browser for 300 DPI rendering: {browser_exe}")

    scale = 2
    drawio_files = [
        "01_Luu_Do_Du_An_6_Khoi_7_Cong_EVLEP003_HBK.drawio",
        "02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model.drawio",
        "03_Kien_Truc_PDS_IEC_61800_2_Solution_C.drawio",
        "04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C.drawio",
        "05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS.drawio",
        "06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.drawio",
        "07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS.drawio",
        "08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1.drawio",
        "09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM.drawio",
        "10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink.drawio",
    ]

    full_pngs = {}
    for df in drawio_files:
        d_path = os.path.join(drawio_dir, df)
        stem = os.path.splitext(df)[0]
        html_str, pw, ph = drawio_to_html(d_path)
        html_path = os.path.join(html_tmp_dir, f"{stem}.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_str)

        out_png = os.path.join(png_export_dir, f"{stem}.png")
        render_html_to_png(browser_exe, html_path, out_png, pw, ph, scale=scale)
        full_pngs[stem] = out_png
        print(f"[OK] Rendered full 300-DPI PNG: {out_png} ({pw*scale}x{ph*scale} px)")

    # 2. Tạo các bản cắt (Cropped Regions) tối ưu tỷ lệ khung hình cho từng Slide của Khối 0 & Khối 1
    # (a) Khối 0 — Slide 13 & Backup B0-7:
    crop_scaled_png(
        full_pngs["03_Kien_Truc_PDS_IEC_61800_2_Solution_C"],
        os.path.join(media_dir, "drawio_03_pds_iec61800.png"),
        (20, 88, 1580, 1028), scale=scale
    )
    crop_scaled_png(
        full_pngs["04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C"],
        os.path.join(media_dir, "drawio_04_rfoc_scurve.png"),
        (20, 84, 1730, 978), scale=scale
    )
    crop_scaled_png(
        full_pngs["01_Luu_Do_Du_An_6_Khoi_7_Cong_EVLEP003_HBK"],
        os.path.join(media_dir, "drawio_01_evlep003_6blocks.png"),
        (15, 15, 1835, 1305), scale=scale
    )
    crop_scaled_png(
        full_pngs["02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model"],
        os.path.join(media_dir, "drawio_02_vmodel_full.png"),
        (20, 84, 1630, 1125), scale=scale
    )
    crop_scaled_png(
        full_pngs["02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model"],
        os.path.join(media_dir, "drawio_02_partA_doc_trace.png"),
        (20, 84, 1630, 508), scale=scale
    )
    crop_scaled_png(
        full_pngs["02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model"],
        os.path.join(media_dir, "drawio_02_partB_vmodel.png"),
        (20, 514, 1630, 1125), scale=scale
    )

    # (b) Khối 1 — Slide 03 (Boundary Diagram Full):
    boundary_crop_path = os.path.join(media_dir, "drawio_05_boundary_srs.png")
    crop_scaled_png(
        full_pngs["05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS"],
        boundary_crop_path,
        (20, 84, 1630, 1148), scale=scale
    )
    shutil.copy2(boundary_crop_path, os.path.join(media_dir, "srs_s05_sh2.png"))

    # (c) Khối 1 — Slide 04 (3 Phân vùng cắt ngang chuẩn từ Boundary 05 & 10 Giao diện 06):
    # Zone 1: Các thực thể ngoài ranh giới (Lưới 380V±10%, Người vận hành/PLC, Tải treo Q=12,222kg h=12m & giao diện vào)
    crop_scaled_png(
        full_pngs["05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS"],
        os.path.join(media_dir, "srs_zone1_top.png"),
        (20, 84, 1630, 360), scale=scale
    )
    # Zone 2: Ranh giới hệ thống In-Scope (Phân hệ Biến tần CDM + Chopper R_h + CU & Phân hệ Chấp hành ĐC KĐB S3-40% + Phanh + Hộp số η=0.96 + Bánh xe d=0.25m + 01 Encoder)
    crop_scaled_png(
        full_pngs["05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS"],
        os.path.join(media_dir, "srs_zone2_mid.png"),
        (20, 360, 1630, 935), scale=scale
    )
    # Zone 3: Sơ đồ 7 phần tử In-Scope & 10 Giao diện Vật lý [P], [E], [I], [M] + Đầu ra Động học CTQ
    crop_scaled_png(
        full_pngs["06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG"],
        os.path.join(media_dir, "srs_zone3_bot.png"),
        (45, 232, 1555, 978), scale=scale
    )
    crop_scaled_png(
        full_pngs["06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG"],
        os.path.join(media_dir, "drawio_06_boundary_10if.png"),
        (20, 84, 1580, 1075), scale=scale
    )

    # (d) Khối 1 — Slide 05 (P-Diagram 5 Khối Six Sigma):
    pdiag_crop_path = os.path.join(media_dir, "drawio_07_pdiagram_srs.png")
    crop_scaled_png(
        full_pngs["07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS"],
        pdiag_crop_path,
        (25, 86, 1675, 1095), scale=scale
    )
    shutil.copy2(pdiag_crop_path, os.path.join(media_dir, "srs_s09_sh3.png"))

    # (e) Khối 1 — Slide 08 (Logic Phanh 0 rpm & Stop Cat. 1) & Slide 10 (Phễu RTM 2 chiều):
    crop_scaled_png(
        full_pngs["09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM"],
        os.path.join(media_dir, "drawio_09_part1_brake_logic.png"),
        (20, 84, 1630, 486), scale=scale
    )
    crop_scaled_png(
        full_pngs["09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM"],
        os.path.join(media_dir, "drawio_09_part1_steps_only.png"),
        (25, 86, 1625, 358), scale=scale
    )
    crop_scaled_png(
        full_pngs["09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM"],
        os.path.join(media_dir, "drawio_09_part2_rtm_funnel.png"),
        (20, 500, 1630, 1050), scale=scale
    )
    # Render bản Phễu RTM dọc (700x1060 px, tỷ lệ 3.55:5.43) chuyên dụng cho Cột trái Slide 10 Khối 1:
    rtm_v_html = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { width: 700px; height: 1060px; background: #F8FAFC; font-family: 'Segoe UI', Arial, sans-serif; padding: 14px 16px; position: relative; overflow: hidden; }
  .hdr { background: #0E2841; color: #FFFFFF; font-weight: 700; font-size: 16px; text-align: center; padding: 10px 12px; border-radius: 8px; border: 2px solid #08192B; margin-bottom: 12px; }
  .tier { border-radius: 10px; padding: 12px 16px; position: relative; box-shadow: 0 2px 5px rgba(14,40,65,0.08); }
  .tier-title { font-size: 15.5px; font-weight: 700; margin-bottom: 6px; padding-bottom: 5px; border-bottom: 1.5px solid rgba(0,0,0,0.18); display: flex; justify-content: space-between; align-items: center; }
  .badge { font-size: 12.5px; padding: 2px 8px; border-radius: 4px; color: #FFF; font-weight: 700; }
  .tier-body { font-size: 13.5px; line-height: 1.38; font-weight: 500; }
  .conn { height: 40px; display: flex; justify-content: center; align-items: center; gap: 26px; font-size: 12.5px; font-weight: 700; }
  .down-pill { background: #E8F1F8; color: #156082; border: 1.5px solid #156082; border-radius: 5px; padding: 3px 10px; }
  .up-pill { background: #F3E8FF; color: #6B21A8; border: 1.5px solid #6B21A8; border-radius: 5px; padding: 3px 10px; }
  .rule-box { margin-top: 12px; background: #FFF2CC; border: 2px dashed #B45309; border-radius: 8px; padding: 10px 14px; font-size: 13px; line-height: 1.35; color: #7C2D12; }
  code { font-family: Consolas, monospace; background: rgba(14,40,65,0.09); padding: 0 4px; border-radius: 3px; font-weight: 700; }
</style></head><body>
  <div class="hdr">PHỄU TRUY XUẤT 2 CHIỀU 4 TẦNG (BIDIRECTIONAL RTM)<br><span style="font-size:12.5px;font-weight:500;color:#BAE6FD;">ISO/IEC/IEEE 29148 — 0% Orphan &amp; 0% Gold-Plating</span></div>

  <div class="tier" style="background:#FFF2CC;border:2.2px solid #B45309;color:#7C2D12;width:100%;">
    <div class="tier-title"><span>TẦNG 1: STAKEHOLDER NEEDS [N]</span><span class="badge" style="background:#B45309;">06 Nhu cầu gốc</span></div>
    <div class="tier-body">
      • <b>N1 (Chống lắc &amp; Đậu chính xác):</b> Tải treo <code>Q = 12,222 kg</code>, cáp <code>h = 12 m</code>, dừng <code>±2 mm</code><br>
      • <b>N2 (Động học S-Curve):</b> <code>v = 0.12 m/s</code>, <code>|a| ≤ 0.50 m/s²</code>, <code>|j| ≤ 2.00 m/s³</code><br>
      • <b>N3 (Chu kỳ S3-40% &amp; Phanh):</b> Khóa <code>0 rpm</code>, <code>Stop Cat. 1</code>; <b>N4:</b> Lưới <code>380V ±10%</code><br>
      • <b>N5 (Tích hợp cơ khí):</b> <code>η = 0.96</code>, <code>d = 0.25 m</code>, <code>01 Encoder</code>; <b>N6:</b> Cắt trục độc lập
    </div>
  </div>

  <div class="conn">
    <span class="down-pill">⬇ Phân rã (Derives To)</span>
    <span class="up-pill">⬆ Truy ngược (Satisfies 100%)</span>
  </div>

  <div class="tier" style="background:#DAE8FC;border:2.2px solid #156082;color:#0E2841;width:95%;margin:0 auto;">
    <div class="tier-title"><span>TẦNG 2: SYSTEM REQUIREMENTS [S]</span><span class="badge" style="background:#156082;">19 Yêu cầu (SYS-01 ÷ SYS-19)</span></div>
    <div class="tier-body">
      • <b>FUNC (05):</b> <code>SYS-01</code> (S3-40%), <code>SYS-02</code> (0 rpm), <code>SYS-03</code> (4G), <code>SYS-04</code> (S-Curve), <code>SYS-05</code> (Decoupled)<br>
      • <b>PERF (05):</b> <code>SYS-06</code> (v±2%), <code>SYS-07</code> (|a|≤0.5), <code>SYS-08</code> (|j|≤2.0), <code>SYS-09</code> (±2mm), <code>SYS-10</code> (150% M_đm)<br>
      • <b>INTF (04):</b> <code>SYS-11..14</code> (380V, Encoder 1024 PPR, Phanh, Khớp nối) | <b>SAFE/ENV/CONF (05):</b> <code>SYS-15..19</code>
    </div>
  </div>

  <div class="conn">
    <span class="down-pill">⬇ Cấp phát (Allocated To)</span>
    <span class="up-pill">⬆ Hiện thực hóa (Realizes)</span>
  </div>

  <div class="tier" style="background:#D5E8D4;border:2.2px solid #1E6B38;color:#0F3E1E;width:90%;margin:0 auto;">
    <div class="tier-title"><span>TẦNG 3: SUBSYSTEM ALLOCATION [SS]</span><span class="badge" style="background:#1E6B38;">12 Phân hệ (Khối 2 ÷ Khối 4)</span></div>
    <div class="tier-body">
      • <b>Cơ học &amp; Động cơ (Khối 2):</b> <code>SUB-MOTOR-01</code>, <code>SUB-MECH-01</code>, <code>SUB-BRAKE-01</code><br>
      • <b>Công suất &amp; Nhiệt (Khối 3):</b> <code>SUB-INV-01</code> (IGBT), <code>SUB-DBR-01</code> (Chopper + R_h &lt; 780V), <code>SUB-THM-01</code><br>
      • <b>Điều khiển &amp; Bảo vệ (Khối 4):</b> <code>SUB-CTRL-01</code> (S-Curve), <code>SUB-CTRL-02</code> (RFOC), <code>SUB-SEQ-01/02</code>, <code>SUB-PROT-01/02</code>
    </div>
  </div>

  <div class="conn">
    <span class="down-pill">⬇ Kiểm chứng (Verified By)</span>
    <span class="up-pill">⬆ Bằng chứng Pass/Fail (12 TC)</span>
  </div>

  <div class="tier" style="background:#E1D5E7;border:2.2px solid #6B21A8;color:#3B0764;width:85%;margin:0 auto;">
    <div class="tier-title"><span>TẦNG 4: VERIFICATION &amp; VALIDATION [V]</span><span class="badge" style="background:#6B21A8;">12 Test Cases (Khối 5)</span></div>
    <div class="tier-body">
      • <b>Analysis [A] (05 TC):</b> <code>TC-01</code> (RMS S3-40%), <code>TC-04</code> (Chopper R_h), <code>TC-07/08</code> (Nhiệt/Bền), <code>TC-12</code> (THD)<br>
      • <b>Simulation [S] (07 TC):</b> <code>TC-02</code> (S-Curve v,a,j), <code>TC-03</code> (Zero-Speed Brake), <code>TC-05/06/09/10/11</code> (Bám v, ±2mm, Stop Cat.1)
    </div>
  </div>

  <div class="rule-box">
    <b>QUY TẮC KIỂM TOÁN MA TRẬN RTM (GATE 1 AUDIT):</b><br>
    ✔ <b>Truy xuất Xuôi (Forward):</b> Mọi <code>N1 ÷ N6</code> đều có ít nhất 1 <code>SYS-xx</code> &amp; <code>TC-xx</code> kiểm chứng (0% Bỏ sót).<br>
    ✔ <b>Truy xuất Ngược (Backward):</b> Mọi <code>SUB-xx</code> &amp; <code>SYS-xx</code> đều bắt nguồn từ <code>N1 ÷ N6</code> (0% Gold-Plating).
  </div>
</body></html>"""
    rtm_v_html_path = os.path.join(html_tmp_dir, "rtm_funnel_vertical.html")
    with open(rtm_v_html_path, "w", encoding="utf-8") as f:
        f.write(rtm_v_html)
    render_html_to_png(browser_exe, rtm_v_html_path, os.path.join(media_dir, "drawio_09_rtm_funnel_vertical.png"), 700, 1060, scale=scale)


    # (f) Khối 1 — Slide 14 (Sơ đồ khối trích xuất a(t) & bộ lọc G_d(s) trên MATLAB/Simulink):
    crop_scaled_png(
        full_pngs["10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink"],
        os.path.join(media_dir, "drawio_10_simulink_jerk_full.png"),
        (20, 86, 1630, 950), scale=scale
    )
    crop_scaled_png(
        full_pngs["10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink"],
        os.path.join(media_dir, "drawio_10_simulink_block_only.png"),
        (20, 310, 1630, 742), scale=scale
    )

    # (g) Lưu đồ kịch bản Khối 0 & WBS 1.0 (Tab 8):
    crop_scaled_png(
        full_pngs["08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1"],
        os.path.join(media_dir, "drawio_08_part1_block0_deck.png"),
        (20, 84, 1630, 578), scale=scale
    )
    crop_scaled_png(
        full_pngs["08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1"],
        os.path.join(media_dir, "drawio_08_part2_wbs1_flow.png"),
        (20, 590, 1630, 1052), scale=scale
    )

    # Xóa thư mục tạm HTML
    shutil.rmtree(html_tmp_dir, ignore_errors=True)
    print("[DONE] All 10 Draw.io diagrams and slide-optimized crops rendered successfully!")


if __name__ == "__main__":
    main()
