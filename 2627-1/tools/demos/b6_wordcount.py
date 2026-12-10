from collections import defaultdict

dong = ["Data science is useful",
        "Data science uses algorithms",
        "Algorithms process data"]

def map_fn(dong_van_ban):                  # Map: mỗi từ -> (từ, 1)
    return [(tu.lower(), 1) for tu in dong_van_ban.split()]

def reduce_fn(khoa, gia_tri):              # Reduce: cộng các giá trị cùng khóa
    return khoa, sum(gia_tri)

# 1. Map (mỗi dòng có thể chạy trên một máy khác nhau)
trung_gian = [map_fn(d) for d in dong]
for i, kq in enumerate(trung_gian, 1):
    print(f"Map {i}:", " ".join(f"({k},{v})" for k, v in kq))

# 2. Shuffle & Sort: gom theo khóa
nhom = defaultdict(list)
for kq in trung_gian:
    for khoa, v in kq:
        nhom[khoa].append(v)
for k in sorted(nhom):
    print(f"Shuffle: {k} -> {nhom[k]}")

# 3. Reduce
for k, v in sorted(nhom.items()):
    khoa, tong = reduce_fn(k, v)
    print(f"Reduce : {khoa} = {tong}")
