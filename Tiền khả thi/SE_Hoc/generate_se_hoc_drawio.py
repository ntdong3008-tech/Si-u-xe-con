# -*- coding: utf-8 -*-
"""
Script tạo bộ sơ đồ, lưu đồ và diagram chuẩn Draw.io (.drawio XML)
trích xuất 100% từ thư mục SE_Hoc (Nhóm 8.5-EMG — Đề x = 2).
Bao gồm 1 file Master tích hợp 10 tab (multi-page) và 10 file .drawio độc lập.
"""

import os
import sys
import xml.etree.ElementTree as ET
from xml.dom import minidom

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class DrawioPage:
    def __init__(self, page_id: str, name: str, width: int = 1600, height: int = 1100, math: int = 0):
        self.page_id = page_id
        self.name = name
        self.width = width
        self.height = height
        self.math = math
        self.cells = []
        self._id_counter = 10

    def _next_id(self, prefix: str = "c") -> str:
        self._id_counter += 1
        return f"{prefix}_{self._id_counter}"

    def add_vertex(self, x: float, y: float, w: float, h: float, value: str, style: str, cell_id: str = None, parent: str = "1") -> str:
        cid = cell_id or self._next_id("v")
        self.cells.append({
            "type": "vertex",
            "id": cid,
            "parent": parent,
            "value": value,
            "style": style,
            "x": x, "y": y, "w": w, "h": h
        })
        return cid

    def add_edge(self, source: str = None, target: str = None, value: str = "", style: str = "",
                 points: list = None, source_pt: tuple = None, target_pt: tuple = None,
                 offset: tuple = None, cell_id: str = None, parent: str = "1") -> str:
        cid = cell_id or self._next_id("e")
        self.cells.append({
            "type": "edge",
            "id": cid,
            "parent": parent,
            "source": source,
            "target": target,
            "value": value,
            "style": style,
            "points": points or [],
            "source_pt": source_pt,
            "target_pt": target_pt,
            "offset": offset
        })
        return cid

    def to_xml_element(self) -> ET.Element:
        diag = ET.Element("diagram", id=self.page_id, name=self.name)
        model = ET.SubElement(
            diag, "mxGraphModel",
            dx="1420", dy="900", grid="1", gridSize="10", guides="1",
            tooltips="1", connect="1", arrows="1", fold="1", page="1",
            pageScale="1", pageWidth=str(self.width), pageHeight=str(self.height),
            math=str(self.math), shadow="0"
        )
        root = ET.SubElement(model, "root")
        ET.SubElement(root, "mxCell", id="0")
        ET.SubElement(root, "mxCell", id="1", parent="0")

        for c in self.cells:
            if c["type"] == "vertex":
                cell = ET.SubElement(
                    root, "mxCell",
                    id=c["id"], value=c["value"], style=c["style"],
                    vertex="1", parent=c["parent"]
                )
                ET.SubElement(
                    cell, "mxGeometry",
                    x=str(c["x"]), y=str(c["y"]),
                    width=str(c["w"]), height=str(c["h"]),
                    attrib={"as": "geometry"}
                )
            elif c["type"] == "edge":
                attrs = {
                    "id": c["id"],
                    "value": c["value"],
                    "style": c["style"],
                    "edge": "1",
                    "parent": c["parent"]
                }
                if c["source"]:
                    attrs["source"] = c["source"]
                if c["target"]:
                    attrs["target"] = c["target"]
                cell = ET.SubElement(root, "mxCell", **attrs)
                geom_attrs = {"relative": "1", "as": "geometry"}
                geom = ET.SubElement(cell, "mxGeometry", **geom_attrs)
                if c["source_pt"]:
                    ET.SubElement(geom, "mxPoint", x=str(c["source_pt"][0]), y=str(c["source_pt"][1]), attrib={"as": "sourcePoint"})
                if c["target_pt"]:
                    ET.SubElement(geom, "mxPoint", x=str(c["target_pt"][0]), y=str(c["target_pt"][1]), attrib={"as": "targetPoint"})
                if c["points"]:
                    arr = ET.SubElement(geom, "Array", attrib={"as": "points"})
                    for px, py in c["points"]:
                        ET.SubElement(arr, "mxPoint", x=str(px), y=str(py))
                if c["offset"]:
                    ET.SubElement(geom, "mxPoint", x=str(c["offset"][0]), y=str(c["offset"][1]), attrib={"as": "offset"})
        return diag


def save_drawio(pages: list, filepath: str):
    mxfile = ET.Element("mxfile", host="app.diagrams.net", version="24.0.0", pages=str(len(pages)))
    for p in pages:
        mxfile.append(p.to_xml_element())
    raw_xml = ET.tostring(mxfile, encoding="utf-8")
    parsed = minidom.parseString(raw_xml)
    pretty_xml = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    # Remove extra blank lines if any
    lines = [line for line in pretty_xml.splitlines() if line.strip()]
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ==============================================================================
# CÁC BẢNG MÀU & STYLE CHUẨN ĐHBKHN (HUST) & DRAW.IO
# ==============================================================================
S_HEADER_BANNER = "rounded=1;whiteSpace=wrap;html=1;fillColor=#0E2841;strokeColor=#0E2841;fontColor=#FFFFFF;fontStyle=1;fontSize=15;align=center;verticalAlign=middle;arcSize=6;"
S_SUB_BANNER = "rounded=1;whiteSpace=wrap;html=1;fillColor=#FDF2F2;strokeColor=#C00000;fontColor=#C00000;fontStyle=1;fontSize=12;align=center;verticalAlign=middle;arcSize=8;"

S_CONTAINER_GRAY = "rounded=1;whiteSpace=wrap;html=1;dashed=1;dashPattern=8 4;fillColor=#F8F9FA;strokeColor=#666666;strokeWidth=2;align=left;verticalAlign=top;spacingLeft=14;spacingTop=10;fontStyle=1;fontSize=13;fontColor=#333333;arcSize=4;"
S_CONTAINER_BLUE = "rounded=1;whiteSpace=wrap;html=1;dashed=0;fillColor=#EDF4FC;strokeColor=#1B4F72;strokeWidth=2.5;align=left;verticalAlign=top;spacingLeft=14;spacingTop=10;fontStyle=1;fontSize=13;fontColor=#0E2841;arcSize=4;"
S_CONTAINER_PURPLE = "rounded=1;whiteSpace=wrap;html=1;dashed=0;fillColor=#F5EEF8;strokeColor=#7D3C98;strokeWidth=2;align=left;verticalAlign=top;spacingLeft=14;spacingTop=10;fontStyle=1;fontSize=13;fontColor=#4A235A;arcSize=4;"
S_CONTAINER_GREEN = "rounded=1;whiteSpace=wrap;html=1;dashed=0;fillColor=#EAFAF1;strokeColor=#196F3D;strokeWidth=2;align=left;verticalAlign=top;spacingLeft=14;spacingTop=10;fontStyle=1;fontSize=13;fontColor=#145A32;arcSize=4;"
S_CONTAINER_YELLOW = "rounded=1;whiteSpace=wrap;html=1;dashed=1;dashPattern=6 4;fillColor=#FEF9E7;strokeColor=#B7950B;strokeWidth=1.8;align=left;verticalAlign=top;spacingLeft=12;spacingTop=8;fontStyle=1;fontSize=12;fontColor=#7D6608;arcSize=4;"

S_BOX_BLUE = "rounded=1;whiteSpace=wrap;html=1;fillColor=#DAE8FC;strokeColor=#6C8EBF;strokeWidth=1.5;fontColor=#0E2841;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_BLUE_LEFT = "rounded=1;whiteSpace=wrap;html=1;fillColor=#DAE8FC;strokeColor=#6C8EBF;strokeWidth=1.5;fontColor=#0E2841;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"
S_BOX_YELLOW = "rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF2CC;strokeColor=#D6B656;strokeWidth=1.5;fontColor=#333333;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_YELLOW_LEFT = "rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF2CC;strokeColor=#D6B656;strokeWidth=1.5;fontColor=#333333;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"
S_BOX_GREEN = "rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;strokeWidth=1.5;fontColor=#145A32;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_GREEN_LEFT = "rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;strokeWidth=1.5;fontColor=#145A32;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"
S_BOX_RED = "rounded=1;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#B85450;strokeWidth=1.5;fontColor=#78281F;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_RED_LEFT = "rounded=1;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#B85450;strokeWidth=1.5;fontColor=#78281F;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"
S_BOX_PURPLE = "rounded=1;whiteSpace=wrap;html=1;fillColor=#E1D5E7;strokeColor=#9673A6;strokeWidth=1.5;fontColor=#4A235A;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_PURPLE_LEFT = "rounded=1;whiteSpace=wrap;html=1;fillColor=#E1D5E7;strokeColor=#9673A6;strokeWidth=1.5;fontColor=#4A235A;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"
S_BOX_NAVY = "rounded=1;whiteSpace=wrap;html=1;fillColor=#0E2841;strokeColor=#0E2841;strokeWidth=1.5;fontColor=#FFFFFF;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_CRIMSON = "rounded=1;whiteSpace=wrap;html=1;fillColor=#C00000;strokeColor=#900000;strokeWidth=1.5;fontColor=#FFFFFF;fontSize=12;align=center;verticalAlign=middle;"
S_BOX_WHITE = "rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#0E2841;strokeWidth=1.5;fontColor=#202122;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingRight=8;spacingTop=8;"

S_GATE_RHOMBUS = "rhombus;whiteSpace=wrap;html=1;fillColor=#FFF2CC;strokeColor=#C00000;strokeWidth=2;fontColor=#0E2841;fontSize=11;align=center;verticalAlign=middle;"
S_OVAL_START = "ellipse;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#196F3D;strokeWidth=2;fontColor=#145A32;fontStyle=1;fontSize=12;align=center;verticalAlign=middle;"
S_OVAL_END_PASS = "ellipse;whiteSpace=wrap;html=1;fillColor=#DAE8FC;strokeColor=#0E2841;strokeWidth=2.5;fontColor=#0E2841;fontStyle=1;fontSize=12;align=center;verticalAlign=middle;"
S_OVAL_END_FAIL = "ellipse;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#C00000;strokeWidth=2;fontColor=#78281F;fontStyle=1;fontSize=12;align=center;verticalAlign=middle;"

S_EDGE_MAIN = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#0E2841;endArrow=classic;fontColor=#0E2841;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"
S_EDGE_PASS = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2.5;strokeColor=#196F3D;endArrow=classic;fontColor=#196F3D;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"
S_EDGE_FAIL = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;dashed=1;dashPattern=6 4;strokeWidth=1.5;strokeColor=#C00000;endArrow=classic;fontColor=#C00000;fontSize=10;fontStyle=2;labelBackgroundColor=#FFFFFF;"
S_EDGE_POWER = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=3;strokeColor=#C00000;endArrow=block;endFill=1;fontColor=#C00000;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"
S_EDGE_MECH = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=3;strokeColor=#1F618D;endArrow=block;endFill=1;fontColor=#1F618D;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"
S_EDGE_SIG = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;dashed=1;dashPattern=6 4;strokeWidth=1.8;strokeColor=#196F3D;endArrow=classic;fontColor=#145A32;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"
S_EDGE_THM = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;dashed=1;dashPattern=4 4;strokeWidth=1.8;strokeColor=#D35400;endArrow=classic;fontColor=#A04000;fontSize=10;fontStyle=1;labelBackgroundColor=#FFFFFF;"


# ==============================================================================
# TAB 1: LƯU ĐỒ DỰ ÁN 6 KHỐI - 7 CỔNG (EVLEP003_HBK v1.8.2 — FLOW_TRANSCRIPT.md)
# ==============================================================================
def build_tab1_project_flowchart() -> DrawioPage:
    p = DrawioPage("tab1_evlep003", "1. Lưu đồ 6 Khối 7 Cổng (EVLEP003)", width=1850, height=1320)

    # Khung bản vẽ ISO 5457
    p.add_vertex(20, 20, 1810, 1280, "", "rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#0E2841;strokeWidth=2;")

    # Header Trái & Phải
    p.add_vertex(
        40, 35, 1180, 65,
        "<b>EVLEP003_HBK — CHI TIẾT LUỒNG PRE-A → EVT: TỪ KHỞI ĐỘNG ĐẾN CỔNG SAR-EVT</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>6 nhóm công việc cốt lõi (đọc độc lập) · 7 cổng soát xét · tra cứu HBK §/Bảng/Phụ lục A khi cần tiêu chí định lượng và biểu mẫu</font>",
        S_HEADER_BANNER
    )
    p.add_vertex(
        1240, 35, 570, 65,
        "<b>QUY CHUẨN BẢN VẼ KỸ THUẬT (ISO)</b><br>"
        "NÉT VẼ: ISO 128-2:2020 · CHỮ: ISO 3098<br>"
        "KHUNG &amp; LƯỚI VÙNG: ISO 5457 · KHUNG TÊN: ISO 7200",
        "rounded=1;whiteSpace=wrap;html=1;fillColor=#F2F4F8;strokeColor=#0E2841;strokeWidth=1.5;fontColor=#0E2841;fontSize=11;align=center;verticalAlign=middle;"
    )

    # --- HÀNG 1 (Y = 140 .. 310): KHỞI ĐỘNG -> KHỐI 0 -> CỔNG MCR -> KHỐI 1 ---
    v_start = p.add_vertex(50, 190, 160, 80, "<b>KHỞI ĐỘNG</b><br>Nhu cầu thị trường", S_OVAL_START, "v_start")

    v_k0 = p.add_vertex(
        340, 145, 390, 170,
        "<b>0 · TIỀN KHẢ THI (Pre-A) — §4.2, §4.3, §5.1</b><hr>"
        "• Đăng ký mã dự án · CTO ký quyết định lập CFT<br>"
        "• Lập BCA sơ bộ kèm TRL và tuyên bố khả thi SX kèm MRL<br>"
        "• Soạn PRD dự thảo · Điều lệ &amp; SOW có mục tiêu QCD đo được<br>"
        "• Ghi tối thiểu 5 rủi ro kỹ thuật / tiến độ vào sổ RRM",
        S_BOX_BLUE_LEFT, "v_k0"
    )

    g_mcr = p.add_vertex(
        850, 155, 220, 150,
        "<b>MCR (CTO)</b><br>"
        "Bài toán KD có<br>đáng đầu tư?<br>"
        "<b>→ Điều lệ hiệu lực</b><br>"
        "<font color='#666666'>(TRL 1–2)</font>",
        S_GATE_RHOMBUS, "g_mcr"
    )

    v_k1 = p.add_vertex(
        1320, 145, 410, 170,
        "<b>1 · EVT — YÊU CẦU HỆ THỐNG — §5.2</b><hr>"
        "• Viết SRS baseline A — mọi yêu cầu phải đo được<br>"
        "• Khóa PRD trước khi đóng băng SRS; truy xuất SRS → PRD<br>"
        "• Lập DVP&amp;R L0 + RTM ánh xạ 100 % yêu cầu<br>"
        "• Dựng sơ đồ biên &amp; P-Diagram; chốt sơ bộ CTQ / CTS",
        S_BOX_BLUE_LEFT, "v_k1"
    )

    # Edges Hàng 1
    p.add_edge("v_start", "v_k0", "I: RFQ · SOR · VOC<br>hoặc ý tưởng nội bộ",
               S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("v_k0", "g_mcr", "",
               S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("g_mcr", "v_k1", "ĐẠT hoặc ĐẠT CÓ ĐIỀU KIỆN<br>— Điều lệ có hiệu lực",
               S_EDGE_PASS + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("g_mcr", "v_k0", "KHÔNG ĐẠT — cập nhật BCA / Điều lệ",
               S_EDGE_FAIL + "exitX=0.5;exitY=1;entryX=0.5;entryY=1;",
               points=[(960, 345), (535, 345)])

    # --- HÀNG 2 (Y = 400 .. 570): CỔNG SRR-EVT -> KHỐI 2 -> CỔNG PDR-EVT -> KHỐI 3 ---
    g_srr = p.add_vertex(
        1415, 410, 220, 150,
        "<b>SRR-EVT (SE Lead)</b><br>"
        "Yêu cầu đã đủ &amp;<br>đo được chưa?<br>"
        "<b>→ Đóng băng SRS</b><br>"
        "<font color='#666666'>(TRL 3)</font>",
        S_GATE_RHOMBUS, "g_srr"
    )

    v_k2 = p.add_vertex(
        830, 400, 390, 170,
        "<b>2 · EVT — KIẾN TRÚC — §5.3</b><hr>"
        "• Lập SAD + ICD thể hiện đủ 7 sơ đồ kỹ thuật cốt lõi<br>"
        "• Dựng BOM sơ bộ 3 cấp; chốt linh kiện độc cung, đặt long-lead<br>"
        "• Chạy DFMEA L1 — xử lý hết hạng mục AP = Cao<br>"
        "• Phân tích trade-off kiến trúc và Creepage / Clearance",
        S_BOX_YELLOW_LEFT, "v_k2"
    )

    g_pdr = p.add_vertex(
        480, 410, 220, 150,
        "<b>PDR-EVT (SE Lead)</b><br>"
        "Kiến trúc đã chốt<br>&amp; khả thi chưa?<br>"
        "<b>→ Đóng băng SAD/ICD</b><br>"
        "<font color='#666666'>(TRL 3–4)</font>",
        S_GATE_RHOMBUS, "g_pdr"
    )

    v_k3 = p.add_vertex(
        50, 400, 350, 170,
        "<b>3 · EVT — THIẾT KẾ CHI TIẾT — §5.4</b><hr>"
        "• Ra Schematic, Gerber, 3D vỏ &amp; đồ gá, SDD, HSI<br>"
        "• Chứng minh biên an toàn: WCCA, SI/PI, mô phỏng nhiệt<br>"
        "• Hạ DFMEA và DVP&amp;R xuống cấp phân hệ; RTM bao phủ 100 %<br>"
        "• Nộp bảng ánh xạ V-Model: mỗi khối có phép thử đối xứng",
        S_BOX_YELLOW_LEFT, "v_k3"
    )

    # Edges Hàng 2
    p.add_edge("v_k1", "g_srr", "",
               S_EDGE_MAIN + "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
    p.add_edge("g_srr", "v_k1", "KHÔNG ĐẠT — sửa SRS / RTM",
               S_EDGE_FAIL + "exitX=1;exitY=0.5;entryX=1;entryY=0.5;",
               points=[(1790, 485), (1790, 230)])
    p.add_edge("g_srr", "v_k2", "ĐẠT hoặc<br>ĐẠT CÓ ĐIỀU KIỆN",
               S_EDGE_PASS + "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
    p.add_edge("v_k2", "g_pdr", "",
               S_EDGE_MAIN + "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
    p.add_edge("g_pdr", "v_k2", "KHÔNG ĐẠT — sửa kiến trúc / tối ưu BOM",
               S_EDGE_FAIL + "exitX=0.5;exitY=1;entryX=0.5;entryY=1;",
               points=[(590, 600), (1025, 600)])
    p.add_edge("g_pdr", "v_k3", "ĐẠT hoặc<br>ĐẠT CÓ ĐIỀU KIỆN",
               S_EDGE_PASS + "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")

    # --- HÀNG 3 (Y = 660 .. 830): CỔNG CDR-EVT -> KHỐI 4 -> CỔNG TRR-EVT -> KHỐI 5 ---
    g_cdr = p.add_vertex(
        115, 670, 220, 150,
        "<b>CDR-EVT (PE Lead)</b><br>"
        "Đủ chín để đặt<br>chế tạo mẫu chưa?<br>"
        "<b>→ Đóng băng TK chi tiết</b><br>"
        "<font color='#666666'>(TRL 4)</font>",
        S_GATE_RHOMBUS, "g_cdr"
    )

    v_k4 = p.add_vertex(
        520, 660, 390, 170,
        "<b>4 · EVT — CHUẨN BỊ THỬ NGHIỆM — §5.5</b><hr>"
        "• Lập kế hoạch thử chi tiết; hiệu chuẩn toàn bộ thiết bị đo<br>"
        "• Nghiệm thu đồ gá và kiểm kê đủ số lượng mẫu thử<br>"
        "• Đánh giá rủi ro thử nghiệm + kế hoạch dự phòng sự cố<br>"
        "• PE Lead ký xác nhận cấu hình mẫu đúng baseline đã khóa",
        S_BOX_GREEN_LEFT, "v_k4"
    )

    g_trr = p.add_vertex(
        990, 670, 220, 150,
        "<b>TRR-EVT (QE Lead)</b><br>"
        "Đủ điều kiện an toàn<br>để bắt đầu đo?<br>"
        "<b>→ Cấp quyền đo kiểm</b><br>"
        "<font color='#666666'>(TRL 4)</font>",
        S_GATE_RHOMBUS, "g_trr"
    )

    v_k5 = p.add_vertex(
        1360, 660, 380, 170,
        "<b>5 · EVT — TÍCH HỢP &amp; THỬ NGHIỆM — §5.6</b><hr>"
        "• Chế tạo, tích hợp mẫu EVT; chạy bench test theo DVP&amp;R<br>"
        "• Chạy liên tục không lỗi ≥ T_min giờ; đo hotspots thực tế<br>"
        "• Tiền kiểm SFC và EMC pre-scan đạt biên ≥ 6 dB<br>"
        "• Đóng hết NCR trọng yếu chu kỳ A; cập nhật RTM, ICD",
        S_BOX_GREEN_LEFT, "v_k5"
    )

    # Edges Hàng 3
    p.add_edge("v_k3", "g_cdr", "",
               S_EDGE_MAIN + "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
    p.add_edge("g_cdr", "v_k3", "KHÔNG ĐẠT — sửa TK chi tiết",
               S_EDGE_FAIL + "exitX=0;exitY=0.5;entryX=0.15;entryY=1;",
               points=[(60, 745), (60, 610), (102, 610)])
    p.add_edge("g_cdr", "v_k4", "ĐẠT hoặc<br>ĐẠT CÓ ĐIỀU KIỆN",
               S_EDGE_PASS + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("v_k4", "g_trr", "",
               S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("g_trr", "v_k4", "KHÔNG ĐẠT — hiệu chuẩn lại, bổ sung đồ gá",
               S_EDGE_FAIL + "exitX=0.5;exitY=1;entryX=0.5;entryY=1;",
               points=[(1100, 865), (715, 865)])
    p.add_edge("g_trr", "v_k5", "ĐẠT — được phép<br>bắt đầu đo kiểm",
               S_EDGE_PASS + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")

    # --- HÀNG 4 (Y = 920 .. 1070): CỔNG SIR-EVT -> CỔNG SAR-EVT -> DVT / HỦY DỰ ÁN ---
    g_sir = p.add_vertex(
        1440, 920, 220, 145,
        "<b>SIR-EVT (PM)</b><br>"
        "Tích hợp đã đạt<br>tiền kiểm chưa?<br>"
        "<font color='#666666'>(TRL 4–5)</font>",
        S_GATE_RHOMBUS, "g_sir"
    )

    g_sar = p.add_vertex(
        850, 920, 220, 145,
        "<b>SAR-EVT (CTO)</b><br>"
        "Nghiệm thu EVT,<br>cho sang DVT?<br>"
        "<font color='#666666'>(TRL 5)</font>",
        S_GATE_RHOMBUS, "g_sar"
    )

    v_dvt = p.add_vertex(
        420, 945, 220, 95,
        "<b>GIAI ĐOẠN DVT</b><br>Mẫu chu kỳ B",
        S_OVAL_END_PASS, "v_dvt"
    )

    v_cancel = p.add_vertex(
        80, 945, 230, 95,
        "<b>TẠM DỪNG / HỦY DỰ ÁN</b><br>§8.3 · §8.4",
        S_OVAL_END_FAIL, "v_cancel"
    )

    # Edges Hàng 4
    p.add_edge("v_k5", "g_sir", "",
               S_EDGE_MAIN + "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
    p.add_edge("g_sir", "v_k5", "KHÔNG ĐẠT — sửa mạch / FW,<br>tích hợp và tiền kiểm lại",
               S_EDGE_FAIL + "exitX=1;exitY=0.5;entryX=1;entryY=0.5;",
               points=[(1790, 992), (1790, 745)])
    p.add_edge("g_sir", "g_sar", "ĐẠT",
               S_EDGE_PASS + "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
    p.add_edge("g_sar", "v_dvt", "ĐẠT — nghiệm thu<br>mẫu EVT",
               S_EDGE_PASS + "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
    p.add_edge("g_sar", "v_k3", "KHÔNG ĐẠT — sửa thiết kế, chế tạo lại mẫu, đo lại từ TRR",
               S_EDGE_FAIL + "exitX=0.5;exitY=0;entryX=0.75;entryY=1;jumpStyle=arc;jumpSize=12;",
               points=[(960, 890), (380, 890), (380, 610), (312, 610)])
    p.add_edge("g_sar", "v_cancel", "HỦY DỰ ÁN — CTO quyết định",
               S_EDGE_FAIL + "exitX=0.5;exitY=1;entryX=0.5;entryY=1;",
               points=[(960, 1095), (195, 1095)])

    # --- HÀNG 5 (Y = 1125 .. 1280): CHÚ GIẢI, GHI CHÚ & KHUNG TÊN ISO 7200 ---
    p.add_vertex(
        40, 1125, 410, 155,
        "<b>CHÚ GIẢI — QUY ƯỚC NÉT (ISO 128-2:2020) [F1–F2]</b><hr>"
        "• <b>01.2 · liền đậm 0,5 mm:</b> dòng quy trình chính (ĐẠT)<br>"
        "• <b>02.1 · đứt mảnh 0,25 mm:</b> vòng lặp KHÔNG ĐẠT / Hủy<br>"
        "• <b>04.1 · gạch–chấm mảnh:</b> khung ghi chú, tham chiếu<br>"
        "• <b>Giao cắt không nối:</b> cung vượt (line jump)",
        S_BOX_WHITE
    )

    p.add_vertex(
        470, 1125, 790, 155,
        "<b>GHI CHÚ — TRA CỨU THÊM (không bắt buộc để vận hành) [F3–F5]</b><hr>"
        "<b>(1)</b> Bảng 7 quy định 4 kết quả cổng: Thông qua · Thông qua có điều kiện · KHÔNG ĐẠT (soát xét lại, §8.2) · Hủy dự án (§8.4). Nhánh Hủy áp dụng tại mọi cổng do CTO quyết định; bản vẽ chỉ thể hiện tại SAR-EVT để giữ độ rõ.<br>"
        "<b>(2)</b> Thẩm quyền ghi trong hình lấy theo Bảng 5. Lưu ý §5.2.2(d) và §5.3.2(h) còn quy định chữ ký CTO tại SRR-EVT / PDR-EVT — cần đối chiếu khi ký biên bản.<br>"
        "<b>(3)</b> Vòng lặp mẫu EVT ≤ 2 (Bảng 2); mỗi vòng mới phải mở ECR trình CCB (§9). Vượt ngưỡng, CTO đánh giá lại tính khả thi (§4.1.5c).<br>"
        "<b>(4)</b> TRL theo cổng: MCR 1–2 → SRR 3 → PDR 3–4 → CDR/TRR 4 → SIR 4–5 → SAR-EVT 5. Danh mục kiểm tra chi tiết: Phụ lục A.",
        S_BOX_WHITE
    )

    p.add_vertex(
        1280, 1125, 530, 155,
        "<b>KHUNG TÊN (TITLE BLOCK — ISO 7200) [F6–F8]</b><hr>"
        "• <b>Đơn vị:</b> EVSELab JSC / Bộ phận Kỹ thuật | <b>Bảo mật:</b> Nội bộ (Internal)<br>"
        "• <b>Mã tài liệu:</b> EVLEP003_HBK | <b>Phiên bản:</b> v1.8.2 — Chờ duyệt<br>"
        "• <b>Tên bản vẽ:</b> SƠ ĐỒ CHI TIẾT PRE-A → EVT (MCR → SRR → PDR → CDR → TRR → SIR → SAR-EVT)<br>"
        "• <b>Soạn thảo:</b> N. D. Đỉnh | <b>Soát xét:</b> QE Lead [chờ ký] | <b>Phê duyệt:</b> CTO [chờ ký]<br>"
        "• <b>Ngày phát hành:</b> 24.08.2026 | <b>Khổ giấy:</b> A3 (ngang) | <b>Tỷ lệ:</b> N/A | <b>Trang:</b> 1/1",
        "rounded=1;whiteSpace=wrap;html=1;fillColor=#F2F4F8;strokeColor=#0E2841;strokeWidth=2;fontColor=#0E2841;fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingTop=8;"
    )

    return p


# ==============================================================================
# TAB 2: CHUỖI TRUY XUẤT TÀI LIỆU & MÔ HÌNH CHỮ V (FLOW_PHAN_TICH.md & CAM_NANG_RTM.md)
# ==============================================================================
def build_tab2_traceability_vmodel() -> DrawioPage:
    p = DrawioPage("tab2_vmodel", "2. Chuỗi Truy xuất & V-Model", width=1650, height=1150)

    p.add_vertex(
        30, 20, 1590, 55,
        "<b>SƠ ĐỒ CHUỖI TRUY XUẤT HỒ SƠ KỸ THUẬT &amp; ÁNH XẠ ĐỐI XỨNG TRÊN MÔ HÌNH CHỮ V (V-MODEL)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: FLOW_PHAN_TICH.md (Mục 3A, 3B) &amp; CAM_NANG_RTM.md — Nhóm 8.5-EMG (Đề x = 2: Q = 12,222 kg)</font>",
        S_HEADER_BANNER
    )

    # --- PHẦN A: SƠ ĐỒ TRUY XUẤT TÀI LIỆU (MERMAID FLOWCHART LR TRONG FLOW_PHAN_TICH.MD) ---
    p.add_vertex(30, 90, 1590, 410, "PHẦN A. LƯU ĐỒ CHUỖI TRUY XUẤT HỒ SƠ KỸ THUẬT (NÉT LIỀN = TỪ LƯU ĐỒ EVLEP003_HBK | NÉT ĐỨT = QUAN HỆ KẾ THỪA / PHÁI SINH)", S_CONTAINER_GRAY)

    n_in = p.add_vertex(60, 160, 170, 65, "<b>RFQ / SOR / VOC</b><br>Đề bài gốc x = 2<br>&amp; TCVN 4244:2005", S_BOX_BLUE, "n_in")
    n_prd = p.add_vertex(290, 160, 195, 65, "<b>PRD (Dự thảo K0, Khóa K1)</b><br>PRD-8.5EMG-TROLLEY-v3.0<br>(8 mã FUNC + PERM)", S_BOX_BLUE, "n_prd")
    n_sow = p.add_vertex(290, 270, 195, 65, "<b>Điều lệ / SOW (QCD)</b><br>SOW-8.5EMG-TROLLEY-v1.0<br>(18 WBS, 5 CDRL, 7 QCD)", S_BOX_YELLOW, "n_sow")
    n_srs = p.add_vertex(555, 160, 210, 65, "<b>SRS Baseline A (Khối 1)</b><br>14 Yêu cầu Nguyên tử<br>(7 FUNC + 7 PERM)", S_BOX_CRIMSON, "n_srs")
    n_ctq = p.add_vertex(555, 270, 210, 65, "<b>Sơ đồ Biên &amp; P-Diagram</b><br>8 CTQ-01..08 &amp; 5 CTS-01..05<br>(Nhiễu N1..N4, CF1..CF6)", S_BOX_YELLOW, "n_ctq")
    n_rtm = p.add_vertex(555, 380, 210, 65, "<b>Ma trận Truy xuất RTM</b><br>Ánh xạ 2 chiều 100%<br>(0 Orphan / 0 Gold-plating)", S_BOX_GREEN, "n_rtm")

    n_sad = p.add_vertex(840, 140, 200, 65, "<b>SAD + ICD (Khối 2)</b><br>Kiến trúc PDS IEC 61800-2<br>&amp; 10 Giao diện [P/E/I/M]", S_BOX_PURPLE, "n_sad")
    n_df1 = p.add_vertex(840, 240, 200, 60, "<b>DFMEA Level 1 (Khối 2)</b><br>Xử lý hết AP = Cao", S_BOX_RED, "n_df1")
    n_dvp0 = p.add_vertex(840, 380, 200, 65, "<b>DVP&amp;R Level 0 (Khối 1)</b><br>14 Bài đo DVP-L0-01..14<br>&amp; 4 Kịch bản TS-01..04", S_BOX_GREEN, "n_dvp0")

    n_tk = p.add_vertex(1110, 140, 210, 65, "<b>Thiết kế Chi tiết (Khối 3)</b><br>Mạch lực 380V, 14 tham số ĐC,<br>PI (MO/SO), S-Curve 7 đoạn", S_BOX_PURPLE, "n_tk")
    n_df2 = p.add_vertex(1110, 240, 210, 60, "<b>DFMEA Phân hệ (Khối 3)</b><br>WCCA, SI/PI, Kiểm nghiệm nhiệt S3", S_BOX_RED, "n_df2")
    n_dvp1 = p.add_vertex(1110, 340, 210, 60, "<b>DVP&amp;R Phân hệ (Khối 3)</b><br>Test riêng vòng dòng, tốc độ", S_BOX_GREEN, "n_dvp1")

    n_res = p.add_vertex(1385, 235, 205, 70, "<b>Kết quả Thử Khối 5</b><br>Mô phỏng Simulink TS-01..04<br>Chạy liên tục S3, SFC", S_BOX_NAVY, "n_res")
    n_ncr = p.add_vertex(1385, 345, 205, 55, "<b>NCR (Báo cáo Không phù hợp)</b><br>Đóng hết NCR chu kỳ A", S_BOX_RED, "n_ncr")
    n_ecr = p.add_vertex(1385, 425, 205, 55, "<b>ECR → Hội đồng CCB (§9)</b><br>Kiểm soát thay đổi (≤ 2 vòng)", S_BOX_YELLOW, "n_ecr")
    n_icd2 = p.add_vertex(1110, 425, 210, 55, "<b>ICD &amp; RTM (Cập nhật K5)</b><br>Đóng gói 5 bộ CDRL-01..05", S_BOX_BLUE, "n_icd2")

    p.add_edge("n_in", "n_prd", "", S_EDGE_MAIN)
    p.add_edge("n_prd", "n_sow", "", S_EDGE_SIG)
    p.add_edge("n_srs", "n_prd", "SRS → PRD", S_EDGE_MAIN)
    p.add_edge("n_srs", "n_ctq", "", S_EDGE_SIG)
    p.add_edge("n_rtm", "n_srs", "ánh xạ 100% YC", S_EDGE_PASS + "exitX=0;exitY=0.5;entryX=0;entryY=0.75;", points=[(522, 412), (522, 209)])
    p.add_edge("n_rtm", "n_dvp0", "", S_EDGE_SIG)
    p.add_edge("n_srs", "n_sad", "", S_EDGE_SIG)
    p.add_edge("n_sad", "n_tk", "", S_EDGE_SIG)
    p.add_edge("n_sad", "n_df1", "", S_EDGE_SIG)
    p.add_edge("n_df1", "n_df2", "hạ cấp", S_EDGE_MAIN)
    p.add_edge("n_dvp0", "n_dvp1", "hạ cấp", S_EDGE_MAIN)
    p.add_edge("n_df2", "n_dvp1", "", S_EDGE_SIG)
    p.add_edge("n_dvp0", "n_res", "bench test theo DVP&R", S_EDGE_PASS + "exitX=0.5;exitY=1;entryX=0;entryY=0.75;", points=[(940, 488), (1352, 488), (1352, 288)])
    p.add_edge("n_dvp1", "n_res", "", S_EDGE_SIG)
    p.add_edge("n_res", "n_ncr", "", S_EDGE_FAIL)
    p.add_edge("n_ncr", "n_ecr", "", S_EDGE_FAIL)
    p.add_edge("n_res", "n_icd2", "cập nhật", S_EDGE_PASS + "exitX=0;exitY=0.25;entryX=1;entryY=0.5;", points=[(1365, 252), (1365, 452)])
    p.add_edge("n_res", "n_rtm", "cập nhật kết quả", S_EDGE_PASS + "exitX=0.5;exitY=0;entryX=0.5;entryY=0;", points=[(1487, 118), (508, 118), (508, 395), (555, 395)])

    # --- PHẦN B: SƠ ĐỒ ĐỐI XỨNG CHỮ V (V-MODEL SYMMETRIC MAPPING) ---
    p.add_vertex(30, 520, 1590, 595, "PHẦN B. ÁNH XẠ ĐỐI XỨNG TRÊN MÔ HÌNH CHỮ V (V-MODEL SYMMETRIC MAPPING — NASA SP-2007-6105 &amp; ISO/IEC/IEEE 29148)", S_CONTAINER_BLUE)

    # Nhánh trái V-Model (Phân rã & Định nghĩa)
    p.add_vertex(70, 565, 420, 40, "<b>NHÁNH TRÁI CHỮ V: PHÂN RÃ &amp; THIẾT KẾ (DECOMPOSITION)</b>", S_SUB_BANNER)
    p.add_vertex(1160, 565, 420, 40, "<b>NHÁNH PHẢI CHỮ V: TÍCH HỢP &amp; KIỂM CHỨNG (V&amp;V)</b>", S_SUB_BANNER)

    v_l0 = p.add_vertex(
        70, 625, 430, 90,
        "<b>CẤP 0: NHU CẦU KINH DOANH &amp; ĐẦU BÀI (KHỐI 0 — MCR)</b><hr>"
        "• Đề bài x = 2 (Q = 12,222 kg, m_nh = 222 kg, h = 12 m, v = 0.12 m/s)<br>"
        "• PRD v3.0 (Frozen), SOW v1.0 (7 chỉ tiêu QCD), BCA/QFD/HoQ (Solution C)",
        S_BOX_BLUE_LEFT, "v_l0"
    )
    v_l1 = p.add_vertex(
        140, 745, 430, 90,
        "<b>CẤP 1: YÊU CẦU KỸ THUẬT HỆ THỐNG (KHỐI 1 — SRR-EVT)</b><hr>"
        "• SRS Baseline A: 14 yêu cầu nguyên tử (SRS-FUNC-01..07, PERM-01..07)<br>"
        "• Sơ đồ Biên (Boundary), P-Diagram (N1..N4), 8 CTQ &amp; 5 CTS",
        S_BOX_CRIMSON, "v_l1"
    )
    v_l2 = p.add_vertex(
        210, 865, 430, 90,
        "<b>CẤP 2: KIẾN TRÚC HỆ THỐNG &amp; GIAO DIỆN (KHỐI 2 — PDR-EVT)</b><hr>"
        "• SAD + ICD (Kiến trúc PDS IEC 61800-2, giao diện Cơ - Điện - Tín hiệu)<br>"
        "• BOM sơ bộ 3 cấp, DFMEA L1 (hạ AP = Cao bằng Chopper R_h &amp; S-Curve)",
        S_BOX_YELLOW_LEFT, "v_l2"
    )
    v_l3 = p.add_vertex(
        240, 995, 420, 95,
        "<b>CẤP 3: THIẾT KẾ CHI TIẾT PHÂN HỆ (KHỐI 3 — CDR-EVT)</b><hr>"
        "• Phần cứng: Chọn ĐC KĐB S3-40%, Biến tần 4Q, R_h, kiểm nghiệm nhiệt<br>"
        "• Điều khiển (SDD): 14 tham số ĐC, PI dòng (MO), PI tốc độ (SO), S-Curve",
        S_BOX_PURPLE_LEFT, "v_l3"
    )

    # Đáy chữ V (Khối 4 - TRR-EVT)
    v_bot = p.add_vertex(
        730, 1005, 230, 90,
        "<b>ĐÁY CHỮ V (KHỐI 4 — TRR-EVT)</b><hr>"
        "• Ghép nối Simulink (.slx), Ts ≤ 10⁻⁴ s<br>"
        "• Lọc G_d(s) đo Jerk ρ(t), khóa Baseline",
        S_BOX_NAVY, "v_bot"
    )

    # Nhánh phải V-Model (Tích hợp & Kiểm chứng)
    v_r3 = p.add_vertex(
        1030, 995, 420, 95,
        "<b>KIỂM CHỨNG CẤP PHÂN HỆ (UNIT / SUBSYSTEM TEST — KHỐI 5)</b><hr>"
        "• Test đáp ứng bậc thang mạch vòng dòng điện i_sd, i_sq (Tối ưu Module)<br>"
        "• Test mạch vòng tốc độ ω (Tối ưu Đối xứng) &amp; khối phát S-Curve 7 đoạn",
        S_BOX_GREEN_LEFT, "v_r3"
    )
    v_r2 = p.add_vertex(
        1050, 865, 430, 90,
        "<b>KIỂM CHỨNG TÍCH HỢP &amp; GIAO DIỆN (INTEGRATION — SIR-EVT)</b><hr>"
        "• Kiểm tra phối hợp Mô-men giữ 0 rpm &amp; Phanh cơ (0 m trôi tải)<br>"
        "• Kiểm tra nhánh xả hãm Braking Chopper R_h (U_dc &lt; 780 V DC)",
        S_BOX_GREEN_LEFT, "v_r2"
    )
    v_r1 = p.add_vertex(
        1120, 745, 430, 90,
        "<b>KIỂM CHỨNG CẤP HỆ THỐNG (SYSTEM VERIFICATION — DVP&amp;R L0)</b><hr>"
        "• Chạy 4 kịch bản TS-01..04 nghiệm thu 14 bài đo DVP-L0-01..14<br>"
        "• Đạt v_max=0.12 m/s, e_xl≤5%, M_p≤10%, |a|≤0.5 m/s², |ρ|≤2.0 m/s³",
        S_BOX_GREEN_LEFT, "v_r1"
    )
    v_r0 = p.add_vertex(
        1190, 625, 400, 90,
        "<b>THẨM ĐỊNH &amp; NGHIỆM THU MẪU EVT (VALIDATION — SAR-EVT)</b><hr>"
        "• Đóng sạch NCR, hoàn tất 5 bộ hồ sơ bàn giao CDRL-01..05<br>"
        "• CTO / GVHD nghiệm thu mẫu EVT (TRL 5) → Chuyển sang DVT",
        S_BOX_BLUE_LEFT, "v_r0"
    )

    # Nối dọc nhánh trái -> đáy -> nhánh phải
    p.add_edge("v_l0", "v_l1", "Phân rã YC", S_EDGE_MAIN)
    p.add_edge("v_l1", "v_l2", "TK kiến trúc", S_EDGE_MAIN)
    p.add_edge("v_l2", "v_l3", "TK chi tiết", S_EDGE_MAIN)
    p.add_edge("v_l3", "v_bot", "CDR", S_EDGE_MAIN + "exitX=1;exitY=0.65;entryX=0;entryY=0.5;")
    p.add_edge("v_bot", "v_r3", "TRR", S_EDGE_PASS + "exitX=1;exitY=0.5;entryX=0;entryY=0.65;")
    p.add_edge("v_r3", "v_r2", "Tích hợp", S_EDGE_PASS)
    p.add_edge("v_r2", "v_r1", "SIR-EVT", S_EDGE_PASS)
    p.add_edge("v_r1", "v_r0", "SAR-EVT", S_EDGE_PASS)

    # Nối ngang đối xứng V-Model
    p.add_edge("v_l0", "v_r0", "Thẩm định Mục tiêu QCD &amp; PRD (Validation)", S_EDGE_SIG + "endArrow=classic;startArrow=classic;")
    p.add_edge("v_l1", "v_r1", "Ma trận RTM ánh xạ 100% (14 SRS ↔ 14 DVP-L0)", S_EDGE_SIG + "endArrow=classic;startArrow=classic;strokeColor=#C00000;fontColor=#C00000;")
    p.add_edge("v_l2", "v_r2", "Kiểm chứng Giao diện ICD &amp; An toàn DFMEA L1", S_EDGE_SIG + "endArrow=classic;startArrow=classic;")
    p.add_edge("v_l3", "v_r3", "Kiểm chứng Tham số Thiết kế &amp; DVP&amp;R Phân hệ",
               S_EDGE_SIG + "endArrow=classic;startArrow=classic;exitX=0.88;exitY=0;entryX=0.12;entryY=0;",
               points=[(610, 972), (1080, 972)])

    return p


# ==============================================================================
# TAB 3: KIẾN TRÚC PHÂN LỚP HỆ TRUYỀN ĐỘNG ĐIỆN THEO CHUẨN IEC 61800-2 (SOLUTION C)
# ==============================================================================
def build_tab3_iec61800_pds() -> DrawioPage:
    p = DrawioPage("tab3_iec61800", "3. Kiến trúc PDS (IEC 61800-2)", width=1600, height=1050)

    p.add_vertex(
        30, 20, 1540, 55,
        "<b>SƠ ĐỒ PHÂN LỚP KIẾN TRÚC HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN THEO TIÊU CHUẨN QUỐC TẾ IEC 61800-2 (PDS ARCHITECTURE — SOLUTION C)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: bao_cao_case_study_qfd_hoq_ice_xe_con_x2_nhom_8_5_emg.md (Mục 8.1) &amp; Slide 13 Khối 0 (MCR) — Nhóm 8.5-EMG (Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # Khung lớn 1: RANH GIỚI HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN (PDS — THEO CHUẨN IEC 61800-2)
    p.add_vertex(30, 95, 1540, 595, "RANH GIỚI HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN (PDS — POWER DRIVE SYSTEM THEO CHUẨN IEC 61800-2)", S_CONTAINER_BLUE)

    # Khung CDM bên trái
    p.add_vertex(60, 140, 1030, 520, "MÔ-ĐUN TRUYỀN ĐỘNG HOÀN CHỈNH (CDM — Complete Drive Module)", S_CONTAINER_GRAY)

    # Nguồn lưới & Khí cụ đóng cắt
    v_grid = p.add_vertex(90, 195, 200, 75, "<b>[Nguồn lưới 3 Pha]</b><br>380V AC ±10%, 50Hz<br>(Cáp dẹt sâu đo dọc dầm)", S_BOX_BLUE, "v_grid")
    v_mccb = p.add_vertex(90, 315, 200, 95, "<b>Khí cụ Đóng cắt &amp; Bảo vệ</b><hr>Aptomat MCCB, Contactor MC,<br>Bộ lọc nhiễu EMC", S_BOX_YELLOW, "v_mccb")
    v_rh = p.add_vertex(90, 445, 200, 85, "<b>Điện trở Xả hãm (R_h)</b><hr>Tiêu tán năng lượng hãm<br>tái sinh ra nhiệt (S3-40%)", S_BOX_RED, "v_rh")
    v_cmd = p.add_vertex(90, 555, 200, 85, "<b>[Lệnh Vận hành Công nghệ]</b><hr>• Tiến / Lùi (Fwd / Rev)<br>• Chạy nhanh (0.12) / Bò<br>• Dừng chu trình (Stop)", S_BOX_GREEN, "v_cmd")

    # Khung BDM (Inverter) bên trong CDM
    p.add_vertex(340, 185, 720, 345, "MÔ-ĐUN BIẾN ĐỔI CƠ BẢN (BDM — Basic Drive Module / Biến tần 4 Góc phần tư)", S_CONTAINER_YELLOW)

    v_rect = p.add_vertex(370, 235, 185, 85, "<b>Chỉnh lưu Cầu 3 Pha</b><hr>Biến đổi xoay chiều<br>380V AC → DC", S_BOX_YELLOW, "v_rect")
    v_dclink = p.add_vertex(605, 235, 185, 85, "<b>Thanh cái DC-Link (Tụ C)</b><hr>San phẳng áp một chiều<br>U_dc_đm ≈ 513 V DC", S_BOX_YELLOW, "v_dclink")
    v_inv = p.add_vertex(840, 235, 195, 85, "<b>Nghịch lưu IGBT VSI</b><hr>Điều chế Vector SVPWM<br>Làm việc 4 Góc (I, II, III, IV)", S_BOX_CRIMSON, "v_inv")

    v_chopper = p.add_vertex(580, 385, 235, 95, "<b>Bộ Băm Xung Áp (Braking Chopper)</b><hr>IGBT Hãm tái sinh (Góc II &amp; IV)<br>Kẹp đỉnh áp U_dc(t) &lt; 780 V DC", S_BOX_RED, "v_chopper")

    # Khối Điều khiển Trung tâm (CU)
    v_cu = p.add_vertex(
        340, 545, 720, 100,
        "<b>KHỐI ĐIỀU KHIỂN TRUNG TÂM (CU — Control Unit)</b><hr>"
        "• Khối Logic Trạng thái 4 Góc phần tư, Khóa chéo cấm đảo chiều khi v ≠ 0 &amp; Đồng bộ mở/đóng phanh tại 0 rpm<br>"
        "• Bộ tạo quỹ đạo S-Curve 7 đoạn (|a(t)| ≤ 0.5 m/s², |ρ(t)| ≤ 2.0 m/s³) | Mạch vòng PI Tốc độ (SO) &amp; 2 vòng PI Dòng i_sd, i_sq (MO)",
        S_BOX_PURPLE_LEFT, "v_cu"
    )

    # Khung Cụm Động cơ & Đo bên phải trong PDS
    p.add_vertex(1130, 140, 410, 520, "CỤM ĐỘNG CƠ &amp; ĐO LƯỜNG (MOTOR &amp; SENSOR)", S_CONTAINER_GREEN)

    v_motor = p.add_vertex(
        1170, 220, 330, 120,
        "<b>Động cơ KĐB 3 Pha Rô-to Lồng sóc</b><hr>"
        "• Chế độ ngắn hạn lặp lại S3 (CD = 40%)<br>"
        "• Hệ số dự trữ nhiệt k_dt ∈ [1.20; 1.50]<br>"
        "• Bội số quá tải mô-men λ_max ≥ 2.0",
        S_BOX_GREEN, "v_motor"
    )

    v_enc = p.add_vertex(
        1170, 425, 330, 110,
        "<b>Cảm biến Encoder Xung (01 Pulse Encoder)</b><hr>"
        "• Gắn đồng trục động cơ KĐB<br>"
        "• Đo tốc độ góc thực tế ω(t) vòng kín<br>"
        "• Không lắp cảm biến góc lắc trên cáp treo",
        S_BOX_BLUE, "v_enc"
    )

    # Khung lớn 2 ở dưới: THIẾT BỊ CÔNG TÁC ĐƯỢC DẪN ĐỘNG (DRIVEN EQUIPMENT — CƠ CẤU XE CON)
    p.add_vertex(30, 745, 1540, 195, "THIẾT BỊ CÔNG TÁC ĐƯỢC DẪN ĐỘNG (DRIVEN EQUIPMENT — CƠ CẤU DI CHUYỂN NGANG XE CON CẦU TRỤC)", S_CONTAINER_PURPLE)

    v_brake = p.add_vertex(
        70, 800, 310, 105,
        "<b>1. Phanh cơ Điện từ Thường đóng</b><hr>"
        "• Nguyên lý Fail-safe (Mất điện tự khóa)<br>"
        "• Chỉ mở khi M_hold ∈ [100%; 150%] M_đm tại 0 rpm",
        S_BOX_RED, "v_brake"
    )
    v_gear = p.add_vertex(
        450, 800, 310, 105,
        "<b>2. Hộp giảm tốc 3 Cấp &amp; Khớp nối</b><hr>"
        "• Tổng hiệu suất cơ khí η = 0.96<br>"
        "• Khuếch đại mô-men truyền ra trục bánh xe",
        S_BOX_YELLOW, "v_gear"
    )
    v_wheel = p.add_vertex(
        830, 800, 320, 105,
        "<b>3. Cụm Bánh xe con &amp; Khung xe</b><hr>"
        "• Đường kính bánh xe d = 0.25 m (μ = 0.20)<br>"
        "• Tự trọng khung xe con m_xc = 1,800 kg<br>"
        "• Vận tốc dài v_max = 0.12 m/s (7.2 m/phút)",
        S_BOX_BLUE, "v_wheel"
    )
    v_load = p.add_vertex(
        1220, 800, 320, 105,
        "<b>4. Tải treo Cáp &amp; Cơ cấu Nâng hạ</b><hr>"
        "• Tải nâng Q = 12,222 kg + m_nh = 222 kg<br>"
        "• Tổng khối lượng M_Σ = 14,244 kg (gấp 7.04×)<br>"
        "• Chiều dài cáp h = 12 m (ω_p ≈ 0.904 rad/s)",
        S_BOX_GREEN, "v_load"
    )

    # Chú giải loại đường ở đáy
    p.add_vertex(
        30, 960, 1540, 60,
        "<b>CHÚ GIẢI LUỒNG TƯƠNG TÁC TRÊN SƠ ĐỒ IEC 61800-2:</b> &nbsp;&nbsp;&nbsp;"
        "<font color='#C00000'><b>━━━► Luồng Công suất Điện (Electrical Power)</b></font> &nbsp;&nbsp;|&nbsp;&nbsp; "
        "<font color='#1F618D'><b>═══► Luồng Cơ học &amp; Mô-men (Mechanical Power)</b></font> &nbsp;&nbsp;|&nbsp;&nbsp; "
        "<font color='#145A32'><b>- - -► Luồng Tín hiệu Điều khiển &amp; Phản hồi (Control &amp; Feedback Signals)</b></font>",
        S_BOX_WHITE
    )

    # Các mũi tên nối
    p.add_edge("v_grid", "v_mccb", "3 Pha 380V", S_EDGE_POWER)
    p.add_edge("v_mccb", "v_rect", "Nguồn 3~", S_EDGE_POWER)
    p.add_edge("v_rect", "v_dclink", "DC", S_EDGE_POWER)
    p.add_edge("v_dclink", "v_inv", "U_dc", S_EDGE_POWER)
    p.add_edge("v_inv", "v_motor", "3 Pha PWM (Biến tần)", S_EDGE_POWER)
    p.add_edge("v_dclink", "v_chopper", "Hãm Góc II & IV", S_EDGE_POWER)
    p.add_edge("v_chopper", "v_rh", "Xả dòng hãm", S_EDGE_POWER)

    p.add_edge("v_cmd", "v_cu", "Lệnh công nghệ", S_EDGE_SIG)
    p.add_edge("v_cu", "v_inv", "Xung kích SVPWM (6 IGBT)", S_EDGE_SIG + "exitX=0.82;exitY=0;entryX=0.5;entryY=1;")
    p.add_edge("v_motor", "v_enc", "Trục ĐC", S_EDGE_MECH)
    p.add_edge("v_enc", "v_cu", "Phản hồi ω(t) vòng kín thực tế", S_EDGE_SIG + "exitX=0.5;exitY=1;entryX=1;entryY=0.5;", points=[(1335, 595)])

    p.add_edge("v_cu", "v_brake", "Lệnh Đóng/Mở Phanh cơ (Đồng bộ 0 rpm)", S_EDGE_SIG + "exitX=0.25;exitY=1;entryX=0.5;entryY=0;", points=[(520, 715), (225, 715)])
    p.add_edge("v_motor", "v_gear", "Mô-men cơ học M_đc, ω_đc", S_EDGE_MECH + "exitX=1;exitY=0.5;entryX=0.5;entryY=0;", points=[(1520, 280), (1520, 715), (605, 715)])
    p.add_edge("v_brake", "v_gear", "Khóa/Mở trục", S_EDGE_MECH)
    p.add_edge("v_gear", "v_wheel", "Truyền lực<br>(η = 0.96)", S_EDGE_MECH)
    p.add_edge("v_wheel", "v_load", "Kéo ngang<br>(Cáp h = 12 m)", S_EDGE_MECH)

    return p


# ==============================================================================
# TAB 4: SƠ ĐỒ MẠCH VÒNG ĐIỀU KHIỂN VECTOR RFOC + ENCODER + S-CURVE (SOLUTION C)
# ==============================================================================
def build_tab4_rfoc_control_loop() -> DrawioPage:
    p = DrawioPage("tab4_rfoc", "4. Sơ đồ Điều khiển RFOC + S-Curve", width=1750, height=1000)

    p.add_vertex(
        30, 20, 1690, 55,
        "<b>SƠ ĐỒ CẤU TRÚC MẠCH VÒNG ĐIỀU KHIỂN VECTOR TỰA TỪ THÔNG ROTOR (RFOC) + ENCODER + QUỸ ĐẠO S-CURVE 7 ĐOẠN</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: bao_cao_case_study_qfd_hoq_ice_xe_con_x2_nhom_8_5_emg.md (Mục 8.2 — Kế thừa CS-06 Shevchenko KPI 2024) — Nhóm 8.5-EMG (Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # Khung bao toàn bộ hệ thống
    p.add_vertex(30, 90, 1690, 880, "CẤU TRÚC ĐIỀU KHIỂN NHIỀU MẠCH VÒNG LỒNG NHAU (CASCADED CONTROL LOOPS TRÊN HỆ TỌA ĐỘ TỰA TỪ THÔNG ROTOR d-q)", S_CONTAINER_GRAY)

    # 1. Đầu vào lệnh vận hành
    v_in = p.add_vertex(
        55, 220, 155, 85,
        "<b>[Lệnh Vận hành]</b><hr>"
        "• Tiến / Lùi<br>"
        "• Nhanh (0.12 m/s)<br>"
        "• Bò (0.030..0.036)",
        S_BOX_BLUE, "v_in"
    )

    # 2. Khối Logic vận hành & Phối hợp phanh (SOW-3.4)
    v_logic = p.add_vertex(
        250, 205, 230, 115,
        "<b>KHỐI LOGIC VẬN HÀNH &amp;<br>PHỐI HỢP PHANH (SOW-3.4)</b><hr>"
        "• Kiểm tra khóa chéo Tiến/Lùi<br>  (chỉ đảo chiều khi v = 0)<br>"
        "• Tạo mô-men giữ tại 0 rpm<br>  trước khi mở phanh (PRD-FUNC-04)",
        S_BOX_YELLOW, "v_logic"
    )

    v_brake_out = p.add_vertex(
        250, 115, 230, 55,
        "<b>[Lệnh Đóng/Mở Phanh Cơ]</b><br>Thường đóng Fail-safe (Tại 0 rpm)",
        S_BOX_RED, "v_brake_out"
    )

    # 3. Bộ tạo quỹ đạo S-Curve 7 đoạn (SOW-3.3)
    v_scurve = p.add_vertex(
        525, 205, 235, 115,
        "<b>BỘ TẠO QUỸ ĐẠO S-CURVE<br>GIỚI HẠN ĐỘ GIẬT (SOW-3.3)</b><hr>"
        "• Giới hạn Jerk: |ρ(t)| ≤ 2.0 m/s³<br>"
        "• Giới hạn Gia tốc: |a(t)| ≤ 0.5 m/s²<br>"
        "• Đầu ra quỹ đạo mượt ω*(t)",
        S_BOX_CRIMSON, "v_scurve"
    )

    # 4. Bộ tổng tốc độ (sum_w) & PI Tốc độ (SO)
    sum_w = p.add_vertex(815, 242, 40, 40, "<b>+</b><br><b>−</b>", "ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#FFFFFF;strokeColor=#0E2841;strokeWidth=2;fontSize=13;", "sum_w")

    v_pi_w = p.add_vertex(
        900, 215, 185, 95,
        "<b>BỘ ĐIỀU KHIỂN PI<br>MẠCH VÒNG TỐC ĐỘ</b><hr>"
        "Tổng hợp theo chuẩn<br><b>Tối ưu Đối xứng (SO)</b><br>"
        "(e_xl ≤ 5%, M_p ≤ 10%)",
        S_BOX_BLUE, "v_pi_w"
    )

    # 5. Bộ tổng dòng i_sq & PI dòng i_sq (MO)
    sum_iq = p.add_vertex(1140, 242, 40, 40, "<b>+</b><br><b>−</b>", "ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#FFFFFF;strokeColor=#0E2841;strokeWidth=2;fontSize=13;", "sum_iq")

    v_pi_iq = p.add_vertex(
        1225, 215, 175, 95,
        "<b>BỘ ĐIỀU KHIỂN PI<br>DÒNG MÔ-MEN i_sq</b><hr>"
        "Tổng hợp theo chuẩn<br><b>Tối ưu Module (MO)</b><br>"
        "(Đáp ứng &lt; 10 ms)",
        S_BOX_GREEN, "v_pi_iq"
    )

    # 6. Nhánh Từ thông đặt Ψ_r* -> Tính dòng từ hóa i_sd* -> Bộ tổng i_sd -> PI dòng i_sd (MO)
    v_flux_ref = p.add_vertex(
        680, 415, 155, 70,
        "<b>[Từ thông đặt Ψ_r*]</b><hr>"
        "Từ thông rô-to<br>định mức không đổi",
        S_BOX_PURPLE, "v_flux_ref"
    )

    v_calc_id = p.add_vertex(
        890, 410, 195, 80,
        "<b>TÍNH DÒNG TỪ HÓA</b><hr>"
        "<b>i_sd* = Ψ_r* / L_m</b><br>"
        "(Kênh từ thông độc lập)",
        S_BOX_PURPLE, "v_calc_id"
    )

    sum_id = p.add_vertex(1140, 430, 40, 40, "<b>+</b><br><b>−</b>", "ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#FFFFFF;strokeColor=#0E2841;strokeWidth=2;fontSize=13;", "sum_id")

    v_pi_id = p.add_vertex(
        1225, 402, 175, 95,
        "<b>BỘ ĐIỀU KHIỂN PI<br>DÒNG TỪ HÓA i_sd</b><hr>"
        "Tổng hợp theo chuẩn<br><b>Tối ưu Module (MO)</b><br>"
        "(Giữ cứng từ thông Ψ_r)",
        S_BOX_GREEN, "v_pi_id"
    )

    # 7. Biến đổi ngược Park (dq -> αβ/abc) & SVPWM
    v_svpwm = p.add_vertex(
        1465, 290, 225, 130,
        "<b>BIẾN ĐỔI NGƯỢC PARK<br>(dq → αβ / abc) &amp;<br>ĐIỀU CHẾ XUNG SVPWM</b><hr>"
        "Tạo 6 xung kích IGBT<br>biến tần nguồn áp VSI",
        S_BOX_YELLOW, "v_svpwm"
    )

    # 8. Hàng dưới: Biến tần + Chopper Rh -> Động cơ KĐB S3 + Hộp số + Xe con & Tải -> Clarke/Park & Encoder
    v_vfd = p.add_vertex(
        1465, 500, 225, 115,
        "<b>BIẾN TẦN 4 GÓC PHẦN TƯ +<br>BRAKING CHOPPER &amp; R_h</b><hr>"
        "• Cấp nguồn 3 pha PWM<br>"
        "• Xả hãm tái sinh Góc II &amp; IV<br>"
        "  giữ U_dc(t) &lt; 780 V DC",
        S_BOX_RED, "v_vfd"
    )

    v_plant = p.add_vertex(
        1390, 720, 300, 135,
        "<b>ĐỘNG CƠ KĐB 3 PHA CHẾ ĐỘ S3-40%<br>+ HỘP SỐ + XE CON &amp; TẢI (h = 12 m)</b><hr>"
        "• Đầy tải M_Σ = 14,244 kg | Không tải 2,022 kg<br>"
        "• Bánh xe d = 0.25 m, μ = 0.20, η = 0.96<br>"
        "• Nhiễu con lắc cáp h = 12 m (ω_p ≈ 0.904 rad/s)",
        S_BOX_NAVY, "v_plant"
    )

    v_clarke = p.add_vertex(
        1020, 560, 260, 105,
        "<b>BIẾN ĐỔI THUẬN CLARKE / PARK<br>(abc → αβ → dq)</b><hr>"
        "• Đo dòng stato 3 pha i_a, i_b, i_c<br>"
        "• Chiếu lên hệ tọa độ quay theo góc θ_e",
        S_BOX_YELLOW, "v_clarke"
    )

    v_enc_fb = p.add_vertex(
        820, 735, 290, 105,
        "<b>CẢM BIẾN ENCODER XUNG<br>(VÒNG KÍN ĐO THỰC TẾ)</b><hr>"
        "• Phản hồi tốc độ góc thực ω(t)<br>"
        "• Tính góc vị trí từ thông rô-to θ_e",
        S_BOX_GREEN, "v_enc_fb"
    )

    # Khung chú thích thông số thiết kế ở góc dưới bên trái
    p.add_vertex(
        55, 560, 690, 295,
        "<b>TÓM TẮT NGUYÊN LÝ TÁCH KÊNH &amp; CHỈ TIÊU CHẤT LƯỢNG ĐẠT ĐƯỢC (SOLUTION C — KHỐI 0 &amp; KHỐI 1):</b><hr>"
        "1. <b>Tách kênh hoàn toàn trên hệ tọa độ d-q (RFOC):</b><br>"
        "   • Kênh dọc trục (d): Giữ dòng từ hóa <b>i_sd = const</b> → Từ thông rô-to Ψ_r không đổi trên toàn dải tốc độ.<br>"
        "   • Kênh ngang trục (q): Điều khiển dòng mô-men <b>i_sq</b> → Mô-men điện từ <b>M_e = (3/2)·p·(L_m/L_r)·Ψ_r·i_sq</b> tuyến tính như ĐC một chiều.<br><br>"
        "2. <b>Tổng hợp Bộ điều khiển Chuẩn Giải tích (SOW-3.3 — Trần Đỗ Khải):</b><br>"
        "   • <b>2 Mạch vòng dòng điện trong (i_sd, i_sq):</b> Tổng hợp theo tiêu chuẩn <b>Tối ưu Module (MO — Modulus Optimum)</b> bù hằng số thời gian nhỏ.<br>"
        "   • <b>Mạch vòng tốc độ ngoài (ω):</b> Tổng hợp theo tiêu chuẩn <b>Tối ưu Đối xứng (SO — Symmetrical Optimum)</b> kháng nhiễu tải N1 thay đổi 7.04 lần.<br><br>"
        "3. <b>Làm mềm Quỹ đạo &amp; Bảo vệ Năng lượng (SOW-3.3, SOW-3.4 — Nguyễn Bá Hưng &amp; Đặng Nguyên Bình):</b><br>"
        "   • <b>Bộ tạo S-Curve 7 đoạn:</b> Chặn đứng đạo hàm gia tốc <b>|ρ(t)| ≤ 2.0 m/s³</b> và gia tốc <b>|a(t)| ≤ 0.5 m/s²</b> → Chống lắc tải cáp h = 12 m.<br>"
        "   • <b>Braking Chopper + R_h:</b> Xả công suất hãm tái sinh ở Góc II &amp; IV, kẹp áp <b>U_dc(t) &lt; 780 V DC</b>.",
        S_BOX_WHITE
    )

    # Các mũi tên nối
    p.add_edge("v_in", "v_logic", "", S_EDGE_MAIN)
    p.add_edge("v_logic", "v_brake_out", "Đồng bộ tại 0 rpm", S_EDGE_SIG)
    p.add_edge("v_logic", "v_scurve", "±v_max / ±v_creep", S_EDGE_MAIN)
    p.add_edge("v_scurve", "sum_w", "ω*(t)", S_EDGE_MAIN)
    p.add_edge("sum_w", "v_pi_w", "e_ω", S_EDGE_MAIN)
    p.add_edge("v_pi_w", "sum_iq", "i_sq*", S_EDGE_MAIN)
    p.add_edge("sum_iq", "v_pi_iq", "e_iq", S_EDGE_MAIN)
    p.add_edge("v_pi_iq", "v_svpwm", "u_sq*", S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.3;", points=[(1430, 262), (1430, 329)])

    p.add_edge("v_flux_ref", "v_calc_id", "Ψ_r*", S_EDGE_MAIN)
    p.add_edge("v_calc_id", "sum_id", "i_sd*", S_EDGE_MAIN)
    p.add_edge("sum_id", "v_pi_id", "e_id", S_EDGE_MAIN)
    p.add_edge("v_pi_id", "v_svpwm", "u_sd*", S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.7;", points=[(1430, 450), (1430, 381)])

    p.add_edge("v_svpwm", "v_vfd", "Xung kích 6 IGBT", S_EDGE_SIG)
    p.add_edge("v_vfd", "v_plant", "Nguồn 3 pha PWM (i_a, i_b, i_c)", S_EDGE_POWER)

    # Nhánh trích dòng i_a, i_b, i_c vào Clarke/Park
    p.add_edge("v_vfd", "v_clarke", "Đo dòng i_a, i_b, i_c", S_EDGE_SIG + "exitX=0;exitY=0.75;entryX=1;entryY=0.35;", points=[(1360, 586), (1360, 597)])

    # Phản hồi i_sq và i_sd từ Clarke/Park lên 2 bộ tổng
    p.add_edge("v_clarke", "sum_iq", "i_sq phản hồi", S_EDGE_SIG + "exitX=0.28;exitY=0;entryX=0.5;entryY=1;", points=[(1093, 342), (1160, 342)])
    p.add_edge("v_clarke", "sum_id", "i_sd phản hồi", S_EDGE_SIG + "exitX=0.68;exitY=0;entryX=0.5;entryY=1;", points=[(1197, 515), (1160, 515)])

    # Phản hồi từ Động cơ sang Encoder
    p.add_edge("v_plant", "v_enc_fb", "Trục cơ khí ĐC", S_EDGE_MECH)
    p.add_edge("v_enc_fb", "v_clarke", "Góc từ thông θ_e", S_EDGE_SIG + "exitX=0.8;exitY=0;entryX=0.5;entryY=1;", points=[(1052, 700), (1150, 700)])
    p.add_edge("v_enc_fb", "v_svpwm", "Góc θ_e", S_EDGE_SIG + "exitX=0.92;exitY=0;entryX=0.2;entryY=1;", points=[(1087, 685), (1410, 685), (1410, 450), (1510, 450)])
    p.add_edge("v_enc_fb", "sum_w", "Phản hồi tốc độ thực ω(t)", S_EDGE_SIG + "exitX=0;exitY=0.25;entryX=0.5;entryY=1;", points=[(650, 761), (650, 355), (835, 355)])

    return p


# ==============================================================================
# TAB 5: SƠ ĐỒ RANH GIỚI HỆ THỐNG CHÍNH THỨC (BOUNDARY DIAGRAM — SRS BASELINE A)
# ==============================================================================
def build_tab5_boundary_srs() -> DrawioPage:
    p = DrawioPage("tab5_boundary_srs", "5. Boundary Diagram (SRS Baseline A)", width=1650, height=1180)

    p.add_vertex(
        30, 20, 1590, 55,
        "<b>SƠ ĐỒ RANH GIỚI HỆ THỐNG (SYSTEM BOUNDARY DIAGRAM — CHUẨN HÓA THEO IEC 61800-2 &amp; PHẠM VI FUNC + PERM)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: srs_xe_con_cau_truc_x2_nhom_8_5_emg (1).md (Mục 2.1.B — Gói SOW-1.1) — Nhóm 8.5-EMG (Phụ trách: Nghiêm Trọng Đông — Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # --- PHÂN VÙNG 1: CÁC THỰC THỂ BÊN NGOÀI RANH GIỚI THIẾT KẾ (OUT-OF-SCOPE SOW) ---
    p.add_vertex(30, 90, 1590, 215, "CÁC THỰC THỂ BÊN NGOÀI RANH GIỚI THIẾT KẾ (EXTERNAL ENTITIES — OUT-OF-SCOPE SOW)", S_CONTAINER_GRAY)

    ext_grid = p.add_vertex(
        65, 130, 450, 150,
        "<b>1. LƯỚI ĐIỆN NHÀ XƯỞNG (EXTERNAL POWER GRID)</b><hr>"
        "• Nguồn xoay chiều 3 pha: <b>380V AC ±10% (342V ÷ 418V AC), 50Hz</b><br>"
        "• Cấp điện qua hệ cáp dẹt sâu đo (Festoon cable) dọc dầm chính<br>"
        "• <i>[Nguồn: PRD ASM-04, Catalogue Sungdo CS-08]</i>",
        S_BOX_BLUE_LEFT, "ext_grid"
    )

    ext_op = p.add_vertex(
        575, 130, 460, 150,
        "<b>2. NGƯỜI VẬN HÀNH / BỘ PHÁT LỆNH CHU TRÌNH (OPERATOR)</b><hr>"
        "• Lệnh chọn chiều di chuyển: <b>Tiến (Forward) / Lùi (Reverse)</b><br>"
        "• Lệnh chọn 2 cấp tốc độ: <b>Chạy nhanh (v = 0.12 m/s)</b> &amp; <b>Chạy bò (25% ÷ 30% v_max)</b><br>"
        "• Lệnh dừng chu trình chủ động (Stop) — <i>[Nguồn: PRD ConOps, CS-09]</i>",
        S_BOX_BLUE_LEFT, "ext_op"
    )

    ext_load = p.add_vertex(
        1095, 130, 490, 150,
        "<b>3. CƠ CẤU NÂNG HẠ, TẢI TREO &amp; RAY DẦM CHÍNH (BOUNDARY)</b><hr>"
        "• Tải nâng định mức: <b>Q = 12,222 kg</b> | Cơ cấu nâng hạ: <b>m_nh = 222 kg</b><br>"
        "• Chiều dài cáp treo: <b>h = l ≤ 12 m (ω_p = √(g/l) ≈ 0.904 rad/s, T_p ≈ 6.95 s)</b><br>"
        "• Hai ray thép trên dầm chính: <b>μ = 0.20</b> — <i>[Nguồn: TCVN 4244:2005, CS-01]</i>",
        S_BOX_GREEN_LEFT, "ext_load"
    )

    # --- PHÂN VÙNG 2: RANH GIỚI HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN XE CON (IN-BOUNDARY / IN-SCOPE SOW) ---
    p.add_vertex(
        30, 365, 1590, 560,
        "RANH GIỚI HỆ THỐNG TRUYỀN ĐỘNG ĐIỆN XE CON (IN-BOUNDARY / IN-SCOPE SOW: CHỈ LÀM FUNC &amp; PERM — CẤU TRÚC SOLUTION C ĐÃ KHÓA TẠI CỔNG MCR)",
        S_CONTAINER_BLUE
    )

    # Phân hệ 1 bên trái: CDM — INVERTER
    p.add_vertex(60, 415, 920, 485, "PHÂN HỆ BIẾN ĐỔI CÔNG SUẤT &amp; ĐIỀU KHIỂN (CDM — INVERTER MODULE)", S_CONTAINER_YELLOW)

    in_mccb = p.add_vertex(
        90, 465, 225, 105,
        "<b>Khí cụ Đóng cắt<br>Mạch lực (MCCB, MC)</b><hr>"
        "Đóng cắt &amp; bảo vệ<br>đầu vào tủ biến tần",
        S_BOX_YELLOW, "in_mccb"
    )
    in_dc = p.add_vertex(
        375, 465, 235, 105,
        "<b>Chỉnh lưu Cầu 3 Pha &amp;<br>Thanh cái DC (DC-Link C)</b><hr>"
        "San phẳng điện áp DC<br>(U_dc_đm ≈ 513 V DC)",
        S_BOX_YELLOW, "in_dc"
    )
    in_vsi = p.add_vertex(
        670, 465, 280, 105,
        "<b>Nghịch lưu Nguồn áp<br>IGBT VSI Điều chế SVPWM</b><hr>"
        "Làm việc 4 Góc phần tư (I, II, III, IV)<br>Biến đổi DC → 3 Pha PWM biến thiên",
        S_BOX_CRIMSON, "in_vsi"
    )

    in_chopper = p.add_vertex(
        375, 610, 235, 110,
        "<b>Bộ Băm Xung Áp<br>Braking Chopper</b><hr>"
        "Kích hoạt khi hãm tái sinh<br>Góc II &amp; IV, giữ <b>U_dc &lt; 780 V DC</b>",
        S_BOX_RED, "in_chopper"
    )
    in_rh = p.add_vertex(
        90, 610, 225, 110,
        "<b>Điện trở Xả năng lượng<br>hãm tái sinh (R_h)</b><hr>"
        "Tiêu tán công suất hãm dư<br>ra nhiệt năng (Chế độ S3)",
        S_BOX_RED, "in_rh"
    )

    in_cu = p.add_vertex(
        375, 755, 575, 125,
        "<b>KHỐI ĐIỀU KHIỂN TRUNG TÂM (CU — CONTROL UNIT)</b><hr>"
        "• Logic 4 góc phần tư &amp; Khóa chéo cấm đảo chiều khi v ≠ 0 (SRS-FUNC-03)<br>"
        "• Đồng bộ Mô-men giữ (100%..150% M_đm tại 0 rpm) &amp; Mở/Đóng phanh cơ (SRS-FUNC-04)<br>"
        "• Bộ tạo quỹ đạo S-Curve 7 đoạn (|a| ≤ 0.5, |ρ| ≤ 2.0) &amp; Điều khiển Vector RFOC tách kênh i_sd, i_sq",
        S_BOX_PURPLE_LEFT, "in_cu"
    )

    # Khối môi trường nhận nhiệt
    ext_thm = p.add_vertex(
        90, 775, 225, 85,
        "<b>[Môi trường Nhà xưởng]</b><hr>"
        "Nhận nhiệt lượng tỏa ra từ R_h<br>&amp; Động cơ ở chế độ S3-40%",
        "rounded=1;whiteSpace=wrap;html=1;dashed=1;fillColor=#F5F5F5;strokeColor=#D35400;strokeWidth=1.5;fontColor=#A04000;fontSize=11;align=center;verticalAlign=middle;",
        "ext_thm"
    )

    # Phân hệ 2 bên phải: MOTOR, SENSOR & DRIVEN MECH
    p.add_vertex(1020, 415, 570, 485, "PHÂN HỆ CHẤP HÀNH ĐIỆN - CƠ (MOTOR, SENSOR &amp; DRIVEN MECH)", S_CONTAINER_GREEN)

    in_motor = p.add_vertex(
        1060, 465, 490, 110,
        "<b>Động cơ KĐB 3 Pha Rô-to Lồng sóc Chế độ S3</b><hr>"
        "• Chu kỳ làm việc ngắn hạn lặp lại <b>S3 (CD = 40%)</b><br>"
        "• Hệ số dự trữ phát nhiệt <b>k_dt ∈ [1.20; 1.50]</b> | Quá tải <b>λ_max ≥ 2.0</b>",
        S_BOX_GREEN, "in_motor"
    )

    in_mech = p.add_vertex(
        1060, 610, 490, 120,
        "<b>Phanh cơ Điện từ Thường đóng + Hộp số 3 Cấp + Bánh xe</b><hr>"
        "• Phanh cơ Fail-safe khóa cứng trục tại v = 0 m/s (0 m trôi tải)<br>"
        "• Hộp giảm tốc 3 cấp <b>η = 0.96</b> | Bánh xe <b>d = 0.25 m</b> | Khung xe <b>m_xc = 1,800 kg</b><br>"
        "• Tổng khối lượng dịch chuyển: <b>M_Σ = 14,244 kg (đầy tải) / m_tĩnh = 2,022 kg</b>",
        S_BOX_BLUE, "in_mech"
    )

    in_enc = p.add_vertex(
        1060, 765, 490, 110,
        "<b>Cảm biến Encoder Xung (01 Pulse Encoder)</b><hr>"
        "• Gắn trực tiếp trên trục động cơ KĐB 3 pha<br>"
        "• Phản hồi tốc độ thực tế <b>ω(t)</b> khép kín vòng điều khiển tốc độ &amp; vị trí từ thông<br>"
        "• <i>[Nguồn: Đồ án Shevchenko KPI 2024 CS-06 &amp; Catalogue Demag DR CS-07]</i>",
        S_BOX_YELLOW, "in_enc"
    )

    # --- PHÂN VÙNG 3: ĐẦU RA CHUYỂN ĐỘNG NGANG CỦA XE CON TRÊN RAY DẦM CHÍNH (OUTPUTS) ---
    out_kin = p.add_vertex(
        350, 990, 950, 145,
        "<b>ĐẦU RA CHUYỂN ĐỘNG NGANG CỦA XE CON TRÊN RAY DẦM CHÍNH (SYSTEM OUTPUTS — ĐÁP ỨNG CTQ)</b><hr>"
        "• <b>Vận tốc dài định mức:</b> v_max = 0.12 m/s (7.2 m/phút) với sai lệch tĩnh <b>e_xl ≤ 5%</b>, quá điều chỉnh <b>M_p ≤ 10%</b> (SRS-PERM-02, 03, 04)<br>"
        "• <b>Vận tốc bò định vị (Creep speed):</b> v_creep = 25% ÷ 30% v_max (0.030 ÷ 0.036 m/s), dải điều chỉnh <b>D ≥ 10:1</b> (SRS-FUNC-02)<br>"
        "• <b>Giới hạn động học chống lắc tải &amp; chống trượt bánh:</b> Gia tốc ngang <b>|a(t)| ≤ 0.50 m/s²</b> (k_bám ≈ 3.92) &amp; Độ giật ngang <b>|ρ(t)| ≤ 2.00 m/s³</b> (SRS-PERM-05, 06)",
        S_CONTAINER_PURPLE, "out_kin"
    )

    # Các giao diện cắt qua biên & nội bộ
    p.add_edge("ext_grid", "in_mccb", "IF-PWR [E]: 3 Pha 380V±10%, 50Hz", S_EDGE_POWER)
    p.add_edge("ext_op", "in_cu", "IF-CMD [I]: Lệnh Tiến/Lùi, Nhanh/Bò, Dừng",
               S_EDGE_SIG + "exitX=0.72;exitY=1;entryX=0;entryY=0.5;",
               points=[(906, 332), (345, 332), (345, 817)])
    p.add_edge("ext_load", "in_mech", "IF-MECH-IN [P]: M_Σ=14,244kg, F_c=27,947N, Cáp h=12m",
               S_EDGE_MECH + "exitX=0.15;exitY=1;entryX=1;entryY=0.5;",
               points=[(1168, 332), (1605, 332), (1605, 670)])

    p.add_edge("in_mccb", "in_dc", "[E]", S_EDGE_POWER)
    p.add_edge("in_dc", "in_vsi", "[E] DC-Link", S_EDGE_POWER)
    p.add_edge("in_vsi", "in_motor", "[E] 3 Pha PWM (SVPWM)", S_EDGE_POWER)
    p.add_edge("in_dc", "in_chopper", "[E] Hãm Góc II, IV", S_EDGE_POWER)
    p.add_edge("in_chopper", "in_rh", "[E] Xả dòng hãm", S_EDGE_POWER)
    p.add_edge("in_rh", "ext_thm", "IF-THM [M]: Tản nhiệt S3", S_EDGE_THM)

    p.add_edge("in_cu", "in_vsi", "[I] Xung kích 6 IGBT", S_EDGE_SIG + "exitX=0.75;exitY=0;entryX=0.5;entryY=1;")
    p.add_edge("in_motor", "in_mech", "[P] Trục ĐC (Mô-men M_đc, ω_đc)", S_EDGE_MECH)
    p.add_edge("in_mech", "in_enc", "[P] Đồng trục", S_EDGE_MECH)
    p.add_edge("in_enc", "in_cu", "[I] Phản hồi ω(t) vòng kín", S_EDGE_SIG + "exitX=0;exitY=0.5;entryX=1;entryY=0.65;")
    p.add_edge("in_cu", "in_mech", "[I] Lệnh Phanh cơ (v=0)",
               S_EDGE_SIG + "exitX=1;exitY=0.2;entryX=0;entryY=0.75;",
               points=[(995, 780), (995, 700)])

    p.add_edge("in_mech", "out_kin", "IF-OUT [P]: Đáp ứng Động học (v, a, ρ, s)",
               S_EDGE_MECH + "exitX=0.5;exitY=1;entryX=0.18;entryY=0;",
               points=[(1305, 745), (1002, 745), (1002, 955), (521, 955)])

    return p


# ==============================================================================
# TAB 6: SƠ ĐỒ BIÊN 7 KHỐI & 10 GIAO DIỆN VẬT LÝ [P], [E], [I], [M] (CAM_NANG)
# ==============================================================================
def build_tab6_boundary_10_interfaces() -> DrawioPage:
    p = DrawioPage("tab6_boundary_10if", "6. Boundary 10 Giao diện [P-E-I-M]", width=1600, height=1100)

    p.add_vertex(
        30, 20, 1540, 55,
        "<b>SƠ ĐỒ BIÊN HỆ THỐNG CHI TIẾT 7 PHẦN TỬ IN-SCOPE &amp; ĐẶC TẢ CÁC LUỒNG VẬT LÝ [P], [E], [I], [M]</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: CAM_NANG_boundary_v_p_diagram.md (Phần I Mục 2 &amp; Mục 3) &amp; Slide 04 Khối 1 (SRR-EVT) — Nhóm 8.5-EMG (Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # Thực thể ngoài phía trên
    ext_op2 = p.add_vertex(
        180, 100, 420, 85,
        "<b>[NGƯỜI VẬN HÀNH (OPERATOR)] (Out-of-Scope)</b><hr>"
        "Tay bấm điều khiển / Bộ phát lệnh chu trình công nghệ",
        S_BOX_BLUE, "ext_op2"
    )
    ext_grid2 = p.add_vertex(
        960, 100, 440, 85,
        "<b>[LƯỚI ĐIỆN CÔNG NGHIỆP 3 PHA] (Out-of-Scope)</b><hr>"
        "Nguồn xoay chiều 3 pha 380V / 50Hz ± 10% (342V ÷ 418V AC)",
        S_BOX_BLUE, "ext_grid2"
    )

    # Đường biên hệ thống ở giữa
    p.add_vertex(
        60, 240, 1480, 550,
        "ĐƯỜNG BIÊN HỆ THỐNG (SYSTEM BOUNDARY: HỆ TRUYỀN ĐỘNG ĐIỆN XE CON CẦU TRỤC — IN-SCOPE 7 PHẦN TỬ)",
        S_CONTAINER_BLUE
    )

    b1 = p.add_vertex(
        140, 300, 380, 110,
        "<b>1. KHỐI LOGIC AN TOÀN &amp;<br>TẠO QUỸ ĐẠO MỀM (S-CURVE)</b><hr>"
        "• Khóa chéo Tiến/Lùi tại v = 0 &amp; phối hợp phanh<br>"
        "• Quỹ đạo S-Curve 7 đoạn (|a| ≤ 0.5, |ρ| ≤ 2.0)",
        S_BOX_YELLOW, "b1"
    )

    b2 = p.add_vertex(
        880, 300, 420, 110,
        "<b>2. BIẾN TẦN AC 4 GÓC PHẦN TƯ<br>(MẠCH LỰC + ĐIỀU KHIỂN VECTOR FOC)</b><hr>"
        "• Chỉnh lưu + DC-Link + Nghịch lưu IGBT SVPWM<br>"
        "• Tách kênh dòng từ hóa i_sd &amp; dòng mô-men i_sq",
        S_BOX_CRIMSON, "b2"
    )

    b7 = p.add_vertex(
        100, 485, 230, 100,
        "<b>7. CÔNG TẮC HÀNH TRÌNH<br>(LIMIT SWITCH)</b><hr>"
        "Giới hạn cữ hành trình<br>hai đầu dầm chính",
        S_BOX_RED, "b7"
    )

    b5 = p.add_vertex(
        410, 485, 280, 100,
        "<b>5. PHANH CƠ ĐIỆN TỪ<br>(ELECTROMAGNETIC BRAKE)</b><hr>"
        "Thường đóng (Fail-safe)<br>Đồng bộ mở/khóa tại tốc độ 0 rpm",
        S_BOX_RED, "b5"
    )

    b3 = p.add_vertex(
        820, 485, 360, 105,
        "<b>3. ĐỘNG CƠ KĐB 3 PHA RÔ-TO LỒNG SÓC<br>+ CẢM BIẾN TỐC ĐỘ ENCODER</b><hr>"
        "• Chế độ S3-40% (k_dt = 1.2..1.5, λ_max ≥ 2.0)<br>"
        "• Encoder gắn đồng trục đo ω(t) vòng kín",
        S_BOX_GREEN, "b3"
    )

    b6 = p.add_vertex(
        1270, 485, 220, 105,
        "<b>6. MẠCH CHOPPER &amp;<br>ĐIỆN TRỞ XẢ HÃM R_h</b><hr>"
        "Xả công suất hãm tái sinh<br>Giữ U_dc(t) &lt; 780 V DC",
        S_BOX_RED, "b6"
    )

    b4 = p.add_vertex(
        820, 655, 360, 105,
        "<b>4. HỘP GIẢM TỐC 3 CẤP &amp;<br>CỤM BÁNH XE DI CHUYỂN</b><hr>"
        "• Tỷ số truyền i ≈ 100, hiệu suất η = 0.96<br>"
        "• Bánh xe d = 0.25 m, khung xe m_xc = 1,800 kg",
        S_BOX_BLUE, "b4"
    )

    # Thực thể ngoài phía dưới
    ext_rail = p.add_vertex(
        60, 860, 420, 105,
        "<b>[DẦM CHÍNH CẦU TRỤC &amp; ĐƯỜNG RAY] (Out-of-Scope)</b><hr>"
        "• Hai ray thép đặt trên dầm chính cầu trục<br>"
        "• Hệ số cản quy đổi μ = 0.20 (biên ma sát 0.15 ÷ 0.25)",
        "rounded=1;whiteSpace=wrap;html=1;fillColor=#F2F4F8;strokeColor=#666666;strokeWidth=1.5;fontColor=#333333;fontSize=12;align=center;verticalAlign=middle;",
        "ext_rail"
    )

    ext_hoist = p.add_vertex(
        540, 860, 640, 105,
        "<b>[CƠ CẤU NÂNG HẠ (m_nh = 222 kg, h = 12 m) &amp; TẢI TRỌNG NÂNG (Q = 12,222 kg)]</b><hr>"
        "• Out-of-Scope thiết kế động cơ nâng; đóng vai trò tạo tải trọng &amp; quán tính M_Σ = 14,244 kg<br>"
        "• Cáp treo dài h = 12 m tạo nhiễu dao động con lắc đơn ω_p = √(g/h) ≈ 0.904 rad/s",
        S_BOX_GREEN, "ext_hoist"
    )

    ext_env = p.add_vertex(
        1240, 860, 300, 105,
        "<b>[MÔI TRƯỜNG NHÀ XƯỞNG] (Out-of-Scope)</b><hr>"
        "• Tiếp nhận nhiệt lượng tổn hao ΔP tỏa ra<br>  từ R_h và Động cơ trong chu kỳ S3-40%",
        S_BOX_RED, "ext_env"
    )

    # Chú giải 4 loại đường chuẩn SE ở đáy
    p.add_vertex(
        60, 985, 1480, 80,
        "<b>QUY CHUẨN 4 LOẠI ĐƯỜNG TƯƠNG TÁC VẬT LÝ TRÊN SƠ ĐỒ BIÊN (CAM_NANG_boundary_v_p_diagram.md Mục I.2):</b><br>"
        "• <font color='#1F618D'><b>[P] — Physical / Mechanical (Cơ học / Kết cấu):</b></font> Mô-men xoắn M, lực kéo F_k, lực cản F_c, liên kết cơ khí, tiếp xúc lăn [P1..P4] &nbsp;&nbsp;|&nbsp;&nbsp; "
        "• <font color='#C00000'><b>[E] — Energy / Electrical Power (Điện năng):</b></font> Nguồn 3 pha 380V, dòng stato, năng lượng xả hãm [E1..E3]<br>"
        "• <font color='#145A32'><b>[I] — Information / Signal (Tín hiệu điều khiển):</b></font> Lệnh đặt v_ref, Tiến/Lùi, E-Stop, Limit Switch, xung phản hồi Encoder [I1..I5] &nbsp;&nbsp;|&nbsp;&nbsp; "
        "• <font color='#A04000'><b>[M] — Material / Thermal (Nhiệt lượng / Môi trường):</b></font> Nhiệt lượng tổn hao ΔP tỏa ra môi trường [M1]",
        S_BOX_WHITE
    )

    # Các đường giao diện [I1..I5], [E1..E3], [P1..P4], [M1]
    p.add_edge("ext_op2", "b1", "[I1]: Lệnh tốc độ v_ref, Tiến/Lùi, E-Stop", S_EDGE_SIG)
    p.add_edge("ext_grid2", "b2", "[E1]: Nguồn 3 pha 380VAC ±10%, 50Hz", S_EDGE_POWER)
    p.add_edge("b1", "b2", "[I3]: Lệnh điều khiển quỹ đạo ω*(t) &amp; trạng thái", S_EDGE_SIG)
    p.add_edge("b7", "b1", "[I2]: Ngắt hành trình", S_EDGE_SIG + "exitX=0.5;exitY=0;entryX=0.2;entryY=1;")
    p.add_edge("b1", "b5", "[I4]: Đóng/nhả phanh (0 rpm)", S_EDGE_SIG + "exitX=0.85;exitY=1;entryX=0.5;entryY=0;", points=[(463, 445), (550, 445)])
    p.add_edge("b5", "b3", "[P1]: Mô-men hãm cơ khí", S_EDGE_MECH)
    p.add_edge("b2", "b3", "[E2]: Áp 3 pha PWM", S_EDGE_POWER + "exitX=0.18;exitY=1;entryX=0.28;entryY=0;", points=[(955, 445), (920, 445)])
    p.add_edge("b3", "b2", "[I5]: Xung Encoder ω(t)", S_EDGE_SIG + "exitX=0.75;exitY=0;entryX=0.55;entryY=1;", points=[(1090, 445), (1111, 445)])
    p.add_edge("b2", "b6", "[E3]: Xả hãm qua Chopper", S_EDGE_POWER + "exitX=0.92;exitY=1;entryX=0.5;entryY=0;", points=[(1266, 445), (1380, 445)])
    p.add_edge("b3", "b4", "[P2]: Mô-men quay trục động cơ M_đc", S_EDGE_MECH)
    p.add_edge("ext_rail", "b7", "[P4]: Chạm cữ hai đầu dầm", S_EDGE_MECH + "exitX=0.35;exitY=0;entryX=0.5;entryY=1;", points=[(207, 700), (215, 700)])
    p.add_edge("b4", "ext_hoist", "[P3]: Lực kéo F_k, Ma sát ray μ=0.20, Lực cản F_c &amp; Nhiễu lắc tải h=12m", S_EDGE_MECH + "exitX=0.5;exitY=1;entryX=0.5;entryY=0;", points=[(1000, 815), (860, 815)])
    p.add_edge("b6", "ext_env", "[M1]: Tỏa nhiệt lượng xả hãm S3 ra môi trường", S_EDGE_THM)

    return p


# ==============================================================================
# TAB 7: SƠ ĐỒ THAM SỐ HỆ THỐNG (P-DIAGRAM THEO SIX SIGMA — SRS BASELINE A)
# ==============================================================================
def build_tab7_pdiagram_srs() -> DrawioPage:
    p = DrawioPage("tab7_pdiagram", "7. P-Diagram (Six Sigma SRS)", width=1700, height=1120)

    p.add_vertex(
        30, 20, 1640, 55,
        "<b>SƠ ĐỒ THAM SỐ HỆ THỐNG (PARAMETER DIAGRAM / P-DIAGRAM THEO CHUẨN SIX SIGMA — GÓI SOW-1.1)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: srs_xe_con_cau_truc_x2_nhom_8_5_emg (1).md (Mục 2.2.B) &amp; tien_do_cap_nhat_khoi_0_mcr (1).md (Mục 3.2) — Nhóm 8.5-EMG (Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # 1. KHỐI TRÊN: 4 YẾU TỐ NHIỄU TÁC ĐỘNG QUA BIÊN (NOISE FACTORS N1..N4)
    v_noise = p.add_vertex(
        395, 95, 760, 195,
        "<b>4 YẾU TỐ NHIỄU TÁC ĐỘNG QUA BIÊN (NOISE FACTORS N1..N4 — SOW-1.1)</b><hr>"
        "• <b>N1 (Nhiễu biến thiên tải trọng):</b> Khối lượng dịch chuyển thay đổi <b>7.04 lần</b> từ không tải (<b>m_tĩnh = 2,022 kg</b>, F_c = 3,967 N) đến đầy tải (<b>M_Σ = 14,244 kg</b>, F_c = 27,947 N) <i>[Nguồn: PRD-PERM-01, CS-08]</i><br>"
        "• <b>N2 (Nhiễu con lắc cáp treo):</b> Dao động lắc ngang của tải <b>Q = 12,222 kg</b> treo trên cáp dài <b>h ≤ 12 m</b> (tần số góc riêng <b>ω_p = √(g/h) ≈ 0.904 rad/s</b>, chu kỳ <b>T_p ≈ 6.95 s</b>) <i>[Nguồn: CS-01 Mita 1979, CS-04 IEEE 2024]</i><br>"
        "• <b>N3 (Nhiễu điện áp lưới):</b> Dao động áp lưới xoay chiều 3 pha <b>380V ±10% (342V ÷ 418V AC)</b>, tần số 50Hz <i>[Nguồn: PRD ASM-04, CS-08]</i><br>"
        "• <b>N4 (Nhiễu nhiệt chu kỳ S3):</b> Phát nhiệt cuộn dây trong chu kỳ ngắn hạn lặp lại <b>S3 (CD = 40%)</b> làm tăng điện trở rô-to <b>R_2 (+25%)</b> gây trôi đặc tính cơ <i>[Nguồn: PRD-PERM-04, IEC 60034-1]</i>",
        S_BOX_RED_LEFT, "v_noise"
    )

    # 2. KHỐI TRÁI: TÍN HIỆU ĐẦU VÀO ĐIỀU KHIỂN (INPUT SIGNALS)
    v_input = p.add_vertex(
        30, 365, 340, 260,
        "<b>TÍN HIỆU ĐẦU VÀO ĐIỀU KHIỂN<br>(INPUT SIGNALS — SOW-1.1)</b><hr>"
        "• <b>Lệnh vận hành chiều chuyển động:</b><br>"
        "  Tiến (Forward) / Lùi (Reverse)<br><br>"
        "• <b>Lệnh chọn 2 cấp tốc độ công nghệ:</b><br>"
        "  + Chạy nhanh: <b>v_max = 0.12 m/s</b> (7.2 m/phút)<br>"
        "  + Chạy bò định vị: <b>v_creep = 25% ÷ 30% v_max</b><br>"
        "    (0.030 ÷ 0.036 m/s, dải điều chỉnh D ≥ 10:1)<br><br>"
        "• <b>Lệnh dừng chu trình &amp; Quỹ đạo đặt ω*(t)</b><br>"
        "  <i>[Nguồn: PRD ConOps, CS-06, CS-09]</i>",
        S_BOX_GREEN_LEFT, "v_input"
    )

    # 3. KHỐI TRUNG TÂM: HỆ TRUYỀN ĐỘNG ĐIỆN XE CON CẦU TRỤC (SYSTEM TRANSFER FUNCTION)
    v_sys = p.add_vertex(
        465, 365, 620, 260,
        "<b>HỆ TRUYỀN ĐỘNG ĐIỆN XE CON CẦU TRỤC<br>(SYSTEM TRANSFER FUNCTION — ĐỀ x = 2)</b><hr>"
        "Biến đổi điện năng 3 pha 380V/50Hz và lệnh vận hành công nghệ thành chuyển động ngang có kiểm soát của xe con trên <b>4 góc phần tư (I, II, III, IV)</b> với bộ thông số cơ học cố định:<br><br>"
        "• Đường kính bánh xe: <b>d = 0.25 m</b> (ω_bx = 0.96 rad/s ≈ 9.17 rpm)<br>"
        "• Hệ số cản lăn &amp; ma sát gờ ray quy đổi: <b>μ = 0.20</b><br>"
        "• Hiệu suất hộp giảm tốc 3 cấp: <b>η = 0.96</b><br>"
        "• Tự trọng bản thân khung xe con dầm đôi: <b>m_xc = 1,800 kg</b><br>"
        "• Cấu trúc phần cứng &amp; thuật toán: <b>Phương án Solution C (812/1000 điểm ICE)</b><br>"
        "  <i>[Nguồn: Báo cáo BCA-QFD-8.5EMG-TROLLEY-v1.0 Mục 7 &amp; Mục 8]</i>",
        S_CONTAINER_PURPLE, "v_sys"
    )

    # 4. KHỐI DƯỚI: CÁC YẾU TỐ ĐIỀU KHIỂN CỦA HỆ THỐNG (CONTROL FACTORS CF1..CF6)
    v_control = p.add_vertex(
        395, 705, 760, 235,
        "<b>CÁC YẾU TỐ ĐIỀU KHIỂN CỦA HỆ THỐNG (CONTROL FACTORS CF1..CF6 — SOW-1.1)</b><hr>"
        "• <b>CF1:</b> Cấu trúc tách kênh từ thông – mô-men <b>Vector RFOC + Phản hồi 01 Pulse Encoder vòng kín</b> (tách độc lập i_sd, i_sq)<br>"
        "• <b>CF2:</b> Bộ tham số <b>PI dòng điện (K_pi, K_ii theo Tối ưu Module — MO)</b> &amp; <b>PI tốc độ (K_pω, K_iω theo Tối ưu Đối xứng — SO)</b> <i>[Nguồn: CS-06 KPI 2024]</i><br>"
        "• <b>CF3:</b> Giới hạn bộ tạo <b>Quỹ đạo S-Curve 7 đoạn</b> (kẹp cứng <b>a_max = 0.50 m/s²</b>, <b>ρ_max = 2.00 m/s³</b>, thời gian vát góc t_j = 0.25 s) <i>[Nguồn: EC-04]</i><br>"
        "• <b>CF4:</b> Ngưỡng đóng/mở <b>Braking Chopper</b> &amp; công suất <b>Điện trở xả hãm R_h</b> giữ áp thanh cái <b>U_dc(t) &lt; 780 V DC</b> <i>[Nguồn: CS-07 Demag DR, EC-05]</i><br>"
        "• <b>CF5:</b> Logic <b>khóa chéo Tiến/Lùi tại v = 0</b> &amp; đồng bộ <b>mô-men giữ (100%..150% M_đm tại 0 rpm)</b> trước khi mở phanh cơ <i>[Nguồn: TCVN 4244:2005, EC-03]</i><br>"
        "• <b>CF6:</b> Định cỡ công suất động cơ KĐB chế độ <b>S3 (CD = 40%, k_dt ∈ [1.20; 1.50], λ_max ≥ 2.0)</b> <i>[Nguồn: EC-06]</i>",
        S_BOX_BLUE_LEFT, "v_control"
    )

    # 5. KHỐI PHẢI TRÊN: ĐÁP ỨNG LÝ TƯỞNG & CHỈ TIÊU CTQ (CTQ-01..08)
    v_ctq = p.add_vertex(
        1215, 260, 455, 310,
        "<b>ĐÁP ỨNG LÝ TƯỞNG &amp; CHỈ TIÊU CTQ<br>(IDEAL RESPONSE &amp; SYSTEM CTQs — CTQ-01..08)</b><hr>"
        "• <b>CTQ-01 (SRS-PERM-01):</b> Kéo ổn định đầy tải <b>M_Σ = 14,244 kg</b> (F_c = 27,947 N) và không tải <b>m_tĩnh = 2,022 kg</b><br>"
        "• <b>CTQ-02 (SRS-PERM-02, FUNC-02):</b> Đạt <b>v_max = 0.12 m/s</b> và cấp tốc độ bò <b>v_creep = 25% ÷ 30% v_max</b> (D ≥ 10:1)<br>"
        "• <b>CTQ-03 (SRS-PERM-03):</b> Sai lệch tốc độ xác lập <b>e_xl ≤ 5.0%</b><br>"
        "• <b>CTQ-04 (SRS-PERM-04):</b> Độ quá điều chỉnh tốc độ <b>M_p ≤ 10.0%</b><br>"
        "• <b>CTQ-05 (SRS-PERM-05):</b> Gia tốc ngang <b>|a(t)| ≤ 0.50 m/s²</b> (hệ số an toàn bám ray k_bám ≈ 3.92 &gt;&gt; 1.0)<br>"
        "• <b>CTQ-06 (SRS-PERM-06):</b> Độ giật ngang <b>|ρ(t)| ≤ 2.00 m/s³</b><br>"
        "• <b>CTQ-07 (SRS-FUNC-04, 06):</b> Điện áp <b>U_dc(t) &lt; 780 V DC</b> &amp; <b>0 m trôi tải</b> khi đóng/mở phanh cơ tại 0 rpm<br>"
        "• <b>CTQ-08 (SRS-PERM-07):</b> Dự trữ nhiệt <b>k_dt ∈ [1.20; 1.50]</b> ở chế độ S3 (CD = 40%) &amp; <b>λ_max ≥ 2.0</b>",
        S_BOX_GREEN_LEFT, "v_ctq"
    )

    # 6. KHỐI PHẢI DƯỚI: CÁC TRẠNG THÁI LỖI CẦN TRIỆT TIÊU (ERROR STATES E1..E4)
    v_err = p.add_vertex(
        1215, 615, 455, 255,
        "<b>CÁC TRẠNG THÁI LỖI CẦN TRIỆT TIÊU<br>(ERROR STATES E1..E4 — ÁNH XẠ RRM-01..04)</b><hr>"
        "• <b>E1 (RRM-01):</b> Văng lắc tải mạnh trên cáp dài h = 12 m khi khởi động/dừng hoặc sốc cơ khí vỡ răng hộp giảm tốc (nếu |a| &gt; 0.5 hoặc |ρ| &gt; 2.0)<br>"
        "• <b>E2 (RRM-02):</b> Quá áp thanh cái DC-Link (<b>U_dc &gt; 780 V DC</b>) làm nổ tụ / trip biến tần khi hãm tái sinh tải nặng 14,244 kg<br>"
        "• <b>E3 (RRM-03):</b> Sụt tốc độ &gt; 5% ở vùng bò chậm, vọt lố &gt; 10% hoặc giật/trôi xe con khi mở/đóng phanh cơ<br>"
        "• <b>E4 (RRM-04):</b> Quá nhiệt cháy cuộn dây động cơ ở chế độ S3-40% (k_dt &lt; 1.20) hoặc chọn dư công suất gây lãng phí (k_dt &gt; 1.50)",
        S_BOX_RED_LEFT, "v_err"
    )

    # Bảng tóm tắt ánh xạ ở đáy
    p.add_vertex(
        35, 965, 1630, 120,
        "<b>BẢNG GIẢI TRÌNH VAI TRÒ CỦA P-DIAGRAM TRONG CHUỖI TRUY XUẤT KHỐI 1 (SRS BASELINE A &amp; DVP&amp;R L0):</b><hr>"
        "• <b>Tín hiệu đầu vào (Inputs) + Yếu tố điều khiển (CF1..CF6)</b> → Chuyển hóa trực tiếp thành <b>7 Yêu cầu Chức năng &amp; Logic (SRS-FUNC-01..07)</b>.<br>"
        "• <b>4 Yếu tố Nhiễu (N1..N4)</b> → Đưa vào vế <i>[Điều kiện vận hành / Trạng thái biên]</i> của toàn bộ <b>14 câu lệnh Shall Statements</b> và tiêm trực tiếp vào <b>4 kịch bản mô phỏng TS-01..04</b>.<br>"
        "• <b>8 Chỉ tiêu CTQ (CTQ-01..08) &amp; 4 Trạng thái lỗi (E1..E4)</b> → Khóa cứng thành ngưỡng <b>PASS / FAIL tuyệt đối</b> cho <b>14 bài kiểm chứng DVP-L0-01..14</b>.",
        S_BOX_WHITE
    )

    # Các mũi tên nối
    p.add_edge("v_noise", "v_sys", "Tác động gây nhiễu lên quá trình biến đổi năng lượng", S_EDGE_FAIL + "strokeWidth=2.5;dashed=0;")
    p.add_edge("v_control", "v_sys", "Tham số thiết kế kháng nhiễu (Robust Control Factors)", S_EDGE_MAIN)
    p.add_edge("v_input", "v_sys", "Tín hiệu đặt", S_EDGE_PASS)
    p.add_edge("v_sys", "v_ctq", "Đáp ứng lý tưởng<br>(CTQ-01..08)", S_EDGE_PASS + "exitX=1;exitY=0.25;entryX=0;entryY=0.5;", points=[(1150, 430), (1150, 415)])
    p.add_edge("v_sys", "v_err", "Phát sinh lỗi<br>(Nếu mất kiểm soát)", S_EDGE_FAIL + "exitX=1;exitY=0.75;entryX=0;entryY=0.5;", points=[(1150, 560), (1150, 742)])

    return p


# ==============================================================================
# TAB 8: LƯU ĐỒ KỊCH BẢN SLIDE KHỐI 0 (MCR) & LUỒNG CHUYỂN HÓA KHỐI 0 -> KHỐI 1
# ==============================================================================
def build_tab8_slide_and_wbs_flows() -> DrawioPage:
    p = DrawioPage("tab8_slide_flows", "8. Lưu đồ Kịch bản Khối 0 & Khối 1", width=1650, height=1080)

    p.add_vertex(
        30, 20, 1590, 55,
        "<b>LƯU ĐỒ CẤU TRÚC KỊCH BẢN SLIDE KHỐI 0 (MCR) &amp; LUỒNG PHƯƠNG PHÁP LUẬN CHUYỂN HÓA TỪ KHỐI 0 SANG KHỐI 1 (WBS 1.0)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: BAO_CAO_SLIDE_PPTX_BLOCK_0_MCR.md (Mermaid Flowchart) &amp; BAO_CAO_SLIDE_PPTX_BLOCK_1_SRR.md (Slide 02)</font>",
        S_HEADER_BANNER
    )

    # --- PHẦN 1: MERMAID FLOWCHART TỔNG QUAN BỘ SLIDE KHỐI 0 (4 HỒI / 21 SLIDES) ---
    p.add_vertex(30, 90, 1590, 480, "SƠ ĐỒ 1: TỔNG QUAN CẤU TRÚC BỘ SLIDE KHỐI 0 (CỔNG 1: MCR) — CẤU TRÚC 2 TẦNG (21 SLIDES = 15 MAIN + 6 BACKUP)", S_CONTAINER_GRAY)

    # Hồi 1
    p.add_vertex(55, 135, 350, 395, "HỒI 1: BÌA ĐHBKHN &amp; TỔ CHỨC (Slides 1–3)", S_CONTAINER_BLUE)
    s01 = p.add_vertex(80, 185, 300, 80, "<b>Slide 01: Trang bìa ĐHBKHN</b><br>(Clone 100% Slide 1 gốc — Nhóm 8.5-EMG)", S_BOX_BLUE, "s01")
    s02 = p.add_vertex(80, 295, 300, 80, "<b>Slide 02: Nội dung chính &amp; BLUF WBS 0.0</b><br>(Định vị Cổng MCR &amp; 6 phần báo cáo DMAIC)", S_BOX_BLUE, "s02")
    s03 = p.add_vertex(80, 405, 300, 80, "<b>Slide 03: SOW-0.1 Tổ chức CFT &amp; RACI</b><br>(6 thành viên / 3 tiểu ban chuyên môn)", S_BOX_BLUE, "s03")
    p.add_edge("s01", "s02", "", S_EDGE_MAIN)
    p.add_edge("s02", "s03", "", S_EDGE_MAIN)

    # Hồi 2
    p.add_vertex(435, 135, 450, 395, "HỒI 2: PRD, CASE STUDY &amp; CÔNG NGHỆ (Slides 4–9)", S_CONTAINER_YELLOW)
    s04 = p.add_vertex(455, 180, 200, 85, "<b>Slide 04: 1. PRD — Tổng quan</b><br>Cấu tạo, An toàn &amp; Giải mã đề x=2 (Q=12,222kg)", S_BOX_YELLOW, "s04")
    s05 = p.add_vertex(665, 180, 200, 85, "<b>Slide 05: 1. PRD — Pha M</b><br>Truy ngược vật lý &amp; Khóa 6 giả định 3 hãng", S_BOX_YELLOW, "s05")
    s06 = p.add_vertex(665, 295, 200, 85, "<b>Slide 06: 1. PRD — 8 Mã YC</b><br>Khóa 4 FUNC + 4 PERM (Loại trừ 11 mã ngoài scope)", S_BOX_YELLOW, "s06")
    s07 = p.add_vertex(455, 295, 200, 85, "<b>Slide 07: 2. Case Study</b><br>3 câu hỏi CQ1–CQ3 &amp; 9 hồ sơ (Nhật, Indo, KPI)", S_BOX_YELLOW, "s07")
    s08 = p.add_vertex(455, 410, 200, 85, "<b>Slide 08: 3. Công nghệ</b><br>Chuỗi động học con lắc h=12m, S-Curve &amp; 4Q", S_BOX_YELLOW, "s08")
    s09 = p.add_vertex(665, 410, 200, 85, "<b>Slide 09: 3. Tech Gaps</b><br>Phân tích 7 khoảng trống công nghệ GAP-01..07", S_BOX_YELLOW, "s09")
    p.add_edge("s03", "s04", "", S_EDGE_MAIN, points=[(415, 445), (415, 222)])
    p.add_edge("s04", "s05", "", S_EDGE_MAIN)
    p.add_edge("s05", "s06", "", S_EDGE_MAIN)
    p.add_edge("s06", "s07", "", S_EDGE_MAIN)
    p.add_edge("s07", "s08", "", S_EDGE_MAIN)
    p.add_edge("s08", "s09", "", S_EDGE_MAIN)

    # Hồi 3
    p.add_vertex(915, 135, 330, 395, "HỒI 3: SOW, QFD/HoQ &amp; ICE (Slides 10–13)", S_CONTAINER_GREEN)
    s10 = p.add_vertex(935, 180, 290, 70, "<b>Slide 10: 4. SOW — Ranh giới, WBS</b><br>18 gói WBS, 5 CDRL &amp; 7 chỉ tiêu QCD", S_BOX_GREEN, "s10")
    s11 = p.add_vertex(935, 265, 290, 70, "<b>Slide 11: 5. QFD &amp; HoQ 8×8</b><br>Ngôi nhà chất lượng 8 WHATs × 8 HOWs", S_BOX_GREEN, "s11")
    s12 = p.add_vertex(935, 350, 290, 70, "<b>Slide 12: 5. Hình thái học &amp; ICE</b><br>Chốt Solution C (812/1000 điểm, TRL 2)", S_BOX_GREEN, "s12")
    s13 = p.add_vertex(935, 435, 290, 70, "<b>Slide 13: 5. Sơ đồ Chuẩn Solution C</b><br>Kiến trúc IEC 61800-2 &amp; RFOC + S-Curve", S_BOX_GREEN, "s13")
    p.add_edge("s09", "s10", "", S_EDGE_MAIN, points=[(895, 452), (895, 215)])
    p.add_edge("s10", "s11", "", S_EDGE_MAIN)
    p.add_edge("s11", "s12", "", S_EDGE_MAIN)
    p.add_edge("s12", "s13", "", S_EDGE_MAIN)

    # Hồi 4 & 5
    p.add_vertex(1275, 135, 320, 395, "HỒI 4 &amp; 5: ĐÓNG CỔNG MCR &amp; BACKUP", S_CONTAINER_PURPLE)
    s14 = p.add_vertex(1295, 185, 280, 95, "<b>Slide 14: 6. Sổ 5 Rủi ro RRM-01..05</b><br>&amp; Checklist Cổng MCR (100% PASS → Mở Khối 1)", S_BOX_CRIMSON, "s14")
    s15 = p.add_vertex(1295, 305, 280, 80, "<b>Slide 15: Tài liệu Tham khảo</b><br>&amp; THANK YOU ! (Layout 4 ĐHBKHN)", S_BOX_NAVY, "s15")
    sb0 = p.add_vertex(1295, 410, 280, 95, "<b>Backup Deck: Slides B0-1 → B0-6</b><br>(ConOps 6 pha, Chi tiết CS-01..06, HoQ 8×8, Hình thái học, NASA App P, 11 PRD loại trừ)", S_BOX_PURPLE, "sb0")
    p.add_edge("s13", "s14", "", S_EDGE_MAIN, points=[(1255, 470), (1255, 232)])
    p.add_edge("s14", "s15", "", S_EDGE_MAIN)
    p.add_edge("s15", "sb0", "Phòng thủ Q&A", S_EDGE_SIG)

    # --- PHẦN 2: LUỒNG PHƯƠNG PHÁP LUẬN CHUYỂN HÓA TỪ KHỐI 0 SANG KHỐI 1 (WBS 1.0 — SLIDE 02 KHỐI 1) ---
    p.add_vertex(30, 595, 1590, 450, "SƠ ĐỒ 2: LUỒNG PHƯƠNG PHÁP LUẬN CHUYỂN HÓA TỪ KHỐI 0 (CỔNG MCR) SANG KHỐI 1 (CỔNG SRR-EVT — WBS 1.0)", S_CONTAINER_BLUE)

    w0 = p.add_vertex(
        55, 655, 275, 155,
        "<b>ĐẦU VÀO ĐÃ KHÓA TẠI CỔNG 1 (MCR)</b><hr>"
        "• <b>PRD v3.0 (Frozen):</b> 8 mã yêu cầu In-Scope (4 FUNC + 4 PERM)<br>"
        "• <b>HoQ 8×8:</b> 8 đặc tính EC-01..08 &amp; trọng số w_j%<br>"
        "• <b>Solution C (812/1000):</b> ĐC KĐB S3 + RFOC + Encoder + S-Curve + R_h<br>"
        "• <b>Sổ RRM:</b> 5 rủi ro RRM-01..05",
        S_BOX_BLUE_LEFT, "w0"
    )

    w1 = p.add_vertex(
        370, 655, 275, 155,
        "<b>BƯỚC 1: KHOANH VÙNG BIÊN &amp; NHIỄU<br>(GÓI SOW-1.1 — ĐÔNG CHỦ TRÌ)</b><hr>"
        "• Dựng <b>System Boundary Diagram</b> theo chuẩn IEC 61800-2 (3 phân vùng, 10 giao diện [P/E/I/M])<br>"
        "• Dựng <b>P-Diagram (Six Sigma)</b> khóa 4 yếu tố nhiễu N1..N4, 6 yếu tố điều khiển CF1..CF6 &amp; 4 lỗi E1..E4",
        S_BOX_YELLOW_LEFT, "w1"
    )

    w2 = p.add_vertex(
        685, 655, 275, 155,
        "<b>BƯỚC 2: CHỐT SƠ BỘ CHỈ TIÊU TRỌNG YẾU<br>(GÓI SOW-1.1 — ĐÔNG CHỦ TRÌ)</b><hr>"
        "• Khóa cứng <b>8 chỉ tiêu chất lượng (CTQ-01..08)</b> từ đầu ra P-Diagram<br>"
        "• Khóa cứng <b>5 giới hạn an toàn vận hành (CTS-01..05)</b> trong phạm vi FUNC &amp; PERM (k_bám, U_dc, phanh 0 rpm, khóa chéo, nhiệt S3)",
        S_BOX_RED_LEFT, "w2"
    )

    w3 = p.add_vertex(
        1000, 655, 275, 155,
        "<b>BƯỚC 3: PHÂN RÃ YÊU CẦU NGUYÊN TỬ<br>(GÓI SOW-1.2 — TRUNG CHỦ TRÌ)</b><hr>"
        "• Áp dụng cú pháp <b>ISO/IEC/IEEE 29148</b> (Shall Statements + 8 cột Metadata)<br>"
        "• Phân rã 8 PRD + 8 EC thành đúng <b>14 Yêu cầu Nguyên tử SRS Baseline A</b>:<br>"
        "  + <b>7 mã SRS-FUNC-01..07</b><br>"
        "  + <b>7 mã SRS-PERM-01..07</b>",
        S_BOX_CRIMSON, "w3"
    )

    w4 = p.add_vertex(
        1315, 655, 280, 155,
        "<b>BƯỚC 4: TRUY XUẤT RTM &amp; DVP&amp;R L0<br>(GÓI SOW-1.3 — TRUNG &amp; VĂN HƯNG)</b><hr>"
        "• Lập <b>Ma trận RTM 2 chiều</b> (Xuôi &amp; Ngược DMAIC) đạt độ phủ <b>100%</b><br>"
        "• Lập <b>Kế hoạch DVP&amp;R L0</b> gồm <b>14 bài đo DVP-L0-01..14</b> gom vào <b>4 kịch bản Simulink TS-01..04</b><br>"
        "• Khóa quy tắc lọc đạo hàm đo Jerk ρ(t)",
        S_BOX_GREEN_LEFT, "w4"
    )

    p.add_edge("w0", "w1", "", S_EDGE_MAIN)
    p.add_edge("w1", "w2", "", S_EDGE_MAIN)
    p.add_edge("w2", "w3", "", S_EDGE_MAIN)
    p.add_edge("w3", "w4", "", S_EDGE_PASS)

    # 4 Thẻ KPI kết quả cổng SRR-EVT bên dưới
    kpi1 = p.add_vertex(55, 855, 360, 155, "<b>KPI 1: 14 MÃ SRS NGUYÊN TỬ (100% ĐO ĐƯỢC)</b><hr>• 7 mã Chức năng &amp; Logic (SRS-FUNC-01..07)<br>• 7 mã Hiệu năng định lượng (SRS-PERM-01..07)<br>• 0% từ ngữ định tính mơ hồ, 100% có dung sai số học", S_BOX_WHITE)
    kpi2 = p.add_vertex(450, 855, 360, 155, "<b>KPI 2: 8 CHỈ TIÊU CTQ &amp; 5 GIỚI HẠN CTS</b><hr>• Khóa v_max = 0.12 m/s, v_creep = 0.030..0.036 m/s<br>• Khóa |a| ≤ 0.50 m/s², |ρ| ≤ 2.00 m/s³, e_xl ≤ 5%, M_p ≤ 10%<br>• Khóa U_dc &lt; 780 V DC, k_dt ∈ [1.20; 1.50], λ_max ≥ 2.0", S_BOX_WHITE)
    kpi3 = p.add_vertex(845, 855, 360, 155, "<b>KPI 3: 100% ĐỘ PHỦ MA TRẬN RTM 2 CHIỀU</b><hr>• Truy xuất xuôi: 8/8 PRD &amp; 8/8 HoQ EC → 14/14 SRS → 14/14 DVP-L0<br>• Truy xuất ngược: Nối khép kín GAP-01..07, P-Diagram, RRM-01..05<br>• 0 Yêu cầu mồ côi (Zero Orphan) &amp; 0 Yêu cầu thừa (Zero Gold-Plating)", S_BOX_WHITE)
    kpi4 = p.add_vertex(1240, 855, 355, 155, "<b>KPI 4: THÔNG QUA CỔNG 2 (SRR-EVT — TRL 3)</b><hr>• Đóng băng chính thức <b>SRS Baseline A</b> (Ngày 15/10/2026)<br>• Cấp phép mở khóa <b>Khối 2 (PDR-EVT):</b> Lập kiến trúc SAD/ICD, bảng BOM 3 cấp và phân tích DFMEA L1", S_BOX_GREEN_LEFT)

    return p


# ==============================================================================
# TAB 9: CHU TRÌNH PHỐI HỢP PHANH 0 RPM & SƠ ĐỒ PHỄU TRUY XUẤT RTM 2 CHIỀU
# ==============================================================================
def build_tab9_brake_logic_and_rtm_funnel() -> DrawioPage:
    p = DrawioPage("tab9_brake_rtm", "9. Logic Phanh 0 rpm & Phễu RTM", width=1650, height=1080)

    p.add_vertex(
        30, 20, 1590, 55,
        "<b>SƠ ĐỒ CHU TRÌNH PHỐI HỢP PHANH CƠ TẠI TỐC ĐỘ 0 (SRS-FUNC-03, 04) &amp; PHỄU TRUY XUẤT YÊU CẦU 2 CHIỀU (RTM FUNNEL)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: generate_block_1_pptx.py (Slide 08 &amp; Slide 10) &amp; rtm_dvp_xe_con_cau_truc_x2_nhom_8_5_emg.md — Nhóm 8.5-EMG (Đề x = 2)</font>",
        S_HEADER_BANNER
    )

    # --- PHẦN 1: SƠ ĐỒ LOGIC PHỐI HỢP MÔ-MEN GIỮ TỐC ĐỘ 0 & DỪNG CHỦ ĐỘNG CATEGORY 1 (SLIDE 08 KHỐI 1) ---
    p.add_vertex(30, 90, 1590, 390, "SƠ ĐỒ 1: CHU TRÌNH BẮT TAY ĐỒNG BỘ MÔ-MEN GIỮ TỐC ĐỘ 0 (SRS-FUNC-04) &amp; DỪNG CHỦ ĐỘNG CATEGORY 1 (SRS-FUNC-03)", S_CONTAINER_BLUE)

    st1 = p.add_vertex(
        60, 155, 225, 145,
        "<b>BƯỚC 1: NHẬN LỆNH CHẠY</b><hr>"
        "• Kiểm tra khóa liên động (v = 0)<br>"
        "• Biến tần cấp dòng từ hóa <b>i_sd*</b><br>"
        "• Thiết lập đầy đủ từ thông rô-to <b>Ψ_r</b> định mức",
        S_BOX_NAVY, "st1"
    )
    st2 = p.add_vertex(
        320, 155, 225, 145,
        "<b>BƯỚC 2: GIỮ TẢI TẠI 0 RPM<br>(ZERO-SPEED SERVO LOCK)</b><hr>"
        "• Bơm dòng mô-men <b>i_sq*</b><br>"
        "• Sinh mô-men điện từ <b>M_hold ∈ [100%; 150%] M_đm ≥ M_c.tĩnh</b> ngay tại 0 rpm",
        S_BOX_CRIMSON, "st2"
    )
    st3 = p.add_vertex(
        580, 155, 225, 145,
        "<b>BƯỚC 3: NHẢ PHANH CƠ KHÍ</b><hr>"
        "• Sau Δt_hold = 100 ÷ 200 ms, xuất lệnh mở má phanh điện từ<br>"
        "• Tải đã được đỡ bằng từ trường → <b>Độ trôi tải Δx_trôi = 0 mm</b>",
        S_BOX_GREEN, "st3"
    )
    st4 = p.add_vertex(
        840, 155, 225, 145,
        "<b>BƯỚC 4: CHẠY QUỸ ĐẠO S-CURVE</b><hr>"
        "• Tăng tốc mềm theo S-Curve 7 đoạn (<b>|a| ≤ 0.50 m/s², |ρ| ≤ 2.00 m/s³</b>)<br>"
        "• Bám ổn định <b>v_max = 0.12 m/s</b> hoặc <b>v_creep = 0.030..0.036 m/s</b>",
        S_BOX_BLUE, "st4"
    )
    st5 = p.add_vertex(
        1100, 155, 225, 145,
        "<b>BƯỚC 5: DỪNG CHỦ ĐỘNG CAT. 1<br>(HÃM ĐIỆN 4 GÓC PHẦN TƯ)</b><hr>"
        "• Khi nhận lệnh Dừng / Đảo chiều: Hãm tái sinh ở Góc II / IV theo S-Curve về <b>v(t) = 0 m/s</b><br>"
        "• Chopper + R_h kẹp <b>U_dc &lt; 780V</b>",
        S_BOX_YELLOW, "st5"
    )
    st6 = p.add_vertex(
        1360, 155, 230, 145,
        "<b>BƯỚC 6: KHÓA PHANH &amp; ĐẢO CHIỀU</b><hr>"
        "• Chỉ khi Encoder xác nhận <b>|v(t)| ≈ 0 m/s</b>:<br>"
        "  + Nếu Dừng: Đóng phanh cơ khóa trục → Ngắt xung IGBT.<br>"
        "  + Nếu Đảo chiều: Cho phép đổi dấu tốc độ đặt.",
        S_BOX_PURPLE, "st6"
    )

    p.add_edge("st1", "st2", "", S_EDGE_MAIN)
    p.add_edge("st2", "st3", "", S_EDGE_MAIN)
    p.add_edge("st3", "st4", "", S_EDGE_MAIN)
    p.add_edge("st4", "st5", "", S_EDGE_MAIN)
    p.add_edge("st5", "st6", "", S_EDGE_PASS)

    p.add_vertex(
        60, 330, 1530, 125,
        "<b>Ý NGHĨA KỸ THUẬT &amp; BÀI KIỂM CHỨNG TƯƠNG ỨNG TRONG DVP&amp;R LEVEL 0 (MỤC 3.3 RTM &amp; DVP&amp;R):</b><hr>"
        "• <b>Bảo vệ hộp giảm tốc chống xoắn gãy trục (SRS-FUNC-03 / CTS-04):</b> Khóa chéo phần mềm cấm tuyệt đối việc đảo thứ tự pha / đảo dấu mô-men đột ngột (Plugging) khi xe con đang có vận tốc v(t) ≠ 0. Kiểm chứng bằng kịch bản cưỡng bức <b>TS-03 (Bài đo DVP-L0-03)</b>.<br>"
        "• <b>Chống giật và chống trôi xe con khi đóng/nhả phanh (SRS-FUNC-04 / CTS-03):</b> Phối hợp nhịp nhàng giữa mô-men điện từ của biến tần RFOC tại 0 rpm và độ trễ cơ khí của phanh điện từ theo TCVN 4244:2005 Mục 1.5.7.2.9. Kiểm chứng bằng <b>Bài đo DVP-L0-04</b>.",
        S_BOX_WHITE
    )

    # --- PHẦN 2: SƠ ĐỒ PHỄU TRUY XUẤT YÊU CẦU 2 CHIỀU (BIDIRECTIONAL RTM FUNNEL — SLIDE 10 KHỐI 1) ---
    p.add_vertex(30, 505, 1590, 540, "SƠ ĐỒ 2: KIẾN TRÚC PHỄU TRUY XUẤT YÊU CẦU 2 CHIỀU (BI-DIRECTIONAL TRACEABILITY MATRIX — RTM SOW-1.3)", S_CONTAINER_GREEN)

    f_col1 = p.add_vertex(
        60, 570, 320, 330,
        "<b>TẦNG 1: ĐẦU BÀI &amp; YÊU CẦU SẢN PHẨM<br>(PRD v3.0 FROZEN — KHỐI 0)</b><hr>"
        "<b>• 4 Mã Yêu cầu Chức năng (WHATs):</b><br>"
        "  - PRD-FUNC-01: Di chuyển 2 chiều &amp; Hãm 4Q<br>"
        "  - PRD-FUNC-02: 2 cấp tốc độ Nhanh / Bò<br>"
        "  - PRD-FUNC-03: Phản hồi vòng kín Encoder<br>"
        "  - PRD-FUNC-04: Xả hãm R_h &amp; Phanh cơ<br><br>"
        "<b>• 4 Mã Yêu cầu Hiệu năng (WHATs):</b><br>"
        "  - PRD-PERM-01: Tải Q=12,222kg (M_Σ=14,244kg)<br>"
        "  - PRD-PERM-02: v_max=0.12m/s, e_xl≤5%, M_p≤10%<br>"
        "  - PRD-PERM-03: |a|≤0.5m/s², |ρ|≤2.0m/s³ (h=12m)<br>"
        "  - PRD-PERM-04: Chế độ S3-40%, k_dt≥1.2, 380V±10%",
        S_BOX_BLUE_LEFT, "f_col1"
    )

    f_col2 = p.add_vertex(
        455, 570, 320, 330,
        "<b>TẦNG 2: ĐẶC TÍNH KỸ THUẬT NGÔI NHÀ HoQ<br>(BCA-QFD v1.0 — 8 MÃ EC-01..08)</b><hr>"
        "• <b>EC-01 (13.38%):</b> Mô-men định mức &amp; cực đại<br>"
        "• <b>EC-02 (12.11%):</b> Dải điều chỉnh D ≥ 10:1 &amp; e_xl<br>"
        "• <b>EC-03 (12.56%):</b> Đáp ứng vòng dòng &lt; 10ms &amp; M_p<br>"
        "• <b>EC-04 (11.32%):</b> Quỹ đạo S-Curve giới hạn |a|, |ρ|<br>"
        "• <b>EC-05 (14.41% - Số 1):</b> Chopper &amp; R_h (<780V)<br>"
        "• <b>EC-06 (10.10%):</b> Công suất đẳng trị S3 (k_dt)<br>"
        "• <b>EC-07 (14.46% - Số 1):</b> Độ phân giải Encoder<br>"
        "• <b>EC-08 (11.67%):</b> Giảm lắc không cảm biến cáp<br><br>"
        "<i>(Tổng trọng số chuẩn hóa: 100.00%)</i>",
        S_BOX_YELLOW_LEFT, "f_col2"
    )

    f_col3 = p.add_vertex(
        850, 570, 340, 330,
        "<b>TẦNG 3: ĐẶC TẢ YÊU CẦU HỆ THỐNG<br>(SRS BASELINE A — 14 MÃ NGUYÊN TỬ)</b><hr>"
        "<b>• 7 Mã Chức năng &amp; Logic (SRS-FUNC-01..07):</b><br>"
        "  - FUNC-01 (tách từ PRD-FUNC-01): Kéo 2 chiều<br>"
        "  - FUNC-02 (từ PRD-FUNC-02): Chế độ bò D ≥ 10:1<br>"
        "  - FUNC-03 (tách từ PRD-FUNC-01): Cấm đảo khi v≠0<br>"
        "  - FUNC-04 (tách từ PRD-FUNC-04): Giữ 0 rpm &amp; Phanh<br>"
        "  - FUNC-05 (từ PRD-FUNC-03): RFOC + 01 Encoder<br>"
        "  - FUNC-06 (tách từ PRD-FUNC-04): Chopper R_h &lt;780V<br>"
        "  - FUNC-07 (tách từ PRD-FUNC-02): S-Curve 7 đoạn<br><br>"
        "<b>• 7 Mã Hiệu năng (SRS-PERM-01..07):</b><br>"
        "  - PERM-01 (F_c=27,947N) | PERM-02 (v=0.12m/s)<br>"
        "  - PERM-03 (e_xl≤5%) | PERM-04 (M_p≤10%)<br>"
        "  - PERM-05 (|a|≤0.5) | PERM-06 (|ρ|≤2.0) | PERM-07 (S3)",
        S_BOX_CRIMSON, "f_col3"
    )

    f_col4 = p.add_vertex(
        1265, 570, 325, 330,
        "<b>TẦNG 4: KẾ HOẠCH KIỂM CHỨNG CẤP HỆ THỐNG<br>(DVP&amp;R LEVEL 0 — 14 BÀI ĐO &amp; 4 KỊCH BẢN)</b><hr>"
        "• <b>14 Bài đo nguyên tử (DVP-L0-01 ÷ DVP-L0-14):</b><br>"
        "  Ánh xạ đối xứng 1–1 với 14 mã SRS Baseline A.<br><br>"
        "• <b>3 Phương pháp Kiểm chứng kết hợp:</b><br>"
        "  - <b>A (Analysis):</b> Tính giải tích (CDRL-01, 02)<br>"
        "  - <b>S (Simulation):</b> Mô phỏng Simulink (CDRL-05)<br>"
        "  - <b>I (Inspection):</b> Thanh tra sơ đồ &amp; tham số<br><br>"
        "• <b>4 Kịch bản Tích hợp Master (TS-01..TS-04):</b><br>"
        "  Tiêm đủ 4 yếu tố nhiễu N1..N4 trên MATLAB/Simulink",
        S_BOX_GREEN_LEFT, "f_col4"
    )

    p.add_edge("f_col1", "f_col2", "Chuyển hóa<br>WHATs → HOWs", S_EDGE_MAIN + "endArrow=classic;startArrow=classic;")
    p.add_edge("f_col2", "f_col3", "Phân rã<br>Nguyên tử", S_EDGE_MAIN + "endArrow=classic;startArrow=classic;")
    p.add_edge("f_col3", "f_col4", "Kiểm chứng<br>1–1 (V&V)", S_EDGE_PASS + "endArrow=classic;startArrow=classic;")

    p.add_vertex(
        60, 925, 1530, 95,
        "<b>KẾT QUẢ KIỂM TOÁN ĐỘ PHỦ TRUY XUẤT TẠI CỔNG 2 (SRR-EVT AUDIT RESULT):</b><hr>"
        "• <b>Chiều xuôi (Forward Traceability):</b> 100% (8/8 mã PRD In-Scope &amp; 8/8 mã HoQ EC) được hiện thực hóa bởi 14 mã SRS và có bài đo DVP-L0 kiểm chứng → <b>0 Yêu cầu bị bỏ sót (Zero Unverified Requirement)</b>.<br>"
        "• <b>Chiều ngược (Backward Traceability):</b> 100% (14/14 mã SRS) đều truy ngược về đúng nhu cầu gốc trong PRD, Tech Gaps (GAP-01..07), P-Diagram (N1..N4) và Sổ rủi ro (RRM-01..05) → <b>0 Yêu cầu mồ côi / 0 Yêu cầu tự bịa ngoài phạm vi (Zero Orphan / Zero Gold-Plating)</b>.",
        S_BOX_WHITE
    )

    return p


# ==============================================================================
# TAB 10: SƠ ĐỒ KHỐI TRÍCH XUẤT GIA TỐC a(t) & BỘ LỌC VI PHÂN THỰC ĐO JERK ρ(t)
# ==============================================================================
def build_tab10_simulink_jerk_filter() -> DrawioPage:
    p = DrawioPage("tab10_simulink_filter", "10. Sơ đồ Đo a(t) & Lọc Jerk Simulink", width=1650, height=980)

    p.add_vertex(
        30, 20, 1590, 55,
        "<b>SƠ ĐỒ KHỐI TRÍCH XUẤT GIA TỐC a(t) &amp; BỘ LỌC VI PHÂN THỰC ĐO ĐỘ GIẬT ρ(t) TRÊN MATLAB/SIMULINK (KIỂM SOÁT RRM-05)</b><br>"
        "<font style='font-size:11px;font-weight:normal;'>Nguồn: rtm_dvp_xe_con_cau_truc_x2_nhom_8_5_emg.md (Mục 3.4) &amp; generate_block_1_pptx.py (Slide 14) — Nhóm 8.5-EMG (Phụ trách: Phạm Văn Hưng)</font>",
        S_HEADER_BANNER
    )

    # Khung cảnh báo kỹ thuật phía trên
    p.add_vertex(
        30, 95, 1590, 195,
        "<b>TẠI SAO PHẢI CHUẨN HÓA CẤU HÌNH ĐO ĐẠO HÀM GIA TỐC a(t) VÀ ĐỘ GIẬT ρ(t) TRÊN MATLAB/SIMULINK? (RỦI RO RRM-05)</b><hr>"
        "• <b>Bẫy kỹ thuật phổ biến:</b> Trong mô hình biến tần IGBT điều chế độ rộng xung SVPWM (tần số băm xung f_PWM = 2 ÷ 5 kHz), tín hiệu mô-men điện từ M_e(t) và vận tốc v(t) luôn chứa thành phần đập mạch tần số cao.<br>"
        "• <b>Hậu quả nếu dùng khối Derivative thuần túy (du/dt):</b> Nếu đặt 2 khối <code>Derivative (du/dt)</code> nối tiếp sau v(t) hoặc dùng bước giải (Step size) quá thô, phép đạo hàm số học sẽ khuếch đại nhiễu băm xung thành các <b>gai nhọn vô cùng lớn (Numerical Spikes &gt;&gt; 100 m/s³)</b>, làm kết luận nhầm là hệ thống trượt yêu cầu <b>|ρ(t)| ≤ 2.00 m/s³ (SRS-PERM-06)</b>.<br>"
        "• <b>Giải pháp chuẩn hóa tại Mục 3.4 (RTM &amp; DVP&amp;R L0):</b> Khóa cứng <b>Solver Ts ≤ 10⁻⁴ s (0.1 ms)</b> + Trích xuất <b>a_xe(t)</b> trực tiếp từ nút lực cơ học trước khâu tích phân + Đo <b>ρ_xe(t)</b> qua <b>khâu vi phân thực có lọc thông thấp bậc nhất G_d(s)</b>.",
        S_BOX_RED_LEFT
    )

    # Khung sơ đồ khối Simulink ở giữa
    p.add_vertex(
        30, 315, 1590, 420,
        "SƠ ĐỒ KHỐI CẤU HÌNH ĐO KIỂM CHUẨN TRÊN MATLAB/SIMULINK (ÁP DỤNG CHO KỊCH BẢN TS-01..TS-04 &amp; BÀI ĐO DVP-L0-12, DVP-L0-13)",
        S_CONTAINER_BLUE
    )

    # Các lực đầu vào nút tổng
    f_keo = p.add_vertex(65, 380, 220, 65, "<b>Lực kéo bánh xe F_kéo(t)</b><br>Từ mô-men ĐC &amp; Hộp số η=0.96", S_BOX_BLUE, "f_keo")
    f_can = p.add_vertex(65, 475, 220, 65, "<b>Lực cản tĩnh F_cản(t)</b><br>F_c = 27,947 N (đầy tải μ=0.20)", S_BOX_YELLOW, "f_can")
    f_lac = p.add_vertex(65, 570, 220, 65, "<b>Lực căng ngang cáp F_lắc(t)</b><br>M_tải·g·sin(θ) (cáp h = 12 m)", S_BOX_RED, "f_lac")

    sum_f = p.add_vertex(355, 482, 50, 50, "<b>+</b><br><b>− &nbsp; −</b>", "ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#FFFFFF;strokeColor=#0E2841;strokeWidth=2.5;fontSize=13;", "sum_f")

    b_mass = p.add_vertex(
        475, 460, 210, 95,
        "<b>KHỐI CHIA KHỐI LƯỢNG</b><hr>"
        "<b>1 / (m_xc + m_nh)</b><br>"
        "(m_xc = 1,800 kg, m_nh = 222 kg)",
        S_BOX_CRIMSON, "b_mass"
    )

    # Nút rẽ nhánh a_xe(t)
    dot_a = p.add_vertex(755, 501, 12, 12, "", "ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#C00000;strokeColor=#C00000;", "dot_a")

    # Nhánh trên: Tích phân 1 -> v_xe(t) -> Tích phân 2 -> x_xe(t)
    b_int1 = p.add_vertex(
        850, 370, 195, 85,
        "<b>KHÂU TÍCH PHÂN 1</b><hr>"
        "<b>∫ a_xe(t) dt &nbsp; (1 / s)</b><br>"
        "Ra vận tốc dài <b>v_xe(t)</b>",
        S_BOX_BLUE, "b_int1"
    )

    b_int2 = p.add_vertex(
        1125, 370, 195, 85,
        "<b>KHÂU TÍCH PHÂN 2</b><hr>"
        "<b>∫ v_xe(t) dt &nbsp; (1 / s)</b><br>"
        "Ra vị trí xe con <b>x_xe(t)</b>",
        S_BOX_GREEN, "b_int2"
    )

    scope_v = p.add_vertex(
        1390, 365, 200, 95,
        "<b>Scope / Workspace: v(t), x(t)</b><hr>"
        "Kiểm chứng <b>DVP-L0-09, 10, 11</b><br>"
        "(v_max=0.12, e_xl≤5%, M_p≤10%)",
        S_BOX_NAVY, "scope_v"
    )

    # Nhánh giữa: Scope đo trực tiếp a_xe(t)
    scope_a = p.add_vertex(
        1390, 480, 200, 85,
        "<b>Scope / Workspace: a_xe(t)</b><hr>"
        "Kiểm chứng <b>DVP-L0-12</b><br>"
        "<b>|a(t)| ≤ 0.50 m/s²</b> (SRS-PERM-05)",
        S_BOX_CRIMSON, "scope_a"
    )

    # Nhánh dưới: Khâu vi phân thực có lọc thông thấp bậc nhất G_d(s) -> Scope đo ρ_xe(t)
    b_gd = p.add_vertex(
        850, 585, 470, 105,
        "<b>KHÂU VI PHÂN THỰC ĐO ĐỘ GIẬT (FILTERED DERIVATIVE G_d(s))</b><hr>"
        "<b>G_d(s) = s / (T_f · s + 1) &nbsp;&nbsp; với &nbsp; T_f = 0.005 ÷ 0.01 s (f_c ≈ 16 ÷ 32 Hz)</b><br>"
        "Bảo toàn 100% biên độ Jerk cơ học (0.14 ÷ 2 Hz) &amp; cắt sạch gai nhiễu PWM kHz",
        S_BOX_GREEN, "b_gd"
    )

    scope_j = p.add_vertex(
        1390, 595, 200, 85,
        "<b>Scope / Workspace: ρ_xe(t)</b><hr>"
        "Kiểm chứng <b>DVP-L0-13</b><br>"
        "<b>|ρ(t)| ≤ 2.00 m/s³</b> (SRS-PERM-06)",
        S_BOX_GREEN, "scope_j"
    )

    # Nối dây
    p.add_edge("f_keo", "sum_f", "+", S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.25;", points=[(320, 412), (320, 495)])
    p.add_edge("f_can", "sum_f", "−", S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("f_lac", "sum_f", "−", S_EDGE_MAIN + "exitX=1;exitY=0.5;entryX=0;entryY=0.75;", points=[(320, 602), (320, 520)])

    p.add_edge("sum_f", "b_mass", "∑F_ngang", S_EDGE_MAIN)
    p.add_edge("b_mass", "dot_a", "a_xe(t) thực", S_EDGE_POWER)

    p.add_edge("dot_a", "b_int1", "", S_EDGE_MAIN + "exitX=0.5;exitY=0;entryX=0;entryY=0.5;", points=[(761, 412)])
    p.add_edge("b_int1", "b_int2", "v_xe(t)", S_EDGE_MAIN)
    p.add_edge("b_int2", "scope_v", "v(t), x(t)", S_EDGE_MAIN)

    p.add_edge("dot_a", "scope_a", "Trích xuất trực tiếp a_xe(t) trước khâu 1/s", S_EDGE_POWER + "exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.add_edge("dot_a", "b_gd", "Đưa a_xe(t) vào bộ lọc G_d(s)", S_EDGE_PASS + "exitX=0.5;exitY=1;entryX=0;entryY=0.5;", points=[(761, 637)])
    p.add_edge("b_gd", "scope_j", "ρ_xe(t) đã lọc chuẩn", S_EDGE_PASS)

    # 3 Hộp quy tắc khóa cứng ở đáy
    p.add_vertex(
        30, 760, 510, 180,
        "<b>QUY TẮC 1: CẤU HÌNH SOLVER &amp; BƯỚC LẤY MẪU (MỤC 3.4.1)</b><hr>"
        "• <b>Bộ giải tích phân (Solver):</b> Dùng <code>ode23tb</code> (stiff/TR-BDF2) hoặc <code>ode4</code> (Runge-Kutta bậc 4).<br>"
        "• <b>Bước thời gian tối đa (Max step size / Sample time):</b> Khóa cứng <b>T_s ≤ 10⁻⁴ s (0.1 ms)</b> để đồng bộ với tần số băm xung SVPWM của biến tần.",
        S_BOX_WHITE
    )
    p.add_vertex(
        570, 760, 510, 180,
        "<b>QUY TẮC 2: ĐIỂM LẤY MẪU VẬT LÝ &amp; HẰNG SỐ LỌC T_f (MỤC 3.4.2–3.4.3)</b><hr>"
        "• <b>Gia tốc a_xe(t):</b> Lấy ngay tại đầu ra khối <code>1/(m_xc + m_nh)</code> (trước khối tích phân <code>1/s</code>).<br>"
        "• <b>Độ giật ρ_xe(t):</b> Đi qua hàm truyền <code>G_d(s) = s / (T_f·s + 1)</code> với <b>T_f = 0.005 ÷ 0.01 s</b> (tần số cắt 16 ÷ 32 Hz &gt;&gt; tần số con lắc 0.144 Hz).",
        S_BOX_WHITE
    )
    p.add_vertex(
        1110, 760, 510, 180,
        "<b>QUY TẮC 3: HẬU XỬ LÝ TỰ ĐỘNG TRÊN MATLAB WORKSPACE (MỤC 3.4.4)</b><hr>"
        "• Xuất toàn bộ tín hiệu ra <code>To Workspace</code> ở định dạng <code>Structure with Time</code>.<br>"
        "• Chạy script <code>.m</code> tự động trích xuất giá trị cực đại <code>max(abs(a_xe))</code>, <code>max(abs(rho_xe))</code>, <code>max(U_dc)</code> để điền vào cột <b>Report</b> của bảng <b>DVP&amp;R L0</b> ở Khối 5.",
        S_BOX_WHITE
    )

    return p


def main():
    base_dir = r"D:\Tài liệu học tập\Kỳ 2026.1\Thiết Kế TĐĐ\Project\SE_Hoc"
    out_dir = os.path.join(base_dir, "drawio")
    os.makedirs(out_dir, exist_ok=True)

    pages_info = [
        ("01_Luu_Do_Du_An_6_Khoi_7_Cong_EVLEP003_HBK.drawio", build_tab1_project_flowchart()),
        ("02_Chuoi_Truy_Xuat_Tai_Lieu_Va_V_Model.drawio", build_tab2_traceability_vmodel()),
        ("03_Kien_Truc_PDS_IEC_61800_2_Solution_C.drawio", build_tab3_iec61800_pds()),
        ("04_Mach_Vong_Dieu_Khien_RFOC_S_Curve_Solution_C.drawio", build_tab4_rfoc_control_loop()),
        ("05_So_Do_Ranh_Gioi_He_Thong_Boundary_Diagram_SRS.drawio", build_tab5_boundary_srs()),
        ("06_So_Do_Bien_10_Giao_Dien_Vat_Ly_CAM_NANG.drawio", build_tab6_boundary_10_interfaces()),
        ("07_So_Do_Tham_So_P_Diagram_Six_Sigma_SRS.drawio", build_tab7_pdiagram_srs()),
        ("08_Luu_Do_Kich_Ban_Slide_Khoi_0_Va_Khoi_1.drawio", build_tab8_slide_and_wbs_flows()),
        ("09_Luu_Do_Logic_Phanh_Zero_Speed_Va_Pheu_RTM.drawio", build_tab9_brake_logic_and_rtm_funnel()),
        ("10_So_Do_Khoi_Trich_Xuat_Gia_Toc_Va_Loc_Jerk_Simulink.drawio", build_tab10_simulink_jerk_filter()),
    ]

    # 1. Lưu từng file .drawio riêng lẻ
    for fname, page_obj in pages_info:
        fpath = os.path.join(out_dir, fname)
        save_drawio([page_obj], fpath)
        print(f"[OK] Saved individual file: {fpath}")

    # 2. Lưu file Master tổng hợp 10 tab (trong cả SE_Hoc\ và SE_Hoc\drawio\)
    all_pages = [p for _, p in pages_info]
    master_path_1 = os.path.join(base_dir, "SE_Hoc_All_Diagrams_Nhom_8_5_EMG_x2.drawio")
    master_path_2 = os.path.join(out_dir, "00_MASTER_All_10_Diagrams_SE_Hoc_Nhom_8_5_EMG.drawio")
    save_drawio(all_pages, master_path_1)
    save_drawio(all_pages, master_path_2)
    print(f"[OK] Saved master multi-tab file: {master_path_1}")
    print(f"[OK] Saved master multi-tab file: {master_path_2}")


if __name__ == "__main__":
    main()
