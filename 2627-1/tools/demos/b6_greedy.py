def tham_lam(menh_gia, tien):
    ket_qua = []
    for m in sorted(menh_gia, reverse=True):   # luôn chọn tờ lớn nhất còn dùng được
        while tien >= m:
            ket_qua.append(m)
            tien -= m
    return ket_qua

print(tham_lam([10000, 5000, 1000], 36000))

# Tham lam không phải lúc nào cũng tối ưu: hệ tiền {1, 3, 4}, đổi 6
print(tham_lam([1, 3, 4], 6), "-> 3 tờ")
print("Tối ưu là [3, 3] -> 2 tờ")