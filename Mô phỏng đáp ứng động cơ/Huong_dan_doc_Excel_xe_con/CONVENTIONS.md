# Quy ước chung cho swarm — Tài liệu hướng dẫn công thức Excel xe con

## Mục tiêu
PDF tiếng Việt (LaTeX/Tectonic) giải thích MỌI công thức trong
`..\00_Tinh_toan_Xe_con_x2_v2.0_rut_gon.xlsx` cho người đọc **mù tịt** về truyền động điện,
để họ tự viết tay lại, dựng lại được Excel và giải thích được. 50–80 trang.
PDF cuối: `..\Huong_dan_cong_thuc_Excel_xe_con.pdf` (cạnh file Excel).
Bối cảnh dự án: `..\context.md` (đọc trước). Tài liệu tham khảo: `..\Tài liệu tham khảo\`.

## Cây thư mục (gốc = thư mục chứa file này) — ai sở hữu gì
| Đường dẫn | Chủ sở hữu |
|---|---|
| `data/formula_catalog.md`, `data/flow.md`, `data/excel_dump.json` | extractor |
| `data/text/<tên tài liệu>.txt` (văn bản trích từ PDF/PPTX, kèm mốc `=== page N ===`) | source-hunter-1 / -2 (mỗi người file của tài liệu mình) |
| `data/sources_1.md` | source-hunter-1 |
| `data/sources_2.md` | source-hunter-2 |
| `data/ref_keys.md` (khóa trích dẫn duy nhất cho mỗi tài liệu) | source-hunter-1 (hunter-2 nhắn hunter-1 để thêm khóa) |
| `tex/main.tex`, `tex/preamble.tex`, `tex/refs.bib`, `tex/appendix_*.tex`, `build/` | builder |
| `tex/chapters/c0.tex`, `c1.tex` + `tex/figures/c0_*`, `c1_*` | writer-1 |
| `tex/chapters/c2.tex`, `c3.tex` + `tex/figures/c2_*`, `c3_*` | writer-2 |
| `tex/chapters/c4.tex`, `c5.tex` + `tex/figures/c4_*`, `c5_*` | writer-3 |
| `review/` (ghi chú thẩm định) | reviewer |
Không ai sửa file của người khác. Không sửa file Excel gốc.

## Công cụ
- KHÔNG có lệnh `python`. Dùng `uv run --with openpyxl --with pypdf python script.py` (thêm `--with python-pptx`, `--with pymupdf` khi cần).
- Script tạm: `scratch/<tên worker>/`.
- LaTeX: `tectonic` (builder cài, đường dẫn sẽ được builder thông báo). Writer tự biên dịch thử chương mình qua lệnh builder cung cấp.

## Mã công thức
Mỗi công thức vật lý có mã `F-<sheet>-<số>` do extractor gán trong `formula_catalog.md`
(vd `F-PT-07` = Phu_tai, `F-PA` Params, `F-CA` Catalogue, `F-CD` Chon_DC, `F-TS` Tham_so_DC, `F-TB` Thiet_bi, `F-KT` Kiem_tra).
Mọi người (hunter, writer, reviewer) dùng chung mã này.

## Ba mức nguồn (bắt buộc với mọi công thức/giả định)
- **[TT] Trực tiếp** — có trong tài liệu: ghi khóa tài liệu + số trang/slide (+ số công thức nếu có) + trích ngắn.
- **[SR] Suy ra** — không có y hệt, nhưng suy từ công thức có nguồn: ghi nguồn gốc + các bước suy.
- **[GD] Giả định nhóm** — không có nguồn: nêu lý do hợp lý / khoảng giá trị điển hình (tìm web nếu được, ghi URL).
Không bịa số trang. Không chắc thì ghi "chưa xác minh".

## Khung trình bày mỗi công thức trong PDF
1. Ý nghĩa vật lý (ngôn ngữ đời thường, ví dụ trực quan)
2. Công thức (đánh số phương trình, giải thích từng ký hiệu + đơn vị)
3. Nguồn (macro `\nguon{TT|SR|GD}{khóa}{trang}{ghi chú}` do builder định nghĩa)
4. Vì sao dùng / vì sao ở bước này của luồng tính
5. Thay số với x = 2 (khớp đúng giá trị Excel trong `excel_dump.json`; ghi kèm ô Excel `Sheet!Ô`)
Không hướng dẫn gõ phần mềm. Phát hiện công thức sai/đáng ngờ → môi trường `canxemlai` (hộp "⚠ Cần xem lại"), báo reviewer.

## Board
- Báo xong: `@<người kế tiếp> [done] ...`; chỉ `@coordinator` khi xong sản phẩm cuối, bị chặn, hoặc cần quyết định.
- Tham chiếu bài đăng cũ bằng số `#N`, không chép lại.
