# Xếp hạng bằng điểm tổng hợp có trọng số (đã chuẩn hóa về 0-1)
sp = [("Tai nghe A", 0.9, 0.5, 0.9, 0.2), ("Tai nghe B", 0.7, 0.9, 0.8, 0.9),
      ("Tai nghe C", 0.8, 0.6, 0.6, 0.4), ("Tai nghe D", 0.4, 0.7, 0.9, 0.8)]
# (tên, độ liên quan, độ phổ biến, đánh giá, độ mới)
w = (0.5, 0.2, 0.2, 0.1)
for ten, *x in sorted(sp, key=lambda r: -sum(a * b for a, b in zip(w, r[1:]))):
    diem = sum(a * b for a, b in zip(w, x))
    print(f"{ten}: điểm {diem:.2f}")