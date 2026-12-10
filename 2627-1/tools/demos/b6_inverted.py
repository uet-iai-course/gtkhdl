tai_lieu = {"D1": "AI is changing the world",
            "D2": "Data science uses AI",
            "D3": "Data drives the world"}

chi_muc = {}                                   # từ -> tập tài liệu chứa từ đó
for ma, noi_dung in tai_lieu.items():
    for tu in noi_dung.lower().split():
        chi_muc.setdefault(tu, set()).add(ma)

for tu in ("ai", "data", "world", "science", "changing"):
    print(f"{tu:9s}->", sorted(chi_muc[tu]))

# Truy vấn "data world": giao của hai tập
print("data AND world ->", sorted(chi_muc["data"] & chi_muc["world"]))