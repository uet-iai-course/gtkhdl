import random

random.seed(2026)
N = 10_000_000
# Giả lập: 62% khách hàng hài lòng (giá trị thật mà ta muốn ước lượng)
def hai_long(i):
    return (i * 2654435761 % 100) < 62

for n in (100, 1_000, 10_000):
    mau = random.sample(range(N), n)
    uoc_luong = sum(hai_long(i) for i in mau) / n
    print(f"Mẫu n = {n:6,}: ước lượng {uoc_luong:.1%} (thật 62%)".replace(",", "."))

def reservoir(luong, k):                 # lấy k phần tử ngẫu nhiên từ luồng chưa biết độ dài
    ho = []
    for i, x in enumerate(luong):
        if i < k:
            ho.append(x)
        else:
            j = random.randint(0, i)
            if j < k:
                ho[j] = x
    return ho

print("Reservoir k=5 từ luồng 1.000.000:", reservoir(range(1_000_000), 5))