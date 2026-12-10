import time
from functools import lru_cache

dem = 0
def fib_dequy(n):
    global dem
    dem += 1
    return n if n < 2 else fib_dequy(n - 1) + fib_dequy(n - 2)

@lru_cache(maxsize=None)
def fib_qhd(n):                              # quy hoạch động: nhớ lại kết quả
    return n if n < 2 else fib_qhd(n - 1) + fib_qhd(n - 2)

t = time.perf_counter()
kq = fib_dequy(32)
t1 = time.perf_counter() - t
so_goi = f"{dem:,}".replace(",", ".")
print(f"Đệ quy thuần : F(32) = {kq}, {so_goi} lần gọi, {t1:.2f} s")

t = time.perf_counter()
kq = fib_qhd(32)
print(f"Quy hoạch động: F(32) = {kq}, 33 lần tính, {time.perf_counter() - t:.5f} s")