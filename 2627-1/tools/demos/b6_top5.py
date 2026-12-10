import heapq
import random
import time

random.seed(1)
gia = [random.randint(10_000, 5_000_000) for _ in range(1_000_000)]   # giá của 1 triệu sản phẩm

t = time.perf_counter()
cach1 = sorted(gia)[:5]                  # cách 1: sắp xếp toàn bộ rồi lấy 5 phần tử đầu
t1 = time.perf_counter() - t

t = time.perf_counter()
cach2 = heapq.nsmallest(5, gia)          # cách 2: chỉ giữ 5 giá nhỏ nhất bằng Heap
t2 = time.perf_counter() - t

print("Sắp xếp:", cach1, f"{t1:.3f} s")
print("Heap   :", cach2, f"{t2:.3f} s")
print("Cùng kết quả:", cach1 == cach2)