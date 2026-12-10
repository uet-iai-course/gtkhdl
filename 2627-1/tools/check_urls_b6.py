import re
import sys
import urllib.request
from pathlib import Path

t = Path(sys.argv[1]).read_text(encoding="utf-8")
for u in sorted(set(re.findall(r'href="(https?://[^"]+)"', t))):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20)
        print(r.status, u)
    except Exception as e:
        print("ERR", str(e)[:50], u)
