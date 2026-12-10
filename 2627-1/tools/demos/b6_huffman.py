import heapq

tan_so = {"A": 45, "B": 25, "C": 15, "D": 10, "E": 5}

heap = [[f, i, ky_tu, None, None] for i, (ky_tu, f) in enumerate(tan_so.items())]
heapq.heapify(heap)
dem = len(heap)
while len(heap) > 1:                       # luôn gộp hai nút có tần số nhỏ nhất
    a, b = heapq.heappop(heap), heapq.heappop(heap)
    heapq.heappush(heap, [a[0] + b[0], dem, None, a, b])
    dem += 1

ma = {}
def duyet(nut, tien_to=""):
    if nut[2] is not None:
        ma[nut[2]] = tien_to or "0"
        return
    duyet(nut[3], tien_to + "0")
    duyet(nut[4], tien_to + "1")
duyet(heap[0])

tong = sum(tan_so.values())
for k in sorted(ma):
    print(f"{k}: tần suất {tan_so[k]:2d}% -> mã {ma[k]}")
bit = sum(tan_so[k] * len(ma[k]) for k in ma) / tong
print(f"Trung bình {bit:.2f} bit/ký tự (mã cố định: 3 bit)")