import numpy as np
from PIL import Image

a = np.asarray(Image.open("shannon.jpg").convert("L"), dtype=float) / 255.0   # ma trận m x n
m, n = a.shape
U, S, Vt = np.linalg.svd(a, full_matrices=False)

print(f"Ảnh {m} x {n} = {m * n:,} số".replace(",", "."))
for k in (5, 20, 50):
    ak = (U[:, :k] * S[:k]) @ Vt[:k]            # A_k = U_k S_k V_k^T
    luu = k * (m + n + 1)                        # số cần lưu: U_k, S_k, V_k
    sai_so = np.linalg.norm(a - ak) / np.linalg.norm(a)
    print(f"k={k:3d}: lưu {luu:,} số ({luu / (m * n):5.1%}), sai số {sai_so:.1%}".replace(",", "."))
