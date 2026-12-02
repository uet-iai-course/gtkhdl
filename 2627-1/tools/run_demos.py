"""Chạy các demo bài 5 và lưu kết quả vào tools/demos/out/."""
import os, subprocess, sys
from pathlib import Path
root = Path(__file__).parent / "demos"
env = dict(os.environ, PYTHONIOENCODING="utf-8")
for name in sys.argv[1:]:
    r = subprocess.run([sys.executable, str(root / f"{name}.py")], capture_output=True, text=True, encoding="utf-8", env=env, cwd=root)
    (root / "out" / f"{name}.txt").write_text(r.stdout, encoding="utf-8")
    print(name, "OK" if r.returncode == 0 else "LỖI\n" + r.stderr[-800:])
    print(r.stdout)