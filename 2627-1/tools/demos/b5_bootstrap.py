import numpy as np

rng = np.random.default_rng(5)
thu_nhap = rng.lognormal(mean=2.5, sigma=0.8, size=30)      # 30 mức thu nhập (triệu đồng/tháng), lệch phải

B = 10000
trung_vi = np.array([np.median(rng.choice(thu_nhap, size=30, replace=True)) for _ in range(B)])
lo, hi = np.percentile(trung_vi, [2.5, 97.5])

print(f"Trung vị mẫu: {np.median(thu_nhap):.2f}")
print(f"KTC 95% (bootstrap): [{lo:.2f}; {hi:.2f}]")

khac = np.mean([len(set(rng.choice(30, size=30))) / 30 for _ in range(2000)])
print(f"Quan sát khác nhau mỗi mẫu: {khac:.1%}")
print(f"Khi n lớn: 1 - 1/e = {1 - 1 / np.e:.1%}")
