"""Ghi hệ số phóng to --k (đo bằng trình duyệt) vào từng slide của bài 6.

Chạy:  python tools/apply_fit_b6.py tools/fit_b6.json
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ks = json.loads(Path(sys.argv[1]).read_text("utf-8"))
total = 0
for f in sorted((ROOT / "slides" / "bai-06").glob("*.html")):
    text = f.read_text("utf-8")

    def sub(m):
        global total
        title = m.group(3)
        k = ks.get(title.replace("&amp;", "&"))
        cls = m.group(1) or ""
        base = re.sub(r'\s+style="[^"]*"', "", m.group(0).split("\n")[0])
        if k is None:
            return m.group(0)
        k = max(1.0, round(k - 0.02, 2))
        total += 1
        style = f' style="--k:{k}"' if k > 1.0 else ""
        return f'<section{cls}{style}>{m.group(2)}<h2>{title}</h2>'

    new = re.sub(r'<section((?: class="[^"]*")?)(?: style="--k:[^"]*")?>(\s*)<h2>([^<]*)</h2>', sub, text)
    if new != text:
        f.write_text(new, "utf-8")
print("đã ghi", total, "slide")
