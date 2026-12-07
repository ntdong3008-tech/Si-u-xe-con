import json
import re

DUMP_PATH = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json"
CAT_PATH = r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\formula_catalog.md"

with open(DUMP_PATH, encoding="utf-8") as f:
    dump = json.load(f)

with open(CAT_PATH, encoding="utf-8") as f:
    cat = f.read()

# Build cell lookup from dump
cell_map = {}
for sname, sdata in dump["sheets"].items():
    for c in sdata["cells"]:
        cell_map[(sname, c["cell"])] = c

# Verify formula code counts
prefixes = {
    "F-PA": 42,
    "F-PT": 48,
    "F-CA": 5,
    "F-CD": 14,
    "F-TS": 40,
    "F-TB": 18,
    "F-KT": 20,
}
missing_codes = []
for pref, n in prefixes.items():
    for i in range(1, n + 1):
        code = f"{pref}-{i:02d}"
        if f"`{code}`" not in cat:
            missing_codes.append(code)

print("Missing codes:", missing_codes)

# Check verbatim Excel formulas cited as `=....`
formula_matches = re.findall(r"`(=[^`]+)`", cat)
exact_formulas = {c["formula"] for c in cell_map.values() if c["is_formula"]}
non_exact = []
for fm in formula_matches:
    if "{" in fm:  # templated formula for repeated rows/cols
        continue
    if fm not in exact_formulas:
        # could be shorthand like D4=Phu_tai!$D$49 without =? No, re matched starting with =
        non_exact.append(fm)

print("Non-exact single-cell formulas (excluding templated):", non_exact)

# Check specific key values against dump
checks = [
    ("Params", "D6", 14244),
    ("Params", "D7", 2022),
    ("Params", "D24", 2096.0046),
    ("Phu_tai", "D3", 0.96),
    ("Phu_tai", "D8", 13973.364),
    ("Phu_tai", "D11", 41037.192),
    ("Phu_tai", "D12", 50000),
    ("Phu_tai", "D19", 1.874029548088065),
    ("Phu_tai", "D32", 1.7901757051045017),
    ("Phu_tai", "D34", 3.664205253192567),
    ("Phu_tai", "D46", 1.3504994857157546),
    ("Phu_tai", "D47", 201.3951265066419),
    ("Phu_tai", "D49", 0.24167415180797028),
    ("Phu_tai", "D50", 1.874029548088065),
    ("Phu_tai", "D51", 4.39704630383108),
    ("Chon_DC", "F6", 5.117175),
    ("Tham_so_DC", "D33", 17.247233864488678),
    ("Tham_so_DC", "G65", 0.018612273610623675),
    ("Thiet_bi", "D8", 1.3273240097541201),
    ("Thiet_bi", "D12", 493.51287245839194),
    ("Thiet_bi", "D24", 512.2778796278401),
]
for s, addr, expected in checks:
    actual = cell_map[(s, addr)]["value"]
    assert abs(actual - expected) < 1e-9, f"Mismatch {s}!{addr}: {actual} != {expected}"
print("All 21 key value spot-checks passed!")
