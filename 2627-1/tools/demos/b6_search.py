import time

n = 1_000_000
du_lieu = list(range(0, 2 * n, 2))       # danh sách đã sắp xếp
bang_bam = set(du_lieu)
x = du_lieu[-1]                          # trường hợp xấu: phần tử cuối

def tuan_tu(a, x):
    so_lan = 0
    for v in a:
        so_lan += 1
        if v == x:
            break
    return so_lan

def nhi_phan(a, x):
    lo, hi, so_lan = 0, len(a) - 1, 0
    while lo <= hi:
        so_lan += 1
        mid = (lo + hi) // 2
        if a[mid] == x:
            break
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return so_lan

print(f"Tuần tự : {tuan_tu(du_lieu, x):,} lần so sánh".replace(",", "."))
print(f"Nhị phân: {nhi_phan(du_lieu, x):,} lần so sánh".replace(",", "."))
for ten, f in [("Tuần tự ", lambda: tuan_tu(du_lieu, x)), ("Nhị phân", lambda: nhi_phan(du_lieu, x)),
               ("Bảng băm", lambda: x in bang_bam)]:
    t = time.perf_counter()
    f()
    print(f"{ten}: {(time.perf_counter() - t) * 1e6:>10.1f} micro giây")