def rle_nen(s):
    kq, i = "", 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        kq += f"{j - i}{s[i]}"             # độ dài chuỗi lặp + ký tự
        i = j
    return kq

def rle_giai_nen(m):
    kq, so = "", ""
    for c in m:
        if c.isdigit():
            so += c
        else:
            kq += c * int(so)
            so = ""
    return kq

s = "AAAAAAAAABBBBCCDDDDDD"
m = rle_nen(s)
print(s, "->", m, f"({len(s)} -> {len(m)} ký tự)")
print("Giải nén đúng:", rle_giai_nen(m) == s)
print("ABCD ->", rle_nen("ABCD"), "(ít lặp: dài ra gấp đôi)")