import random

def h(k, so_xo=10):
    return k % so_xo                  # hàm băm đơn giản: lấy phần dư

print("h(123) =", h(123), "| h(456) =", h(456))
print("h(12) =", h(12), "| h(22) =", h(22), "-> va chạm")

random.seed(7)
khoa = random.sample(range(10_000, 99_999), 1000)
for so_xo in (10, 100, 1009):
    xo = [0] * so_xo
    for k in khoa:
        xo[h(k, so_xo)] += 1          # chaining: đếm số khóa trong mỗi xô
    print(f"{so_xo:5d} xô: trung bình {len(khoa) / so_xo:6.1f} khóa/xô, "
          f"xô dài nhất {max(xo)} khóa")