import zipfile, os
with zipfile.ZipFile('../Tài liệu tham khảo/Thầy Đỉnh/Class_3_AC_Motor_Drive.pptx') as z:
    for n in z.namelist():
        if n in ('ppt/media/image28.png', 'ppt/media/image27.png', 'ppt/media/image30.png'):
            out = os.path.join('scratch/reviewer', os.path.basename(n))
            with open(out, 'wb') as f:
                f.write(z.read(n))
            print("Saved", out)
