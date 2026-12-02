import struct

def fast_inv_sqrt(x):
    i = struct.unpack("<i", struct.pack("<f", x))[0]   # đọc 32 bit của số thực như số nguyên
    i = 0x5F3759DF - (i >> 1)                          # "con số ma thuật"
    y = struct.unpack("<f", struct.pack("<i", i))[0]   # đọc ngược lại thành số thực
    return y, y * (1.5 - 0.5 * x * y * y)              # xấp xỉ thô, sau 1 bước Newton

print(f"{'x':>9} {'thô':>10} {'sau Newton':>11} {'chính xác':>10}")
for x in [0.25, 2.0, 10.0, 100.0, 12345.0]:
    y0, y1 = fast_inv_sqrt(x)
    print(f"{x:9.2f} {y0:10.6f} {y1:11.6f} {x ** -0.5:10.6f}")

e0 = e1 = 0.0
for k in range(1, 200000):
    x = k * 0.01
    y0, y1 = fast_inv_sqrt(x)
    t = x ** -0.5
    e0 = max(e0, abs(y0 - t) / t)
    e1 = max(e1, abs(y1 - t) / t)
print(f"Sai số tương đối lớn nhất: thô {e0:.2%}, sau 1 bước Newton {e1:.3%}")