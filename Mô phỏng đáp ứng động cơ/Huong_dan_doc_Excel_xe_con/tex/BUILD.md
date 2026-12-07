# Hướng dẫn biên dịch LaTeX (Tectonic)

- **Trình biên dịch:** `tectonic` 0.17.0 tại `C:\Users\x\.local\bin\tectonic.exe` (đã có sẵn trên `PATH`).
- **Thư mục làm việc:** Chạy các lệnh bên dưới từ thư mục `tex/` của dự án:
  `D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\tex`

## 1. Biên dịch thử 1 chương (khuyên dùng cho writer)

Thay `<N>` bằng số chương (`0`, `1`, `2`, `3`, `4`, `5`) và `<prev>` bằng `<N - 1>` (vd với `c0` thì `-1`, với `c1` thì `0`, với `c2` thì `1`, ...). Chạy trong PowerShell từ thư mục `tex/`:

```powershell
New-Item -ItemType Directory -Force ..\build\c1 | Out-Null
"\documentclass[11pt,a4paper,oneside,openany]{book}`n\input{preamble}`n\begin{document}`n\setcounter{chapter}{0}`n\input{chapters/c1}`n\end{document}" | tectonic -X compile - --outdir ..\build\c1
```

File PDF kết quả nằm tại `..\build\c1\texput.pdf` (mỗi chương một thư mục con trong `build/` để các writer chạy song song không ghi đè nhau). Nếu dùng `figures/...` bên trong chương, đường dẫn tương đối từ `tex/` hoạt động bình thường.

## 2. Biên dịch toàn bộ sách

Chạy trong PowerShell từ thư mục `tex/`:

```powershell
New-Item -ItemType Directory -Force ..\build | Out-Null
tectonic -X compile main.tex --outdir ..\build
```

File PDF trung gian được xuất ra `..\build\main.pdf`. Bản phát hành cuối cùng (Bước 3) được sao chép ra:
`..\..\Huong_dan_cong_thuc_Excel_xe_con.pdf` (nằm cạnh file Excel gốc).

## 3. Tóm tắt macro & môi trường chuẩn trong `preamble.tex`

- `\nguon{TT|SR|GD}{khóa}{trang}{ghi chú}` — hiển thị thẻ nguồn (TT xanh lá, SR cam, GD xám; có thể để trống `{}` nếu không có khóa/trang).
- `\begin{congthuc}[Tiêu đề/Mã] ... \end{congthuc}` — khung công thức (dùng `\begin{equation} ... \label{eq:...} \end{equation}` bên trong).
- `\begin{ynghia}[Tiêu đề] ... \end{ynghia}` — khung giải thích ý nghĩa vật lý.
- `\begin{vidu}[Tiêu đề] ... \end{vidu}` — khung thay số minh họa với $x = 2$.
- `\begin{canxemlai}[Tóm tắt vấn đề] ... \end{canxemlai}` — hộp cảnh báo đỏ "⚠ Cần xem lại", tự động gom danh sách vào Phụ lục B.
- `\excel{Sheet!Ô}` — hiển thị tham chiếu ô Excel (an toàn với `_` hoặc `\_`, dùng được cả trong `\section` và `\caption`).
- `\ma{F-PT-07}` — hiển thị mã công thức (dùng được cả trong `\section` và `\caption`).
