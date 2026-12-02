import math

def is_witness(a, n):                       # True nếu a chứng minh n là hợp số
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return False
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

def miller_test(n):                         # tất định, NẾU giả thuyết Riemann mở rộng đúng
    if n < 4 or n % 2 == 0:
        return n in (2, 3)
    bound = min(n - 2, int(2 * math.log(n) ** 2))
    return not any(is_witness(a, n) for a in range(2, bound + 1))

def is_prime_slow(n):
    return n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))

N = 30000
sai = sum(miller_test(n) != is_prime_slow(n) for n in range(2, N))
print(f"n < {N}, đoán sai so với chia thử: {sai}")

a, n = max((next(a for a in range(2, n) if is_witness(a, n)), n)
           for n in range(3, N, 2) if not is_prime_slow(n))
print(f"Nhân chứng nhỏ nhất lớn nhất: a = {a}")
print(f"(tại n = {n}, cận 2(ln n)^2 = {2 * math.log(n) ** 2:.0f})")

print("2^127 - 1 là số nguyên tố:", miller_test(2 ** 127 - 1))
print("561 qua phép thử Fermat cơ số 2:", pow(2, 560, 561) == 1)
print("561 có a = 2 là nhân chứng:", is_witness(2, 561))
