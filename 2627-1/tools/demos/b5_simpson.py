# Dữ liệu điều trị sỏi thận (Charig và cs., 1986): (số ca thành công, tổng số ca)
data = {
    "A (mổ hở)":  {"nhỏ": (81, 87),   "lớn": (192, 263)},
    "B (qua da)": {"nhỏ": (234, 270), "lớn": (55, 80)},
}

for ten, nhom in data.items():
    ok = sum(a for a, n in nhom.values())
    n = sum(n for a, n in nhom.values())
    chi_tiet = ", ".join(f"sỏi {k} {a / m:.0%}" for k, (a, m) in nhom.items())
    print(f"{ten}: {chi_tiet}")
    print(f"{'':<10} gộp chung {ok / n:.0%}")