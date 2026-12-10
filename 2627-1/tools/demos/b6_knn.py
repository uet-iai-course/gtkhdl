import numpy as np

# Vector đặc trưng (embedding) của 5 sản phẩm: [độ thể thao, độ sang trọng, độ ấm]
sp = {"Giày chạy bộ": [0.9, 0.1, 0.2], "Giày thể thao": [0.8, 0.2, 0.2],
      "Giày da":      [0.1, 0.9, 0.3], "Áo khoác":      [0.2, 0.3, 0.9],
      "Giày sneaker": [0.7, 0.4, 0.2]}
q = np.array([0.85, 0.15, 0.2])              # ảnh mới tải lên

def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

diem = {ten: cosine(q, np.array(v)) for ten, v in sp.items()}
for ten, d in sorted(diem.items(), key=lambda kv: -kv[1]):
    print(f"{ten:14s} cosine = {d:.3f}")