import random
import time

def bubble_sort(a, in_ra=False):
    a = a[:]
    so_sanh = 0
    for i in range(len(a) - 1):
        da_doi = False
        for j in range(len(a) - 1 - i):
            so_sanh += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                da_doi = True
        if in_ra:
            print(f"Lượt {i + 1}:", a)
        if not da_doi:               # không đổi chỗ lần nào: đã xong
            break
    return a, so_sanh

kq, dem = bubble_sort([5, 3, 8, 1], in_ra=True)
print("Số lần so sánh:", dem)

for n in (500, 1000, 2000):
    ds = random.sample(range(10 * n), n)
    t = time.perf_counter()
    bubble_sort(ds)
    t1 = time.perf_counter() - t
    t = time.perf_counter()
    sorted(ds)
    print(f"n={n}: Bubble {t1:.2f} s | sorted() {time.perf_counter() - t:.4f} s")