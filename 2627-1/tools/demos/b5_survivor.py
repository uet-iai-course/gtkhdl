import random

random.seed(3)
# Xác suất máy bay sống sót sau MỘT phát trúng ở từng vùng (giả định minh họa)
song = {"động cơ": 0.55, "buồng lái": 0.70, "thân": 0.90, "cánh": 0.95, "đuôi": 0.90}
vung = list(song)

trung_tat_ca = {v: 0 for v in vung}          # mọi phát trúng
trung_con_lai = {v: 0 for v in vung}         # chỉ máy bay về được căn cứ
ve = 0
for _ in range(50000):
    phat = [random.choice(vung) for _ in range(3)]   # mỗi máy bay trúng 3 phát, vùng ngẫu nhiên đều
    for v in phat:
        trung_tat_ca[v] += 1
    if all(random.random() < song[v] for v in phat):  # chỉ khi sống sót hết mới quay về
        ve += 1
        for v in phat:
            trung_con_lai[v] += 1

print(f"Máy bay về được căn cứ: {ve / 50000:.0%}")
print(f"{'vùng':<10} {'mọi phát trúng':>15} {'trên máy bay về':>16}")
for v in vung:
    print(f"{v:<10} {trung_tat_ca[v] / sum(trung_tat_ca.values()):>15.0%} {trung_con_lai[v] / sum(trung_con_lai.values()):>16.0%}")