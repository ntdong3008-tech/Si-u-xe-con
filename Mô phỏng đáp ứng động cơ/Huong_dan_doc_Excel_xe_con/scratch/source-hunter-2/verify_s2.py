import re
from collections import Counter, defaultdict

cat_path = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\formula_catalog.md'
s2_path = r'D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\sources_2.md'

with open(cat_path, encoding='utf-8') as f:
    cat_codes = sorted(set(re.findall(r'`(F-(?:PA|PT|CA|CD|TS|TB|KT)-\d{2})`', f.read())))

with open(s2_path, encoding='utf-8') as f:
    rows = re.findall(r'^\| `(F-[A-Z]{2}-\d{2})` \| `\[(TT|SR|GD)\]` \| ([^|]*) \|', f.read(), re.M)

print('Catalog:', len(cat_codes), 'Rows:', len(rows))
print('Missing:', sorted(set(cat_codes) - set(r[0] for r in rows)))
row_codes = [r[0] for r in rows]
print('Duplicates:', [c for c in set(row_codes) if row_codes.count(c) > 1])

by_grp = defaultdict(Counter)
for code, lvl, key in rows:
    grp = code[:4]
    if 'hunter-1' in key:
        by_grp[grp]['h1'] += 1
    else:
        by_grp[grp][lvl] += 1

for grp in ['F-PA', 'F-PT', 'F-CA', 'F-CD', 'F-TS', 'F-TB', 'F-KT']:
    c = by_grp[grp]
    tot = sum(c.values())
    own = tot - c['h1']
    print(f"{grp}: tot={tot} own={own} TT={c['TT']} SR={c['SR']} GD={c['GD']} h1={c['h1']}")

t_all = len(rows)
t_h1 = sum(by_grp[g]['h1'] for g in by_grp)
t_own = t_all - t_h1
tt = sum(by_grp[g]['TT'] for g in by_grp)
sr = sum(by_grp[g]['SR'] for g in by_grp)
gd = sum(by_grp[g]['GD'] for g in by_grp)
print(f"TOTAL: {t_all} | own={t_own} ({t_own/t_all*100:.1f}%) | TT={tt} SR={sr} GD={gd} h1={t_h1}")
