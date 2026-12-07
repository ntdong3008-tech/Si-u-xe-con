import math, json

with open(r"D:\Tài liệu học tập\Truyền động điện\Project\Mô phỏng đáp ứng động cơ\Huong_dan_doc_Excel_xe_con\data\excel_dump.json", "r", encoding="utf-8") as f:
    dump = json.load(f)

sheets = {s["name"]: s["cells"] for s in dump["sheets"]}
def val(sheet, cell):
    c = sheets[sheet]
    if isinstance(c, dict):
        return c[cell]["value"]
    for item in c:
        if item.get("cell") == cell or item.get("coord") == cell or item.get("address") == cell:
            return item["value"]
    raise KeyError((sheet, cell))

print("Params D34:", val("Params", "D34"))
