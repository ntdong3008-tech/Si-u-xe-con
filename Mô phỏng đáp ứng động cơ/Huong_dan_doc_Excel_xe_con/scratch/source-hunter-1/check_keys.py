import pathlib
import re

base = pathlib.Path(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data")
rk = (base / "ref_keys.md").read_text(encoding="utf-8")
s1 = (base / "sources_1.md").read_text(encoding="utf-8")
s2 = (base / "sources_2.md").read_text(encoding="utf-8")

rk_keys = set(re.findall(r"^\|\s*`([^`]+)`\s*\|", rk, re.M))

for label, text in [("sources_1", s1), ("sources_2", s2)]:
    rows = re.findall(r"^\|\s*`F-[A-Z]+-\d+`\s*\|\s*[^|]+\|\s*([^|]+)\|", text, re.M)
    used = set()
    for col in rows:
        for k in re.findall(r"`([A-Z0-9_-]+)`", col):
            used.add(k)
    print(f"=== {label} ===")
    print("Used keys:", sorted(used))
    print("Missing from ref_keys:", sorted(used - rk_keys))
