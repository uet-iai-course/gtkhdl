import numpy as np
from PIL import Image

W, H, MAX = 110, 64, 36                  # rộng, cao, nhiệt độ tối đa
rng = np.random.default_rng(7)
fire = np.zeros((H, W), int)
fire[-1, :] = MAX                        # hàng dưới cùng: nguồn nhiệt cực đại

for frame in range(70):
    for y in range(1, H):
        for x in range(W):
            r = int(rng.integers(0, 4))  # 0..3
            to = x - r + 1               # lệch ngang ngẫu nhiên
            if 0 <= to < W:
                fire[y - 1, to] = max(fire[y, x] - (r & 1), 0)  # nguội dần

# bảng màu 37 mức: đen -> đỏ sẫm -> cam -> vàng -> trắng
stops = [(0, (7, 7, 7)), (10, (160, 40, 7)), (22, (225, 110, 12)),
         (32, (240, 215, 80)), (36, (255, 255, 255))]
palette = np.array([[np.interp(t, [s[0] for s in stops], [s[1][c] for s in stops])
                     for c in range(3)] for t in range(MAX + 1)], np.uint8)

Image.fromarray(palette[fire]).resize((W * 6, H * 6), Image.NEAREST).save("../../img/bai05/doomfire.png")
print("Nhiệt độ cột giữa (từ đáy lên đỉnh):")
print(fire[::-8, W // 2].tolist())