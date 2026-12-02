import math

first = {d: 0 for d in range(1, 10)}
for n in range(1, 1001):
    first[int(str(2 ** n)[0])] += 1        # chữ số đầu của 2^n

print("Chữ số đầu của 2^n, n = 1..1000")
print(f"{'d':>2} {'thực tế':>8} {'log10(1+1/d)':>13}")
for d in range(1, 10):
    print(f"{d:>2} {first[d] / 1000:>8.1%} {math.log10(1 + 1 / d):>13.1%}")