from collections import defaultdict
from multiprocessing import Pool

giao_dich = [("Hà Nội", 120), ("TP.HCM", 300), ("Đà Nẵng", 80), ("Hà Nội", 90),
             ("TP.HCM", 150), ("Hà Nội", 40), ("Đà Nẵng", 60), ("TP.HCM", 50),
             ("Cần Thơ", 70)]                 # (tỉnh, doanh thu - triệu đồng)

def map_chunk(manh):                          # Mapper: chạy trên từng mảnh dữ liệu
    return [(tinh, dt) for tinh, dt in manh]

if __name__ == "__main__":
    manh = [giao_dich[0:3], giao_dich[3:6], giao_dich[6:9]]   # Input Split: 3 "máy"
    with Pool(3) as pool:
        ket_qua_map = pool.map(map_chunk, manh)
    nhom = defaultdict(list)                  # Shuffle: gom theo khóa (tỉnh)
    for kq in ket_qua_map:
        for tinh, dt in kq:
            nhom[tinh].append(dt)
    for tinh in sorted(nhom):                 # Reduce: cộng doanh thu theo tỉnh
        print(f"{tinh:8s}: {nhom[tinh]} -> {sum(nhom[tinh])} triệu")