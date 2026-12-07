import json
import openpyxl
from openpyxl.utils import get_column_letter

EXCEL_PATH = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx"
OUT_PATH = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json"


def get_fill_hex(cell):
    if cell.fill and cell.fill.fill_type and cell.fill.start_color:
        rgb = str(cell.fill.start_color.rgb)
        if rgb and rgb != "00000000":
            return rgb
    return None


def get_chart_info(ws):
    charts = []
    for idx, ch in enumerate(ws._charts):
        try:
            title = ch.title.tx.rich.p[0].r[0].t
        except Exception:
            title = str(ch.title)
        series_info = []
        for s in ch.series:
            x_ref = s.xVal.numRef.f if s.xVal and s.xVal.numRef else None
            y_ref = s.val.numRef.f if s.val and s.val.numRef else None
            series_info.append({"x": x_ref, "y": y_ref})
        charts.append({
            "index": idx,
            "title": title,
            "type": type(ch).__name__,
            "series": series_info,
        })
    return charts


def get_row_context(sheet_name, ws_v, r, c_idx):
    """Extract adjacent labels, symbols, unit, and source/notes depending on sheet layout."""
    col_letter = get_column_letter(c_idx)
    if sheet_name == "Info":
        return {
            "column_header": None,
            "row_code": None,
            "row_label": None,
            "row_symbol": None,
            "unit": None,
            "source_note": None,
        }

    # Default header from row 1
    header = ws_v.cell(1, c_idx).value

    if sheet_name == "Params":
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 5).value,
            "source_note": {
                "note_formula": ws_v.cell(r, 6).value,
                "source": ws_v.cell(r, 7).value,
                "type": ws_v.cell(r, 8).value,
            },
        }

    if sheet_name == "Phu_tai":
        if c_idx >= 9:  # Columns I..M: S-curve time series table
            return {
                "column_header": ws_v.cell(1, c_idx).value,
                "row_code": None,
                "row_label": f"S-curve time step row {r}",
                "row_symbol": ws_v.cell(1, c_idx).value,
                "unit": {9: "s", 10: "m/s²", 11: "m/s", 12: "N·m", 13: "N·m"}.get(c_idx),
                "source_note": "Bảng số liệu đồ thị S-curve (cột I..M)",
            }
        if 63 <= r <= 71:  # S3 cycle summary table
            hdr = ws_v.cell(63, c_idx).value
            return {
                "column_header": hdr,
                "row_code": ws_v.cell(r, 1).value,
                "row_label": ws_v.cell(r, 2).value,
                "row_symbol": ws_v.cell(r, 3).value,
                "unit": {4: "s", 5: "N·m"}.get(c_idx),
                "source_note": ws_v.cell(r, 6).value,
            }
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 5).value,
            "source_note": {
                "note_formula": ws_v.cell(r, 6).value,
                "source": ws_v.cell(r, 7).value,
            },
        }

    if sheet_name == "Catalogue":
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 9).value,
            "source_note": ws_v.cell(r, 10).value,
        }

    if sheet_name == "Chon_DC":
        if 20 <= r <= 25:  # Sensitivity table a*
            hdr = ws_v.cell(20, c_idx).value
            return {
                "column_header": hdr,
                "row_code": f"sens_a_{r-20}",
                "row_label": f"Độ nhạy a* = {ws_v.cell(r, 2).value} m/s²",
                "row_symbol": hdr,
                "unit": {2: "m/s²", 3: "m/s³", 4: "s", 5: "N·m", 6: "N·m"}.get(c_idx),
                "source_note": "Bảng ảnh hưởng gia tốc đặt a* (CR-19)",
            }
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 9).value,
            "source_note": ws_v.cell(r, 10).value,
        }

    if sheet_name == "Tham_so_DC":
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 5).value,
            "source_note": {
                "note_formula": ws_v.cell(r, 6).value,
                "note": ws_v.cell(r, 7).value,
            },
        }

    if sheet_name == "Thiet_bi":
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 3).value,
            "unit": ws_v.cell(r, 5).value,
            "source_note": {
                "note_formula": ws_v.cell(r, 6).value,
                "source": ws_v.cell(r, 7).value,
            },
        }

    if sheet_name == "Kiem_tra":
        return {
            "column_header": header,
            "row_code": ws_v.cell(r, 1).value,
            "row_label": ws_v.cell(r, 2).value,
            "row_symbol": ws_v.cell(r, 1).value,
            "unit": None,
            "source_note": ws_v.cell(r, 6).value,
        }

    return {}


def main():
    wb_f = openpyxl.load_workbook(EXCEL_PATH, data_only=False)
    wb_v = openpyxl.load_workbook(EXCEL_PATH, data_only=True)

    defined_names = {k: v.attr_text for k, v in wb_f.defined_names.items()}
    total_non_empty = 0
    total_formulas = 0
    sheets_out = {}

    for sname in wb_f.sheetnames:
        ws_f = wb_f[sname]
        ws_v = wb_v[sname]
        cells = []
        formula_count = 0

        for r in range(1, ws_f.max_row + 1):
            for c_idx in range(1, ws_f.max_column + 1):
                cf = ws_f.cell(r, c_idx)
                cv = ws_v.cell(r, c_idx)
                f_val = cf.value
                v_val = cv.value
                if f_val is None and v_val is None:
                    continue

                is_formula = isinstance(f_val, str) and f_val.startswith("=")
                if is_formula:
                    formula_count += 1
                    total_formulas += 1
                total_non_empty += 1

                ctx = get_row_context(sname, ws_v, r, c_idx)
                cells.append({
                    "sheet": sname,
                    "cell": cf.coordinate,
                    "row": r,
                    "col": get_column_letter(c_idx),
                    "column_header": ctx["column_header"],
                    "row_code": ctx["row_code"],
                    "row_label": ctx["row_label"],
                    "row_symbol": ctx["row_symbol"],
                    "unit": ctx["unit"],
                    "source_note": ctx["source_note"],
                    "is_formula": is_formula,
                    "formula": f_val if is_formula else None,
                    "value": v_val,
                    "fill_color": get_fill_hex(cf),
                    "comment": cf.comment.text if cf.comment else None,
                })

        sheets_out[sname] = {
            "max_row": ws_f.max_row,
            "max_column": ws_f.max_column,
            "non_empty_count": len(cells),
            "formula_count": formula_count,
            "charts": get_chart_info(ws_f),
            "cells": cells,
        }

    dump = {
        "workbook": "00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx",
        "sheets_order": wb_f.sheetnames,
        "defined_names": defined_names,
        "defined_names_note": (
            "Không có Excel Named Ranges (definedNames) trong xl/workbook.xml. "
            "Cột A của các sheet chứa mã nội bộ (vd Q, mnh, Fc, CT1..CT14, KT-01..KT-19)."
        ),
        "total_non_empty_cells": total_non_empty,
        "total_formula_cells": total_formulas,
        "sheets": sheets_out,
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(dump, f, ensure_ascii=False, indent=2)

    print(f"Wrote {OUT_PATH}")
    print(f"Total non-empty: {total_non_empty}, total formulas: {total_formulas}")
    for s, info in sheets_out.items():
        print(f"  {s}: {info['non_empty_count']} cells, {info['formula_count']} formulas")


if __name__ == "__main__":
    main()
