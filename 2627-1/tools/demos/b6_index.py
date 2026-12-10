import random
import sqlite3
import time

random.seed(1)
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE sp (ma TEXT, ten TEXT, gia INT)")
con.executemany("INSERT INTO sp VALUES (?,?,?)",
                ((f"SP{i}", f"San pham {i}", random.randint(10, 999)) for i in range(2_000_000)))

def do(nhan):
    t = time.perf_counter()
    for _ in range(5):
        con.execute("SELECT * FROM sp WHERE ma = 'SP1500000'").fetchall()
    print(f"{nhan}: {(time.perf_counter() - t) / 5 * 1000:8.2f} ms / truy vấn")

do("Không có chỉ mục (quét toàn bảng)")
con.execute("CREATE INDEX idx_ma ON sp(ma)")
do("Có chỉ mục (B-Tree)             ")
print(con.execute("EXPLAIN QUERY PLAN SELECT * FROM sp WHERE ma='SP1500000'").fetchone()[3])