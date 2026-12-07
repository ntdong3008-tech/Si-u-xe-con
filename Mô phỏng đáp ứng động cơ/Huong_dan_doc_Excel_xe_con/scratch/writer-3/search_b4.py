from pypdf import PdfReader
import os

b4 = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo\Thầy Đỉnh\Bài 4.pdf"
reader = PdfReader(b4)
for idx, page in enumerate(reader.pages, 1):
    txt = page.extract_text() or ""
    if any(k in txt.lower() for k in ["biến tần", "vòng tròn", "hãm", "phanh", "hộp số", "cầu chì", "điện trở", "tổn hao"]):
        print(f"=== Page {idx} ===")
        print(txt[:1500])
