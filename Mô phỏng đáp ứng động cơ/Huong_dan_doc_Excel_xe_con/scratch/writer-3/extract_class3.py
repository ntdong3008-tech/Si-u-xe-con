import zipfile, xml.etree.ElementTree as ET, os

pptx_path = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Tài liệu tham khảo\Thầy Đỉnh\Class_3_AC_Motor_Drive.pptx"
out_img_dir = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\scratch\writer-3\class3_media"
os.makedirs(out_img_dir, exist_ok=True)

with zipfile.ZipFile(pptx_path, 'r') as z:
    for name in z.namelist():
        if name.startswith("ppt/media/"):
            z.extract(name, out_img_dir)
    for s in [9, 10, 11]:
        rels = f"ppt/slides/_rels/slide{s}.xml.rels"
        if rels in z.namelist():
            print(f"=== Slide {s} rels ===")
            print(z.read(rels).decode('utf-8'))
        sxml = f"ppt/slides/slide{s}.xml"
        if sxml in z.namelist():
            root = ET.fromstring(z.read(sxml))
            texts = [el.text for el in root.iter() if el.text and el.text.strip()]
            print(f"Slide {s} XML text:", texts)

print("\nExtracted media:", os.listdir(os.path.join(out_img_dir, "ppt", "media")) if os.path.exists(os.path.join(out_img_dir, "ppt", "media")) else "none")
