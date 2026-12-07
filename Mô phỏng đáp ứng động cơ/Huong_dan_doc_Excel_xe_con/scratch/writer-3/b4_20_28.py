from pypdf import PdfReader
b4 = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo\Thầy Đỉnh\Bài 4.pdf"
reader = PdfReader(b4)
for p in range(20, 29):
    print(f"=== Page {p} ===")
    print(reader.pages[p-1].extract_text())
