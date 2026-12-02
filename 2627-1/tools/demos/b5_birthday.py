import random

random.seed(1)

def p_chung(n):                              # xác suất ít nhất hai người trùng ngày sinh
    p = 1.0
    for k in range(n):
        p *= (365 - k) / 365
    return 1 - p

def mo_phong(n, lan=20000):
    return sum(len({random.randrange(365) for _ in range(n)}) < n
               for _ in range(lan)) / lan

print(f"{'n':>3} {'công thức':>10} {'mô phỏng':>9}")
for n in [10, 23, 30, 50, 70]:
    print(f"{n:>3} {p_chung(n):>10.1%} {mo_phong(n):>9.1%}")