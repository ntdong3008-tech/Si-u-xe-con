import pathlib
import re
from collections import Counter

src = pathlib.Path(
    r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\sources_1.md"
).read_text(encoding="utf-8")

expected = {
    f"{p}-{i:02d}"
    for p, n in [("F-PA", 42), ("F-PT", 48), ("F-CA", 5), ("F-CD", 14), ("F-TS", 40), ("F-TB", 18), ("F-KT", 20)]
    for i in range(1, n + 1)
}
rows = re.findall(r"^\|\s*`(F-[A-Z]+-\d+)`\s*\|\s*([^|]+?)\s*\|", src, re.M)
found = [r[0] for r in rows]
levels = Counter(r[1] for r in rows)
print("Total rows:", len(rows), "Unique:", len(set(found)))
print("Missing:", sorted(expected - set(found)))
print("Extra:", sorted(set(found) - expected))
print("Levels:", dict(levels))
unmatched = [r[0] for r in rows if r[1] == "—"]
gd_list = [r[0] for r in rows if r[1] == "GD"]
print("Unmatched (—):", len(unmatched), unmatched)
print("GD:", len(gd_list), gd_list)
